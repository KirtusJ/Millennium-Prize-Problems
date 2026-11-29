#!/usr/bin/env python3
"""Implement the separately prespecified frozen-score crossfit analysis.

The lock mode reads only code and prespecified metadata. Run mode refuses an
existing output and verifies the code lock before opening any outcome file.
All uncertainty summaries are descriptive; no upper confidence bound is made.
"""
from argparse import ArgumentParser
from datetime import datetime, timezone
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import math
import sys
import traceback

import numpy as np

HERE = Path(__file__).resolve().parent
PRESPEC = HERE / 'frozen-score-crossfit-prespecified.json'
CODE_LOCK = HERE / 'frozen-score-crossfit-code-lock-v2.json'
AMENDMENT = HERE / 'frozen-score-crossfit-wording-amendment.json'
AMENDMENT_SHA = '325a0542723a9c11ea50f301e26c5dc83e8bc4fc0ccc670d3be1b2344aa81249'
PRESPEC_SHA = '6c79cdbd9f174f7de1c07e48692df06dd65ff9c303e648ff808b321c140246aa'
ROLES = ('training', 'holdout_a', 'holdout_b')
LAGS = (1, 2, 4, 8, 16, 32)
N, P, BATCH = 512, 243, 32
DIAG_NAMES = ('q', 'q_squared', 'r', 'mean_aligned_scalar', 'loop_probe',
              'q_times_loop', 'plaquette')


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def array_digest(a):
    return sha256(np.ascontiguousarray(a, dtype='<f8').tobytes()).hexdigest()


def new_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8') as handle:
        json.dump(value, handle, indent=2, allow_nan=False)
        handle.write('\n')


def now():
    return datetime.now(timezone.utc).isoformat()


class Defect(RuntimeError):
    pass


def require(records, name, passed, **details):
    row = {'name': name, 'passed': bool(passed), **details}
    records.append(row)
    if not passed:
        raise Defect(name)


def pearson(a, b):
    a, b = np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)
    ac, bc = a-a.mean(), b-b.mean()
    denominator = float(np.linalg.norm(ac)*np.linalg.norm(bc))
    if denominator == 0:
        return {'value': None, 'reason': 'constant segment'}
    return {'value': float(np.dot(ac, bc)/denominator), 'reason': None}


def stats(a, reference=None):
    a = np.asarray(a, dtype=np.float64)
    if a.shape != (N,) or not np.all(np.isfinite(a)):
        raise Defect('Nonfinite or incorrectly shaped scalar analysis series')
    batches = a.reshape(-1, BATCH).mean(axis=1)
    sd = float(np.std(a, ddof=1))
    bsd = float(np.std(batches, ddof=1))
    out = {'count': N, 'mean': float(a.mean()), 'sample_std': sd,
           'minimum': float(a.min()), 'maximum': float(a.max()),
           'batch_size': BATCH, 'batch_count': len(batches),
           'batch_means': batches.tolist(), 'batch_mean_std': bsd,
           'descriptive_batch_mean_se': bsd/math.sqrt(len(batches)),
           'naive_draw_se_for_comparison_only': sd/math.sqrt(N),
           'lag_correlations': {str(k): pearson(a[:-k], a[k:]) for k in LAGS},
           'uncertainty_scope': 'Descriptive; no independence of batches or confidence upper bound asserted.'}
    if reference is not None:
        out.update(reference_value=float(reference), mean_minus_reference=float(a.mean()-reference))
    return out


def covariance(z):
    mu = z.mean(axis=0)
    centered = z-mu
    c = centered.T @ centered/(len(z)-1)
    return mu, centered, (c+c.T)/2


def electric_reference(beta):
    if beta == 0:
        return 0.25
    def bessel(order):
        term = (beta/2)**order/math.factorial(order)
        terms = [term]
        for k in range(1, 100):
            term *= (beta/2)**2/(k*(k+order))
            terms.append(term)
            if term <= 1e-18*math.fsum(terms):
                break
        return math.fsum(terms)
    return bessel(2)/(beta*bessel(1))


def fit(z, checks, label, recorded_covariance=None):
    mu, centered, c = covariance(z)
    eigenvalues, vectors = np.linalg.eigh(c)
    lam = float(eigenvalues[-1])
    w = vectors[:, -1].copy()
    pivot = int(np.argmax(np.abs(w)))
    if w[pivot] < 0:
        w *= -1
    scale = max(1.0, float(np.max(np.abs(eigenvalues))))
    norm_error = abs(float(np.linalg.norm(w))-1)
    residual = float(np.linalg.norm(c@w-lam*w))/scale
    rayleigh = float(np.dot(centered@w, centered@w)/(N-1))
    trace_error = abs(float(np.trace(c)-eigenvalues.sum()))/max(1.0, abs(float(np.trace(c))))
    require(checks, label+'_unit_eigenvector', norm_error <= 1e-12, error=norm_error)
    require(checks, label+'_relative_eigen_residual', residual <= 1e-10, error=residual)
    require(checks, label+'_PSD_floor', float(eigenvalues[0]) >= -1e-10*scale,
            minimum_eigenvalue=float(eigenvalues[0]))
    require(checks, label+'_trace_spectrum', trace_error <= 1e-10, error=trace_error)
    require(checks, label+'_Rayleigh_consistency', abs(rayleigh-lam) <= 1e-10*scale,
            error=abs(rayleigh-lam))
    if recorded_covariance is not None:
        error = float(np.max(np.abs(c-np.asarray(recorded_covariance))))
        require(checks, label+'_recorded_training_covariance', error <= 1e-12*scale, error=error)
    return w, {'selected_largest_eigenvalue': lam,
               'trace': float(np.trace(c)), 'trace_per_coordinate': float(np.trace(c)/P),
               'minimum_eigenvalue': float(eigenvalues[0]), 'spectrum_sum': float(eigenvalues.sum()),
               'top_eigenvalue_gap': float(eigenvalues[-1]-eigenvalues[-2]),
               'eigenvector_norm_error': norm_error, 'relative_eigen_residual': residual,
               'Rayleigh_value': rayleigh, 'training_mean_norm': float(np.linalg.norm(mu)),
               'direction': w.tolist(), 'direction_sha256_little_endian_float64': array_digest(w),
               'sign_pivot_coordinate': pivot,
               'selection_scope': 'Training-forward only; subject to direction-selection and finite-chain bias. IID selection inflation is established separately.'}


def inspect_entry(entry, family, study, checks):
    eid = entry['id']
    manifest_path = Path(entry['manifest_path'])
    require(checks, eid+'_manifest_hash', digest(manifest_path) == entry['manifest_sha256'])
    plan = json.loads(manifest_path.read_text())
    receipt_path = Path(entry['result_path'] if family == 'wilson' else entry['receipt_path'])
    receipt = json.loads(receipt_path.read_text())
    samples_path = Path(entry['samples_path'])
    samples_sha = digest(samples_path)
    require(checks, eid+'_samples_hash', samples_sha == receipt['samples_sha256'])
    require(checks, eid+'_receipt_manifest_hash', receipt['manifest_sha256'] == entry['manifest_sha256'])
    schema = (study['wilson_array_schema'] if family == 'wilson' else entry['array_schema'])
    with np.load(samples_path, allow_pickle=False) as archive:
        require(checks, eid+'_array_names', set(archive.files) == set(schema))
        arrays = {key: archive[key].copy() for key in schema}
    for key, shape in schema.items():
        a = arrays[key]
        require(checks, eid+'_'+key+'_shape', list(a.shape) == shape,
                actual_shape=list(a.shape), expected_shape=shape)
        require(checks, eid+'_'+key+'_float64_finite', a.dtype == np.dtype('float64') and bool(np.all(np.isfinite(a))))
    for key in ('aligned', 'backward', 'untransported'):
        if key in arrays:
            max_link_norm2 = float(np.max(np.sum(arrays[key].reshape(N, 81, 3)**2, axis=-1)))
            require(checks, eid+'_'+key+'_tangent_bound', max_link_norm2 <= 1+1e-10,
                    maximum_link_norm_squared=max_link_norm2)
    details = {'id': eid, 'family': family, 'condition': entry['condition'], 'role': entry['role'],
               'samples_path': str(samples_path), 'samples_sha256': samples_sha,
               'receipt_path': str(receipt_path), 'receipt_sha256': digest(receipt_path),
               'manifest_path': str(manifest_path), 'manifest_sha256': entry['manifest_sha256'],
               'array_sha256_little_endian_float64': {k: array_digest(a) for k, a in arrays.items()}}
    if family == 'electric':
        require(checks, eid+'_seed_matches', receipt['seed'] == entry['seed'])
        require(checks, eid+'_electric_plan', all(plan[k] == entry[k] for k in plan))
        require(checks, eid+'_electric_vector_parts',
                np.array_equal(arrays['aligned'], arrays['quaternions'][..., 1:].reshape(N, P)))
        error = float(np.max(abs(np.sum(arrays['quaternions']**2, axis=-1)-1)))
        require(checks, eid+'_electric_unit_norm', error <= 1e-10, error=error)
        reference = electric_reference(entry['beta'])
        require(checks, eid+'_electric_reference_match',
                abs(reference-entry['expected_tangent_variance']) <= 1e-14)
        details.update(beta=entry['beta'], seed=entry['seed'], start='IID, not hot/cold',
                       absent_by_design=entry['absent_fields'], expected_tangent_variance=reference)
    else:
        params = entry['parameters']
        require(checks, eid+'_parameters_match', plan['parameters'] == params)
        require(checks, eid+'_embedded_manifest', receipt['manifest'] == plan)
        require(checks, eid+'_program_hash', receipt['program_sha256'] == study['sampler_sha256'])
        require(checks, eid+'_source_hash', plan['mc_source_sha256'] == study['mc_sha256'])
        require(checks, eid+'_source_pin', plan['source_commit'] == study['source_commit'])
        require(checks, eid+'_samples_path', Path(receipt['samples_path']).resolve() == samples_path.resolve())
        require(checks, eid+'_frozen_recorded_unchanged', receipt['frozen_slice_bitwise_unchanged'] is True)
        require(checks, eid+'_frozen_hash',
                array_digest(arrays['frozen_X']) == plan['frozen_sha256_little_endian_float64'])
        frozen_error = float(np.max(abs(np.sum(arrays['frozen_X']**2, axis=-1)-1)))
        require(checks, eid+'_frozen_unit_norm', frozen_error <= 1e-10, error=frozen_error)
        diagnostic = arrays['diagnostics']
        square_error = float(np.max(abs(diagnostic[:, 1]-diagnostic[:, 0]**2)))
        require(checks, eid+'_ward_q_squared', square_error <= 1e-12*max(1.0, float(np.max(abs(diagnostic[:, 1])))), error=square_error)
        diag_batches = diagnostic.reshape(16, BATCH, 7).mean(axis=1)
        error = float(np.max(abs(diag_batches-np.asarray(receipt['diagnostic_batch_means']))))
        require(checks, eid+'_recorded_diagnostic_batches', error <= 1e-12, error=error)
        for key in ('aligned', 'backward', 'untransported'):
            z = arrays[key]
            recorded = receipt['covariances'][key]
            mean_error = float(np.max(abs(z.mean(axis=0)-np.asarray(recorded['mean']))))
            require(checks, eid+'_'+key+'_recorded_mean', mean_error <= 1e-12, error=mean_error)
            trace = float(np.sum((z-z.mean(axis=0))**2)/(N-1))
            recorded_trace = float(np.trace(np.asarray(recorded['empirical_covariance'])))
            trace_error = abs(trace-recorded_trace)/max(1.0, trace)
            require(checks, eid+'_'+key+'_recorded_trace', trace_error <= 1e-10, error=trace_error)
        block_root = Path(receipt['incremental_blocks_path'])
        block_files = sorted(block_root.glob('block_*.npz'))
        require(checks, eid+'_block_count', len(block_files) == 16, count=len(block_files))
        block_hashes = []
        for i, block in enumerate(block_files):
            br = json.loads(block.with_suffix('.json').read_text())
            bh = digest(block)
            require(checks, eid+f'_block_{i}_hash', bh == br['npz_sha256'])
            require(checks, eid+f'_block_{i}_coverage',
                    br['first_draw'] == i*BATCH+1 and br['last_draw'] == (i+1)*BATCH)
            with np.load(block, allow_pickle=False) as ba:
                equal = all(np.array_equal(ba[k], arrays[k][i*BATCH:(i+1)*BATCH])
                            for k in ('aligned', 'backward', 'untransported', 'diagnostics'))
                frozen_same = np.array_equal(ba['final_U'][:3, :, :, :, 0, :], arrays['frozen_X'])
            require(checks, eid+f'_block_{i}_arrays', equal)
            require(checks, eid+f'_block_{i}_frozen', frozen_same)
            block_hashes.append({'path': str(block), 'sha256': bh})
        details.update(parameters=params, beta=params['beta'], start=params['start'],
                       frozen_sha256=array_digest(arrays['frozen_X']), blocks=block_hashes)
    return {'arrays': arrays, 'receipt': receipt, 'metadata': details, 'entry': entry}


def vector_means(data):
    mu = data.mean(axis=0)
    return {'mean_norm': float(np.linalg.norm(mu)), 'mean_norm_squared': float(np.dot(mu, mu)),
            'maximum_absolute_mean': float(np.max(abs(mu))),
            'trace_covariance_per_coordinate': float(np.sum((data-mu)**2)/((N-1)*P))}


def pair_stat(a, b, w):
    # Distinct holdout roles, paired only by their retained index.
    return 0.5*((a-b)@w)**2


def analyze_feature(data, family, condition, feature, beta, checks):
    recorded = None
    if family == 'wilson':
        recorded = data['training']['receipt']['covariances'][feature]['empirical_covariance']
    w, selected = fit(data['training']['arrays'][feature], checks,
                      family+'_'+condition+'_'+feature, recorded)
    reference = (electric_reference(beta) if family == 'electric'
                 else 0.25 if feature == 'untransported' else None)
    selected['beta_times_selected_largest_eigenvalue'] = beta*selected['selected_largest_eigenvalue']
    selected['population_IID_or_raw_directional_reference'] = reference
    if reference is not None:
        selected['selected_top_over_population_reference'] = selected['selected_largest_eigenvalue']/reference
        selected['trace_per_coordinate_minus_reference'] = selected['trace_per_coordinate']-reference
    role_results, projections = {}, {}
    for role in ROLES:
        z = data[role]['arrays'][feature]
        proj = z@w
        projections[role] = proj
        role_results[role] = {'start': data[role]['metadata']['start'],
                              'vector_mean': vector_means(z),
                              'selected_direction_projection': stats(proj),
                              'selected_direction_sample_variance': float(np.var(proj, ddof=1))}
        if family == 'electric':
            role_results[role]['IID_expected_squared_mean_norm'] = P*reference/N
    mean_contrasts = []
    for left, right in combinations(ROLES, 2):
        zl, zr = data[left]['arrays'][feature], data[right]['arrays'][feature]
        mean_contrasts.append({'left': left, 'right': right,
                              'vector_sample_mean_distance': float(np.linalg.norm(zl.mean(axis=0)-zr.mean(axis=0))),
                              'projected_mean_difference': stats(projections[left]-projections[right]),
                              'same_index_cross_chain_projection_correlation': pearson(projections[left], projections[right]),
                              'interpretation': 'Independent streams with different starts where specified; no equilibration certificate.'})
    a, b = data['holdout_a']['arrays'][feature], data['holdout_b']['arrays'][feature]
    paired = pair_stat(a, b, w)
    out = {'feature': feature, 'training': selected, 'roles': role_results,
           'role_mean_contrasts': mean_contrasts,
           'independent_holdout_pair': stats(paired, reference),
           'beta_times_independent_holdout_pair': stats(beta*paired, None if reference is None else beta*reference),
           'reference_scope': ('Exact IID electric covariance' if family == 'electric'
                               else 'Exact raw untransported Haar covariance' if reference is not None
                               else 'No exact aligned Wilson covariance reference'),
           'population_top_scope': 'At a common stationary law the holdout estimates one selected directional variance, not the top or an upper bound.'}
    if family == 'wilson' and feature == 'aligned':
        orient = {}
        for role in ROLES:
            zp = projections[role]
            zm = data[role]['arrays']['backward']@w
            orient[role] = {'backward_projection': stats(zm),
                            'backward_sample_variance': float(np.var(zm, ddof=1)),
                            'forward_minus_backward': stats(zp-zm),
                            'forward_square_minus_backward_square': stats(zp*zp-zm*zm),
                            'same_draw_forward_backward_correlation': pearson(zp, zm),
                            'same_chain_half_squared_difference_NOT_independent_variance': stats(0.5*(zp-zm)**2)}
        bp = pair_stat(data['holdout_a']['arrays']['backward'], data['holdout_b']['arrays']['backward'], w)
        out['forward_backward'] = {'roles': orient,
                                   'independent_backward_holdout_pair': stats(bp),
                                   'forward_pair_minus_backward_pair': stats(paired-bp),
                                   'scope': 'Same forward-trained direction; within-chain branch dependence retained.'}
    elif feature == 'untransported':
        out['forward_backward'] = {'status': 'unavailable', 'reason': 'Raw backward arrays were not collected.'}
    else:
        out['forward_backward'] = {'status': 'absent_by_design', 'reason': 'IID electric files have no backward observations.'}
    return out, w


def diagnostics(data, beta):
    out, ward_series = {}, {}
    for role in ROLES:
        a = data[role]['arrays']['diagnostics']
        paired = beta*a[:, 1]-a[:, 2]
        ward_series[role] = paired
        out[role] = {'start': data[role]['metadata']['start'],
                     'columns': {name: stats(a[:, j], 0.0 if name == 'q' else None)
                                 for j, name in enumerate(DIAG_NAMES)},
                     'ward_paired_beta_q_squared_minus_r': stats(paired, 0.0),
                     'q_squared_r_same_draw_correlation': pearson(a[:, 1], a[:, 2]),
                     'ward_scope': 'Uncentered q^2, paired within each draw before batching; exact target expectation zero, finite-chain discrepancies remain descriptive.'}
    contrasts = [{'left': a, 'right': b, 'ward_difference': stats(ward_series[a]-ward_series[b])}
                 for a, b in combinations(ROLES, 2)]
    return {'roles': out, 'independent_role_ward_contrasts': contrasts,
            'loop_scope': 'The fixed circulation is horizontal only at identity X; no orbit-effective covariance measured.'}


def load_prespec():
    if digest(AMENDMENT) != AMENDMENT_SHA:
        raise Defect('Pre-outcome wording amendment changed')
    if digest(PRESPEC) != PRESPEC_SHA:
        raise Defect('Prespecified analysis manifest has changed')
    return json.loads(PRESPEC.read_text())


def lock_program():
    spec = load_prespec()
    if digest(spec['study_manifest_path']) != spec['study_manifest_sha256']:
        raise Defect('Study manifest hash mismatch at code lock')
    record = {'schema': 'frozen-score-crossfit-code-lock-v1', 'locked_at_utc': now(),
              'program_path': str(Path(__file__).resolve()), 'program_sha256': digest(__file__),
              'scope_amendment_path': str(AMENDMENT), 'scope_amendment_sha256': AMENDMENT_SHA,
              'analysis_manifest_path': str(PRESPEC), 'analysis_manifest_sha256': PRESPEC_SHA,
              'study_manifest_sha256': spec['study_manifest_sha256'],
              'outcome_access_statement': 'No production or electric array/receipt has been read by this assessor before this code lock.'}
    new_json(CODE_LOCK, record)
    print(json.dumps({'code_lock': str(CODE_LOCK), 'code_lock_sha256': digest(CODE_LOCK),
                      'program_sha256': record['program_sha256']}))


def run(output):
    output = Path(output)
    if output.exists():
        raise FileExistsError(f'refusing to overwrite existing output: {output}')
    spec = load_prespec()
    code_lock = json.loads(CODE_LOCK.read_text())
    if digest(__file__) != code_lock['program_sha256'] or code_lock['analysis_manifest_sha256'] != PRESPEC_SHA:
        raise Defect('Implementation changed after its pre-access lock')
    study_path = Path(spec['study_manifest_path'])
    if digest(study_path) != spec['study_manifest_sha256']:
        raise Defect('Study manifest hash mismatch')
    study = json.loads(study_path.read_text())
    checks, failures, input_records, groups = [], [], [], {}
    require(checks, 'global_source_pin', study['source_commit'] == spec['source_commit'])
    require(checks, 'global_sampler_hash', study['sampler_sha256'] == spec['sampler_sha256'])
    require(checks, 'global_mc_hash', study['mc_sha256'] == spec['mc_sha256'])
    lock_path = study_path.parent/'manifest-lock.json'
    require(checks, 'study_manifest_lock_hash', digest(lock_path) == spec['study_manifest_lock_sha256'])
    metadata_lock = json.loads(lock_path.read_text())
    for rel, expected in metadata_lock['hashes'].items():
        require(checks, 'study_locked_file_'+rel, digest(study_path.parent/rel) == expected)
    all_seeds = []
    for family in ('electric', 'wilson'):
        require(checks, family+'_entry_count', len(study[family]) == (9 if family == 'electric' else 24))
        for entry in study[family]:
            key = (family, entry['condition'])
            groups.setdefault(key, {})[entry['role']] = entry
            if family == 'electric':
                all_seeds.append(entry['seed'])
            else:
                p = entry['parameters']
                all_seeds.extend([p['init_seed'], p['update_seed']])
                require(checks, entry['id']+'_prespecified_budget',
                        p['N'] == 3 and p['M'] in (4, 8) and p['beta'] in (1.0, 3.5)
                        and p['warmup'] == 256 and p['draws'] == N and p['thin'] == 2
                        and p['batch_size'] == BATCH and p['nor'] == 1
                        and p['nearflat_amplitude'] == 0.1
                        and p['frozen'] in ('identity', 'nearflat')
                        and p['start'] == spec['settings']['starts'][entry['role']])
    require(checks, 'all_declared_seed_values_distinct', len(set(all_seeds)) == len(all_seeds))
    results, loaded, directions = {}, {}, {}
    for (family, condition), entries in groups.items():
        name = family+'/'+condition
        try:
            require(checks, name+'_roles', set(entries) == set(ROLES))
            data = {role: inspect_entry(entries[role], family, study, checks) for role in ROLES}
            input_records.extend(data[role]['metadata'] for role in ROLES)
            if family == 'wilson':
                x = data['training']['arrays']['frozen_X']
                require(checks, name+'_same_frozen_X_across_roles',
                        all(np.array_equal(x, data[r]['arrays']['frozen_X']) for r in ROLES))
                beta = entries['training']['parameters']['beta']
            else:
                beta = entries['training']['beta']
            arrays_hashes = [data[r]['metadata']['array_sha256_little_endian_float64']['aligned'] for r in ROLES]
            require(checks, name+'_no_identical_role_arrays', len(set(arrays_hashes)) == 3)
            features = ('aligned', 'untransported') if family == 'wilson' else ('aligned',)
            feature_results = {}
            for feature in features:
                report, w = analyze_feature(data, family, condition, feature, beta, checks)
                feature_results[feature] = report
                directions[(family, condition, feature)] = w
            result = {'family': family, 'condition': condition, 'beta': beta,
                      'features': feature_results, 'status': 'analyzed',
                      'expected_field_absences': ['untransported', 'backward', 'Ward'] if family == 'electric' else ['raw backward']}
            if family == 'wilson':
                result['parameters_common'] = {k: entries['training']['parameters'][k]
                                               for k in ('N', 'M', 'beta', 'warmup', 'draws', 'thin', 'nor', 'batch_size', 'frozen', 'nearflat_amplitude')}
                result['diagnostics'] = diagnostics(data, beta)
            results[name] = result
            loaded[(family, condition)] = data
            print(json.dumps({'condition': name, 'status': 'analyzed',
                              'aligned_training_top': feature_results['aligned']['training']['selected_largest_eigenvalue'],
                              'aligned_holdout_pair': feature_results['aligned']['independent_holdout_pair']['mean']}), flush=True)
        except Exception as error:
            record = {'condition': name, 'status': 'not_analyzed_due_to_defect',
                      'error_type': type(error).__name__, 'error': str(error),
                      'traceback': traceback.format_exc()}
            failures.append(record)
            results[name] = record
            print(json.dumps({'condition': name, 'status': 'DEFECT', 'error': str(error)}), flush=True)
    transfers = []
    for frozen in ('identity', 'nearflat'):
        for beta, label in ((1.0, '1'), (3.5, '3p5')):
            cond = {m: f'{frozen}_beta{label}_M{m}' for m in (4, 8)}
            if not all(('wilson', cond[m]) in loaded for m in (4, 8)):
                transfers.append({'frozen': frozen, 'beta': beta, 'status': 'unavailable_due_to_input_or_analysis_failure'})
                continue
            left, right = loaded[('wilson', cond[4])], loaded[('wilson', cond[8])]
            try:
                require(checks, frozen+label+'_frozen_X_matches_periods',
                        np.array_equal(left['training']['arrays']['frozen_X'], right['training']['arrays']['frozen_X']))
                for feature in ('aligned', 'untransported'):
                    for train_period in (4, 8):
                        w = directions[('wilson', cond[train_period], feature)]
                        paired = {}
                        for period, data in ((4, left), (8, right)):
                            paired[period] = pair_stat(data['holdout_a']['arrays'][feature], data['holdout_b']['arrays'][feature], w)
                        reference = 0.25 if feature == 'untransported' else None
                        transfers.append({'frozen': frozen, 'beta': beta, 'feature': feature,
                                          'training_period': train_period,
                                          'direction_sha256': array_digest(w),
                                          'M4_holdout': stats(paired[4], reference),
                                          'M8_holdout': stats(paired[8], reference),
                                          'M4_minus_M8_same_direction': stats(paired[4]-paired[8]),
                                          'beta_times_M4_minus_M8': stats(beta*(paired[4]-paired[8])),
                                          'scope': 'Same fixed direction at both finite periods; descriptive only, no vacuum certificate.'})
            except Exception as error:
                failures.append({'condition': frozen+label+'_cross_period', 'error': str(error), 'error_type': type(error).__name__})
    failed_checks = [c for c in checks if not c['passed']]
    report = {'schema': 'frozen-score-crossfit-summary-v1', 'completed_at_utc': now(),
              'status': 'completed_without_integrity_or_numerical_defects' if not failures and not failed_checks else 'completed_with_retained_defects',
              'analysis_program_path': str(Path(__file__).resolve()), 'analysis_program_sha256': digest(__file__),
              'scope_amendment_path': str(AMENDMENT), 'scope_amendment_sha256': AMENDMENT_SHA,
              'analysis_manifest_path': str(PRESPEC), 'analysis_manifest_sha256': PRESPEC_SHA,
              'code_lock_path': str(CODE_LOCK), 'code_lock_sha256': digest(CODE_LOCK),
              'study_manifest_path': str(study_path), 'study_manifest_sha256': digest(study_path),
              'input_provenance': input_records, 'conditions': results,
              'cross_period_same_direction_validation': transfers,
              'integrity_and_numerical_checks': checks, 'check_count': len(checks),
              'failed_checks': failed_checks, 'failures': failures,
              'analyzed_condition_count': len(loaded), 'planned_condition_count': 11,
              'limits': spec['prohibited_interpretations'],
              'uncertainty': 'All reported standard errors and lag correlations are descriptive; no stationarity, mixing or operator upper-confidence certificate.',
              'provenance_scope': 'Same-party bounded numerical analysis with independent training and holdout seed streams; not external independent verification.'}
    new_json(output, report)
    print(json.dumps({'summary': str(output), 'sha256': digest(output), 'status': report['status'],
                      'analyzed_conditions': len(loaded), 'checks': len(checks),
                      'retained_failures': len(failures)+len(failed_checks)}), flush=True)
    return 1 if failures or failed_checks else 0


def main():
    parser = ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='mode', required=True)
    sub.add_parser('lock')
    p = sub.add_parser('run')
    p.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if args.mode == 'lock':
        lock_program()
        return 0
    return run(args.out)


if __name__ == '__main__':
    raise SystemExit(main())
