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
    with pytest.raises(SystemExit, match='dev gate failed'):
        U.test_gate(run, sc)


def test_nqueens_load_rejects_modified_array(tmp_path, monkeypatch):
    from cram import nqueens_data as N
    monkeypatch.setattr(N, 'DATA', tmp_path)
    folder = tmp_path / 'nqueens-8' / 'test'
    folder.mkdir(parents=True)
    for name in ('inputs', 'labels', 'num_solutions'):
        (folder / f'all__{name}.npy').write_bytes(b'not the pinned array')
    with pytest.raises(SystemExit, match='does not match the pinned'):
        N.load_split(8, 'test')
    with pytest.raises(SystemExit, match='does not match the pinned'):
        N.load_tokens(8, 'test')


def test_graph_coloring_load_rejects_modified_array(tmp_path, monkeypatch):
    from cram import graph_coloring_data as G
    monkeypatch.setattr(G, 'DATA', tmp_path)
    folder = tmp_path / 'graph-coloring-8' / 'test'
    folder.mkdir(parents=True)
    for name in ('inputs', 'labels'):
        (folder / f'all__{name}.npy').write_bytes(b'not the pinned array')
    with pytest.raises(SystemExit, match='does not match the pinned'):
        G.load_split(8, 'test')


def test_python_O_still_enforces_checks(tmp_path):
    import subprocess
    probe = tmp_path / 'probe_o.py'
    probe.write_text(
        "import dataclasses, pathlib, sys\n"
        f"sys.path.insert(0, {str(ROOT / 'experiments')!r})\n"
        f"sys.path.insert(0, {str(ROOT)!r})\n"
        "from cram import maze_unique as M\n"
        f"M.EQR = pathlib.Path({str(tmp_path)!r})\n"
        "(M.EQR / 'train').mkdir(parents=True, exist_ok=True)\n"
        "(M.EQR / 'train/all__inputs.npy').write_bytes(b'x')\n"
        "try:\n"
        "    M._read('train/all__inputs.npy')\n"
        "except SystemExit:\n"
        "    print('dataset-rejected')\n"
        "else:\n"
        "    raise SystemExit('dataset accepted under -O')\n"
        "import maze_unique as U\n"
        "U.HERE = pathlib.Path(" + repr(str(tmp_path)) + ")\n"
        "run = 'runs/x'\n"
        "(U.HERE / run).mkdir(parents=True, exist_ok=True)\n"
        "try:\n"
        "    U.test_gate(run, U.Search())\n"
        "except SystemExit:\n"
        "    print('gate-rejected')\n"
        "else:\n"
        "    raise SystemExit('gate accepted under -O')\n"
    )
    result = subprocess.run([sys.executable, '-O', str(probe)], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert 'dataset-rejected' in result.stdout
    assert 'gate-rejected' in result.stdout


def test_safe_checkpoint_unpickler_rejects_disallowed_global(tmp_path):
    import os
    import pickle
    import torch
    spec = importlib.util.spec_from_file_location('frm_safe', ROOT / 'baselines' / 'frm' / 'adapters' / 'frm_reproduction.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    good = tmp_path / 'good.pt'
    torch.save({'model': {'w': torch.ones(2)}, 'step': 7, 'config': {'a': [1, 2]}}, good)
    assert mod.safe_load(good)['step'] == 7

    class Disallowed:
        def __reduce__(self):
            return (os.system, ('true',))

    bad = tmp_path / 'bad.pt'
    torch.save({'x': Disallowed()}, bad)
    with pytest.raises(pickle.UnpicklingError, match='refused global'):
        mod.safe_load(bad)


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
