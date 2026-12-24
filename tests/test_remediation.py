"""Regression tests for the audit remediation: checkpoint manifest checks, the FPRM and Maze-Hard pinned hashes,
the Maze-Unique test gate and the graph-coloring summary's independence from raw data."""
import dataclasses
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def test_checkpoint_verify_rejects_changed_file(tmp_path, monkeypatch):
    from checkpoints import load as L
    folder = tmp_path / 'model'
    folder.mkdir()
    (folder / 'weights.pt').write_bytes(b'weights')
    digest = hashlib.sha256(b'weights').hexdigest()
    monkeypatch.setattr(L, 'MANIFEST', {'toy': {'models': [{'folder': str(folder), 'sha256': {'weights.pt': digest}}]}})
    L.verify('toy')
    (folder / 'weights.pt').write_bytes(b'changed')
    with pytest.raises(SystemExit, match='files differ from checkpoints/manifest.json'):
        L.verify('toy')


def test_evaluate_entry_verifies_before_loading(tmp_path, monkeypatch):
    from checkpoints import evaluate, load as L
    folder = tmp_path / 'model'
    folder.mkdir()
    (folder / 'model.pt').write_bytes(b'not the recorded checkpoint')
    monkeypatch.setattr(L, 'MANIFEST', {'toy': {'models': [{'folder': str(folder), 'sha256': {'model.pt': '0' * 64}}]}})
    monkeypatch.setattr(L, 'ROOT', tmp_path)
    with pytest.raises(SystemExit, match='files differ from checkpoints/manifest.json'):
        evaluate.entry('toy', 0)


def load_fprm_common():
    spec = importlib.util.spec_from_file_location('fprm_common', ROOT / 'baselines' / 'fprm' / 'common.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_fprm_load_rejects_unpinned_checkpoint(tmp_path):
    common = load_fprm_common()
    (tmp_path / common.CHECKPOINT).write_bytes(b'not the pinned checkpoint')
    (tmp_path / 'all_config.yaml').write_bytes(b'arch: {}\n')
    common.HF = tmp_path
    with pytest.raises(SystemExit, match='does not match the pinned'):
        common.load(batch_size=1)


def test_maze_learned_rejects_modified_csv(tmp_path, monkeypatch):
    from cram import maze_learned as M
    monkeypatch.setattr(M, 'DATA', tmp_path)
    (tmp_path / 'train.csv').write_text('source,question,answer,rating\n')
    with pytest.raises(SystemExit, match='does not match the pinned'):
        M.load('train')


def test_maze_unique_test_gate(tmp_path, monkeypatch):
    import maze_unique as U
    monkeypatch.setattr(U, 'HERE', tmp_path)
    run = 'runs/x'
    (tmp_path / run).mkdir(parents=True)
    sc = U.Search()
    with pytest.raises(SystemExit, match='test on hold'):
        U.test_gate(run, sc)
    (tmp_path / run / 'test-approved').write_text('')
    U.test_gate(run, sc)
    (tmp_path / run / 'test-approved').unlink()
    rec = {'n': 100, 'solved': 100, 'wrong_stops': 0, 'search': dataclasses.asdict(sc)}
    (tmp_path / run / 'score-dev100-gibbs.json').write_text(json.dumps(rec))
    U.test_gate(run, sc)
    rec['wrong_stops'] = 1
    (tmp_path / run / 'score-dev100-gibbs.json').write_text(json.dumps(rec))
    with pytest.raises(AssertionError, match='dev gate failed'):
        U.test_gate(run, sc)


def test_graph_coloring_summary_does_not_read_data(tmp_path, monkeypatch):
    import graph_coloring as GC
    monkeypatch.setattr(GC, 'ROOT', tmp_path)
    monkeypatch.setattr(GC.G, 'DATA', tmp_path / 'missing-data')
    calls = []
    monkeypatch.setattr(GC, 'summary', lambda a: calls.append('summary'))
    monkeypatch.setattr(GC, 'record_data', lambda *a: calls.append('record_data'))
    monkeypatch.setattr(sys, 'argv', ['graph_coloring.py', '--mode', 'summary'])
    GC.main()
    assert calls == ['summary']


def test_graph_coloring_record_data_merges(tmp_path, monkeypatch):
    import graph_coloring as GC
    data = tmp_path / 'data'
    for n in (8, 10):
        for s in ('train', 'test'):
            folder = data / f'graph-coloring-{n}' / s
            folder.mkdir(parents=True)
            for k in ('inputs', 'labels'):
                (folder / f'all__{k}.npy').write_bytes(f'{n}-{s}-{k}'.encode())
    monkeypatch.setattr(GC, 'ROOT', tmp_path / 'runs')
    monkeypatch.setattr(GC.G, 'DATA', data)
    GC.record_data(8, 'train')
    GC.record_data(10, 'test')
    rec = json.loads((tmp_path / 'runs' / 'data.json').read_text())
    assert set(GC.G.SOURCE) | {
        'graph-coloring-8/train/all__inputs.npy', 'graph-coloring-8/train/all__labels.npy',
        'graph-coloring-10/test/all__inputs.npy', 'graph-coloring-10/test/all__labels.npy',
    } == set(rec)
