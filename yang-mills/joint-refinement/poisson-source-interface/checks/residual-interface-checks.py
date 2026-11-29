#!/usr/bin/env python3
"""Bounded exact residual-interface controls. No simulation or Wilson data.

Every predicate uses an explicit branch, so optimization does not remove gates.
The prescribed output must be new; every unexpected predicate failure is retained.
"""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys
import traceback

MANIFEST_SHA = '0a85fdf4f8f9e889f5db65d4b5fba93dbe85fe18e310e2fe1a3177141fb507a5'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--predicates', type=Path,
                        default=Path(__file__).with_name('residual-interface-predicates.json'))
    args = parser.parse_args()
    if args.out.exists():
        parser.error('Output already exists; refusing to overwrite it.')
    raw = args.predicates.read_bytes()
    if sha256(raw).hexdigest() != MANIFEST_SHA:
        parser.error('Prespecified predicates hash mismatch.')
    plan = json.loads(raw)
    import sympy as sp
    Q, M, eye = sp.Rational, sp.Matrix, sp.eye
    predicates, cases, mutants = [], [], []

    def exact(x):
        if isinstance(x, sp.MatrixBase):
            return [[str(sp.factor(v)) for v in row] for row in x.tolist()]
        if isinstance(x, sp.Basic):
            return str(sp.factor(x))
        raise TypeError(type(x).__name__)

    def check(name, condition, **evidence):
        passed = bool(condition)
        predicates.append({'name': name, 'passed': passed, 'evidence': evidence})
        return passed

    def norm2(v):
        return sp.factor((v.T*v)[0])

    def quadratic(A, v):
        return sp.factor((v.T*A*v)[0])

    def is_psd(A):
        if A != A.T:
            return False
        for size in range(1, A.rows+1):
            for indices in combinations(range(A.rows), size):
                if sp.factor(A.extract(indices, indices).det()) < 0:
                    return False
        return True

    class DualDomainError(ValueError):
        pass

    def dual_sq(D, z):
        offending = [sp.factor((v.T*z)[0]) for v in D.nullspace()
                     if sp.factor((v.T*z)[0]) != 0]
        if offending:
            raise DualDomainError('Nonzero kernel pairings: '+str(offending))
        return quadratic(D.pinv(), z)

    def model(label, C, D, S=None, k=1, noncommuting=False):
        if S is None:
            S = eye(D.rows)-D
        check(label+'_rational_entries',
              all(v.is_Rational for A in (C,D,S) for v in A))
        check(label+'_orthogonal_projection', C == C.T and C*C == C)
        check(label+'_transfer_positive_contraction', is_psd(S) and is_psd(eye(S.rows)-S))
        check(label+'_deficit_identity', D == eye(S.rows)-S**k)
        check(label+'_deficit_positive_contraction', is_psd(D) and is_psd(eye(D.rows)-D))
        if noncommuting:
            check(label+'_noncommuting', C*D != D*C, commutator=C*D-D*C)
        return {'C': C, 'D': D, 'S': S, 'k': k}

    def trial(label, C, D, h, y, rho, a, d):
        r = h-y
        fine = (eye(C.rows)-C)*r
        combined = y+fine
        ys, fs, bs = dual_sq(D,y), dual_sq(D,fine), dual_sq(D,combined)
        K = (a+d)/(1-rho)
        check(label+'_unit_retained_source', C*h == h and norm2(h) == 1)
        check(label+'_rho_range', 0 <= rho < 1)
        check(label+'_coarse_residual', norm2(C*r) <= rho**2,
              actual_square=norm2(C*r), upper_square=rho**2)
        check(label+'_trial_dual_bound', ys <= a*a, actual_square=ys, upper_square=a*a)
        check(label+'_fine_dual_bound', fs <= d*d, actual_square=fs, upper_square=d*d)
        check(label+'_combination_identity', combined == C*y and combined == h-C*r)
        check(label+'_all_w_conclusion', is_psd(K*K*D-C), K=K)
        result = {'id': label, 'h': h, 'L': eye(C.rows), 'v_h': y,
                  'y': y, 'r': r, 'fine_residual': fine, 'combined': combined,
                  'rho': rho, 'a': a, 'd': d, 'K': K,
                  'dual_squares': {'y': ys, 'fine': fs, 'combined': bs}}
        cases.append(result)
        return result

    def reject(label, C, D, w, left_coefficient_sq, proposed_K_sq, reason):
        coarse = norm2(C*w)
        energy = quadratic(D,w)
        left = sp.factor(left_coefficient_sq*coarse)
        right = sp.factor(proposed_K_sq*energy)
        observed = check(label+'_exact_strict_violation', left > right,
                         lhs_squared=left, rhs_squared=right)
        mutants.append({'id': label, 'expected': 'REJECTED',
                        'observed': 'REJECTED' if observed else 'NOT_REJECTED',
                        'reason': reason, 'w': w, 'coarse_norm_squared': coarse,
                        'deficit_energy': energy, 'lhs_squared': left,
                        'rhs_squared': right, 'strict_margin': sp.factor(left-right)})

    extra = {}
    try:
        C = sp.diag(1,0)
        A = M([[36,Q(-43,2)],[Q(-43,2),16]])
        D = A.inv()
        h = M([1,0])
        w = A*h
        main_model = model('noncommuting_2d',C,D,noncommuting=True)
        core = trial('noncommuting_2d',C,D,h,M([1,1]),Q(0),Q(3),Q(4))
        check('noncommuting_2d_expected_inverse', D == M([[64,86],[86,144]])/455)
        check('combined_constant_6_all_w', is_psd(36*D-C))
        check('combined_constant_6_attained', norm2(C*w) == 36*quadratic(D,w))
        check('separate_dual_cross_positive',
              (core['y'].T*A*core['fine_residual'])[0] == Q(11,2))
        extra['main_model'] = main_model
        extra['main_exact_optimal_K_squared'] = 36
        reject('omit_fine_residual',C,D,w,1,9,
               'Replacing a+d=7 by a=3 loses a genuine noncommuting fine correction.')
        reject('replace_norm_sum_by_root_sum_squares',C,D,w,1,25,
               'a²+d²=25 is less than the combined dual square36; the cross term is positive.')

        trial('rho_factor_sharp',C,D,h,h/2,Q(1,2),Q(3),Q(0))
        check('rho_factor_equality', Q(1,4)*norm2(C*w) == 9*quadratic(D,w))
        reject('rho_squared_as_norm',C,D,w,Q(3,4)**2,9,
               'A coarse residual squared bound1/4 means norm1/2, not norm1/4.')
        trial('squared_norm_units',C,D,h,h/16,Q(15,16),Q(3,8),Q(0))
        reject('dual_norm_squared_as_norm',C,D,w,Q(1,16)**2,Q(9,64)**2,
               'The trial dual square9/64 cannot replace its norm3/8 in a norm inequality.')

        check('rho_one_original_vacuous', 0*norm2(C*w) == 0*quadratic(D,w))
        check('rho_one_zero_trial_premises', norm2(C*h) == 1 and dual_sq(D,M([0,0])) == 0)
        reject('rho_one_positive_claim',C,D,h,1,0,
               'With rho1,y0 the original inequality is0<=0; dropping its vanishing factor is false.')

        D0 = sp.diag(0,Q(1,2))
        C0 = sp.diag(0,1)
        model('kernel_compatible',C0,D0)
        trial('kernel_compatible',C0,D0,M([0,1]),M([0,1]),Q(0),Q(2),Q(0))
        u = M([Q(3,5),Q(4,5)])
        Cu = u*u.T
        model('kernel_incompatible',Cu,D0,noncommuting=True)
        pseudovalue = quadratic(D0.pinv(),u)
        refused = False
        refusal = None
        try:
            dual_sq(D0,u)
        except DualDomainError as error:
            refused, refusal = True, str(error)
        check('strict_dual_kernel_refusal', refused, pseudoinverse_square=pseudovalue, reason=refusal)
        check('misleading_pseudoinverse_bound_is_finite', pseudovalue == Q(32,25) and pseudovalue <= 4)
        reject('pseudoinverse_ignores_kernel',Cu,D0,M([1,0]),1,4,
               'A finite Moore–Penrose quadratic form hides the source’s nonzero kernel component.')
        extra['kernel_control'] = {'C':Cu,'D':D0,'h':u,'pseudoinverse_dual_square':pseudovalue,
                                   'strict_dual_domain_refused':refused,'reason':refusal}

        C3 = sp.diag(1,1,0)
        D3 = M([[1,0,0],[0,Q(1,16),Q(1,32)],[0,Q(1,32),Q(1,2)]])
        model('one_source_only',C3,D3,noncommuting=True)
        h3 = M([1,0,0])
        check('one_source_bounds_hold', C3*h3 == h3 and dual_sq(D3,h3) == 1)
        reject('one_source_promoted_to_all',C3,D3,M([0,1,0]),1,1,
               'An exact unit-cost trial for e1 supplies no trial bound for every retained source.')
        extra['one_source_model'] = {'C':C3,'D':D3,'bounded_source':h3,'bounded_trial':h3}

        family = []
        for m in (4,8):
            v = M([m,-m*m])
            Am = eye(2)+v*v.T
            Dm = Am.inv()
            ym = M([1,Q(1,m)])
            model('fine_L2_m'+str(m),C,Dm,noncommuting=True)
            row = trial('fine_L2_m'+str(m),C,Dm,h,ym,Q(0),Q(2),m+Q(1,m))
            check('fine_L2_m'+str(m)+'_exact_costs',
                  row['dual_squares']['y'] == 1+Q(1,m*m)
                  and row['dual_squares']['fine'] == m*m+Q(1,m*m)
                  and norm2(row['fine_residual']) == Q(1,m*m))
            reject('fine_L2_for_energy_dual_m'+str(m),C,Dm,Am*h,1,(2+Q(1,m))**2,
                   'Fine L2 norm1/m cannot stand in for its energy-dual norm of order m.')
            family.append({'m':m,'C':C,'D':Dm,'ordinary_fine_square':Q(1,m*m),
                           'energy_dual_fine_square':m*m+Q(1,m*m),
                           'optimal_K_squared':1+m*m})
        extra['fine_norm_family'] = family

        vn = M([2,0,1])
        An = eye(3)+vn*vn.T
        Dn = An.inv()
        model('nonlinear_selection',C3,Dn,noncommuting=True)
        def nonlinear_y(hh):
            return Q(3,4)*hh+M([0,0,hh[0]**2/4])
        for i,hh in enumerate((M([1,0,0]),M([0,1,0]),M([Q(3,5),Q(4,5),0]))):
            trial('nonlinear_selection_source'+str(i),C3,Dn,hh,nonlinear_y(hh),Q(1,4),Q(2),Q(1,2))
        mixed = M([Q(3,5),Q(4,5),0])
        linear_interpolation = Q(3,5)*nonlinear_y(M([1,0,0]))+Q(4,5)*nonlinear_y(M([0,1,0]))
        check('selection_is_nonlinear', nonlinear_y(mixed) != linear_interpolation,
              difference=nonlinear_y(mixed)-linear_interpolation)
        x,t = sp.symbols('x t', real=True)
        symbolic_y = M([Q(3,4)*x,Q(3,4)*t,x*x/4])
        polynomial = sp.expand(quadratic(An,symbolic_y)).subs(t*t,1-x*x).expand()
        check('nonlinear_uniform_polynomial',
              polynomial == Q(9,16)+Q(9,4)*x*x+Q(3,4)*x**3+Q(1,8)*x**4)
        check('nonlinear_uniform_upper_bounds', Q(59,16) < 4 and Q(1,8) < Q(1,4))
        extra['nonlinear_selection'] = {'C':C3,'D':Dn,'unit_circle_energy_polynomial':str(polynomial),
          'global_argument':'For |x|<=1 the displayed polynomial is <=59/16<4. Fine dual square is x^4/8<=1/8<1/4. Cr=h/4. These are all-source bounds, not inference from three test points.'}

        Sclock = sp.diag(Q(15,16),Q(1,2))
        Dclock = eye(2)-Sclock
        tau = Q(1,16)
        model('one_step_clock',C,Dclock,Sclock,1)
        clock_trial = trial('one_step_clock',C,Dclock,h,h,Q(0),Q(4),Q(0))
        normalized_sq = dual_sq(Dclock/tau,h)
        check('physical_time_norm_scaling', normalized_sq == 1
              and clock_trial['dual_squares']['y'] == normalized_sq/tau)
        reject('missing_physical_time_factor',C,Dclock,h,1,normalized_sq,
               'A bound in the normalized form D/tau requires division by sqrt(tau) before use with D.')
        clock_rows = []
        for m in (2,4):
            spacing = Q(1,m*m)
            Sm = sp.diag(1-spacing,Q(1,2))
            k = m*m
            Dk = eye(2)-Sm**k
            model('fixed_physical_lag_m'+str(m),C,Dk,Sm,k)
            lag_sq = dual_sq(Dk,h)
            step_sq = dual_sq(eye(2)-Sm,h)
            check('fixed_physical_lag_m'+str(m)+'_norms',
                  step_sq == m*m and lag_sq < 2 and k*spacing == 1)
            clock_rows.append({'m':m,'spacing':spacing,'k':k,'physical_lag':k*spacing,
                               'one_step_dual_square':step_sq,'fixed_lag_dual_square':lag_sq})
        extra['clock'] = {'one_step_physical_lag':tau,'D':Dclock,
                          'dual_square_for_D_over_tau':normalized_sq,
                          'dual_square_for_D':clock_trial['dual_squares']['y'],
                          'fixed_lag_comparisons':clock_rows}

        eps = Q(1,16)
        Ds = M([[17,-15],[-15,17]])/32
        model('compressed_gap',C,Ds,noncommuting=True)
        As = Ds.inv()
        Ksq = dual_sq(Ds,h)
        check('compressed_gap_CDC_lower_bound',is_psd(C*Ds*C-C/2))
        check('compressed_gap_full_optimal_constant', Ksq == Q(17,2)
              and Ksq == (1+eps)/(2*eps) and is_psd(Ksq*Ds-C))
        reject('compressed_gap_as_full_bound',C,Ds,As*h,1,2,
               'CDC>=C/2 tests retained vectors only; the desired inequality also permits fine components in w.')
        extra['compressed_gap'] = {'epsilon':eps,'C':C,'D':Ds,'CDC':C*Ds*C,
                                   'optimal_full_K_squared':Ksq}

        check('exact_prespecified_mutant_set',
              sorted(x['id'] for x in mutants) == sorted(plan['negative_controls_expected_rejected']))
    except Exception as error:
        predicates.append({'name':'unexpected_exception','passed':False,
                           'evidence':{'error':repr(error),'traceback':traceback.format_exc()}})

    failures = [x for x in predicates if not x['passed']]
    result = {'schema':'residual-interface-exact-controls-results-v1',
              'completed_at_utc':datetime.now(timezone.utc).isoformat(),
              'program_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
              'prespecified_sha256':MANIFEST_SHA,'sympy_version':sp.__version__,
              'arithmetic':'Exact rational matrices and symbolic polynomial identities; no numerical tolerance or random draws.',
              'scope':'Finite-dimensional structural comparators, not actual uniform Wilson premises.',
              'counts':{'predicates':len(predicates),'unexpected_failures':len(failures),
                        'negative_controls':len(mutants),
                        'negative_controls_rejected':sum(x['observed']=='REJECTED' for x in mutants)},
              'predicates':predicates,'valid_trials':cases,'negative_controls':mutants,
              'extra_exact_data':extra,'unexpected_failures':failures}
    with args.out.open('x',encoding='utf-8') as f:
        json.dump(result,f,ensure_ascii=False,indent=2,default=exact)
        f.write('\n')
    print(json.dumps({'out':str(args.out.resolve()),'sha256':sha256(args.out.read_bytes()).hexdigest(),
                      **result['counts']}))
    return int(bool(failures))


if __name__ == '__main__':
    sys.exit(main())
