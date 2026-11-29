#!/usr/bin/env python3
"""Bind the unchanged crossfit estimator to a FRESH study before sample creation.

This does not rewrite historical manifests, bypass an existing audit lock, or
run a sampler. First regenerate the study's calibration and prespecified study
manifests in a new workspace with exactly the original settings/seeds. Before
creating any electric or Wilson production samples, run this helper with that
new global manifest and a new, nonexistent analysis directory. Only after the
helper succeeds may the fresh study produce its arrays. Finally run the copied
analysis program's run mode against a fresh summary path.

Prior-study outcomes are known: this is reproducibility, not a blinded new test.
An already populated archive deliberately fails this preparation mode.
"""
from argparse import ArgumentParser
import ast
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
REFERENCE_PRESPEC_SHA = '6c79cdbd9f174f7de1c07e48692df06dd65ff9c303e648ff808b321c140246aa'
REFERENCE_CODE_SHA = '52828d3c74dad987b954288288d6528e4d96734938b87082d6b20b9e2c7463ba'
REFERENCE_STUDY_SHA = '0f097a573a7ebb55bd64ad48927c401e143de555c9e6885bd2e0780b24b27ebc'
REFERENCE_AMENDMENT_SHA = '325a0542723a9c11ea50f301e26c5dc83e8bc4fc0ccc670d3be1b2344aa81249'


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def write_new(path, value):
    with Path(path).open('x', encoding='utf-8') as handle:
        json.dump(value, handle, indent=2, allow_nan=False)
        handle.write('\n')


def checked_json(path, expected=None):
    path = Path(path).resolve()
    if expected is not None and digest(path) != expected:
        raise ValueError(f'Reference hash mismatch: {path}')
    return json.loads(path.read_text())


def numerical_contract(study):
    common = ('source_commit', 'mc_sha256', 'sampler_sha256', 'executor_sha256',
              'maximum_parallel_subprocesses', 'thread_limits', 'wilson_array_schema',
              'coordinate_order', 'diagnostic_columns', 'decision_rule', 'limits')
    electric = ('id', 'condition', 'role', 'beta', 'seed', 'draws', 'links_per_draw',
                'tangent_dimension', 'density', 'expected_tangent_variance',
                'expected_scalar_mean', 'array_schema', 'absent_fields')
    return {**{k: study[k] for k in common},
            'wilson': sorted([{k: e[k] for k in ('id', 'condition', 'role', 'parameters')}
                              for e in study['wilson']], key=lambda e: e['id']),
            'electric': sorted([{k: e[k] for k in electric} for e in study['electric']],
                               key=lambda e: e['id'])}


def production_paths(study):
    paths = []
    for e in study['electric']:
        paths.extend([Path(e['samples_path']), Path(e['receipt_path'])])
    for e in study['wilson']:
        result = Path(e['result_path'])
        paths.extend([Path(e['samples_path']), result,
                      result.parent/(result.stem+'_blocks')])
    return paths


def ensure_absent(paths):
    present = [str(p) for p in paths if p.exists()]
    if present:
        raise ValueError('Fresh-study binding refused: production paths already exist: '+
                         ', '.join(present[:5]))


def normalized_code(text):
    """Only the metadata digest constant may differ; every AST node else stays."""
    tree = ast.parse(text)
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'PRESPEC_SHA'
                                               for t in node.targets):
            node.value = ast.Constant(value='METADATA_DIGEST_ONLY')
    return ast.dump(tree, include_attributes=False)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--new-study-manifest', type=Path, required=True)
    parser.add_argument('--destination', type=Path, required=True)
    parser.add_argument('--reference-prespec', type=Path,
                        default=HERE/'frozen-score-crossfit-prespecified.json')
    parser.add_argument('--reference-code', type=Path,
                        default=HERE/'frozen-score-crossfit-analysis-v2.py')
    parser.add_argument('--reference-study', type=Path,
                        default=HERE/'frozen-score-pilot-20261128/global-manifest.json')
    parser.add_argument('--reference-amendment', type=Path,
                        default=HERE/'frozen-score-crossfit-wording-amendment.json')
    args = parser.parse_args()
    if args.destination.exists():
        raise FileExistsError('Use a new, nonexistent analysis destination; no overwrite is allowed.')
    original = checked_json(args.reference_prespec, REFERENCE_PRESPEC_SHA)
    prior = checked_json(args.reference_study, REFERENCE_STUDY_SHA)
    checked_json(args.reference_amendment, REFERENCE_AMENDMENT_SHA)
    if digest(args.reference_code) != REFERENCE_CODE_SHA:
        raise ValueError('Reference analysis implementation differs from the reviewed v2 hash')
    new_path = args.new_study_manifest.resolve()
    fresh = checked_json(new_path)
    if numerical_contract(fresh) != numerical_contract(prior):
        raise ValueError('Settings, seeds, sampler/executor sources or numerical contract changed')
    fresh_root = new_path.parent
    if Path(fresh['study_root']).resolve() != fresh_root:
        raise ValueError('Fresh study_root does not identify the new global manifest directory')
    fresh_lock_path = fresh_root/'manifest-lock.json'
    fresh_lock = checked_json(fresh_lock_path)
    if fresh_lock.get('before_any_electric_or_wilson_samples') is not True:
        raise ValueError('Fresh study lacks its pre-production manifest lock')
    for relative, expected in fresh_lock['hashes'].items():
        if digest(fresh_root/relative) != expected:
            raise ValueError('Fresh study manifest lock mismatch: '+relative)
    for e in fresh['electric']+fresh['wilson']:
        if digest(e['manifest_path']) != e['manifest_sha256']:
            raise ValueError('Fresh individual manifest hash mismatch: '+e['id'])
    planned_outputs = production_paths(fresh)
    ensure_absent(planned_outputs)
    destination = args.destination.resolve()
    destination.mkdir(parents=True, exist_ok=False)
    stamp = datetime.now(timezone.utc).isoformat()
    rebound = deepcopy(original)
    rebound.update(locked_at_utc=stamp, status='fresh_replay_bound_before_sample_creation',
                   study_manifest_path=str(new_path), study_manifest_sha256=digest(new_path),
                   study_manifest_lock_sha256=digest(fresh_lock_path),
                   analysis_program='frozen-score-crossfit-analysis-v2.py',
                   outputs=['frozen-score-crossfit-analysis-v2.py',
                            'frozen-score-crossfit-code-lock-v2.json',
                            'frozen-score-crossfit-summary.json'],
                   outcome_access_statement='Fresh study production paths were absent at binding. Prior-study outcomes are known; no new blinded-test claim.',
                   replay_reference={'analysis_manifest_sha256': REFERENCE_PRESPEC_SHA,
                                     'analysis_code_sha256': REFERENCE_CODE_SHA,
                                     'study_manifest_sha256': REFERENCE_STUDY_SHA,
                                     'scope_amendment_sha256': REFERENCE_AMENDMENT_SHA},
                   relocation='Only absolute metadata locations and their regenerated hashes are rebound. Settings, seeds and estimator AST are preserved.')
    spec_path = destination/'frozen-score-crossfit-prespecified.json'
    write_new(spec_path, rebound)
    spec_sha = digest(spec_path)
    old_code = args.reference_code.read_text()
    pattern = r"^PRESPEC_SHA = '[0-9a-f]{64}'$"
    code, count = re.subn(pattern, "PRESPEC_SHA = '"+spec_sha+"'", old_code, flags=re.MULTILINE)
    if count != 1 or normalized_code(code) != normalized_code(old_code):
        raise ValueError('Code rebinding would alter more than the metadata digest constant')
    code_path = destination/'frozen-score-crossfit-analysis-v2.py'
    with code_path.open('x', encoding='utf-8') as handle:
        handle.write(code)
    amendment_path = destination/'frozen-score-crossfit-wording-amendment.json'
    with amendment_path.open('xb') as handle:
        handle.write(args.reference_amendment.read_bytes())
    ensure_absent(planned_outputs)
    code_lock = {'schema': 'frozen-score-crossfit-code-lock-v1', 'locked_at_utc': stamp,
                 'program_path': str(code_path), 'program_sha256': digest(code_path),
                 'scope_amendment_path': str(amendment_path), 'scope_amendment_sha256': digest(amendment_path),
                 'analysis_manifest_path': str(spec_path), 'analysis_manifest_sha256': spec_sha,
                 'study_manifest_sha256': digest(new_path),
                 'outcome_access_statement': 'All declared fresh production paths absent; prior-study outcomes known. Reproducibility binding, not external independent verification.',
                 'created_by_helper_sha256': digest(__file__)}
    lock_path = destination/'frozen-score-crossfit-code-lock-v2.json'
    write_new(lock_path, code_lock)
    receipt = {'schema': 'frozen-score-crossfit-relocation-receipt-v1', 'created_at_utc': stamp,
               'numerical_contract_identical': True, 'normalized_estimator_AST_identical': True,
               'fresh_production_paths_checked_absent': len(planned_outputs),
               'original_artifacts_modified': False,
               'new_study_manifest_path': str(new_path), 'new_study_manifest_sha256': digest(new_path),
               'new_analysis_manifest_path': str(spec_path), 'new_analysis_manifest_sha256': spec_sha,
               'new_program_path': str(code_path), 'new_program_sha256': digest(code_path),
               'new_code_lock_path': str(lock_path), 'new_code_lock_sha256': digest(lock_path),
               'metadata_hash_equality_claim': 'No equality with original metadata hashes is claimed; paths and timestamps can change hashes.',
               'next_steps': ['Only now create the fresh electric and Wilson samples from their locked manifests.',
                              'After all inputs are complete, execute the command below once with a fresh output.',
                              'Retain every failure; do not alter the historical or fresh locks to force acceptance.'],
               'analysis_command': ['python', '-B', str(code_path), 'run', '--out',
                                    str(destination/'frozen-score-crossfit-summary.json')]}
    receipt_path = destination/'relocation-receipt.json'
    write_new(receipt_path, receipt)
    print(json.dumps({'receipt': str(receipt_path), 'sha256': digest(receipt_path),
                      'analysis_command': receipt['analysis_command'],
                      'production_was_not_run': True}))


if __name__ == '__main__':
    main()
