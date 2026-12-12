#!/usr/bin/env python3

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

root = Path(__file__).resolve().parents[1]
scenarios = ['valid', 'invalid-version', 'missing-changelog', 'changed-skill',
             'extra-file', 'symlink', 'existing-artifact']
for scenario in scenarios:
    with tempfile.TemporaryDirectory() as temporary:
        target = Path(temporary)
        for directory in ['scripts', 'references', 'agents', 'evals', 'publishing', 'assets']:
            shutil.copytree(root / directory, target / directory)
        for filename in ['SKILL.md', 'VERSION', 'CHANGELOG.md', 'LICENSE']:
            shutil.copyfile(root / filename, target / filename)
        version = (target / 'VERSION').read_text().strip()
        skill = target
        dist = target / 'dist'
        name = f'grill-my-research-{version}.zip'
        if scenario == 'valid':
            (target / '.env').write_text('PRIVATE_VALUE=must-not-ship\n')
        if scenario == 'invalid-version':
            (target / 'VERSION').write_text('../invalid\n')
        elif scenario == 'missing-changelog':
            (target / 'CHANGELOG.md').write_text('# Changelog\n')
        elif scenario == 'changed-skill':
            with (skill / 'SKILL.md').open('a') as entry:
                entry.write('\nChanged after evaluation.\n')
        elif scenario == 'extra-file':
            (skill / 'references/.unexpected').write_text('Not evaluated.\n')
        elif scenario == 'symlink':
            (skill / 'references/linked-version').symlink_to(target / 'VERSION')
        elif scenario == 'existing-artifact':
            dist.mkdir()
            (dist / name).write_bytes(b'Previously built content')
        command = [sys.executable, str(target / 'scripts/build-release.py'),
                   '--evals', 'evals/results/2026-11-02']
        result = subprocess.run(command, cwd=target, capture_output=True, text=True)
        if (result.returncode == 0) != (scenario == 'valid'):
            sys.exit(f'FAIL: {scenario}\n{result.stdout}{result.stderr}')
        if scenario == 'valid':
            before = {path.name: path.read_bytes() for path in dist.iterdir()}
            digest = hashlib.sha256(before[name]).hexdigest()
            assert before[f'{name}.sha256'] == f'{digest}  {name}\n'.encode()
            with zipfile.ZipFile(dist / name) as bundle:
                expected = {'SKILL.md': (skill / 'SKILL.md').read_bytes()}
                expected.update({p.relative_to(skill).as_posix(): p.read_bytes()
                                 for directory in ('references', 'agents')
                                 for p in (skill / directory).rglob('*') if p.is_file()})
                expected['LICENSE'] = (target / 'LICENSE').read_bytes()
                assert {item: bundle.read(item) for item in bundle.namelist()} == expected
                assert 'SKILL.md' in bundle.namelist()
            repeated = subprocess.run(command, cwd=target, capture_output=True, text=True)
            assert repeated.returncode == 0, repeated.stderr
            assert before == {path.name: path.read_bytes() for path in dist.iterdir()}
            wb_command = command + ['--workbuddy']
            wb_result = subprocess.run(wb_command, cwd=target, capture_output=True, text=True)
            assert wb_result.returncode == 0, wb_result.stderr
            wb_path = dist / f'grill-my-research-{version}-workbuddy.zip'
            wb_bytes = wb_path.read_bytes()
            with zipfile.ZipFile(wb_path) as bundle:
                assert set(bundle.namelist()) == set(expected) | {'assets/logo.png'}
                entry = bundle.read('SKILL.md').decode()
                original = (skill / 'SKILL.md').read_text()
                metadata = json.loads((target / 'publishing/workbuddy.json').read_text())
                additions = ''.join(f'{key}: {json.dumps(value, ensure_ascii=False)}\n'
                                    for key, value in {'version': version, **metadata}.items())
                assert entry == original.replace('---\n', '---\n' + additions, 1)
                for filename, data in expected.items():
                    if filename != 'SKILL.md':
                        assert bundle.read(filename) == data
                assert bundle.read('assets/logo.png') == (target / 'assets/logo.png').read_bytes()
            assert subprocess.run(wb_command, cwd=target, capture_output=True).returncode == 0
            assert wb_path.read_bytes() == wb_bytes
            (target / 'publishing/workbuddy.json').write_text('{}')
            assert subprocess.run(wb_command, cwd=target, capture_output=True).returncode != 0
        elif scenario == 'existing-artifact':
            assert list(dist.iterdir()) == [dist / name]
            assert (dist / name).read_bytes() == b'Previously built content'
        else:
            assert not dist.exists(), 'Rejected input created release artifacts'
        print(f'PASS: {scenario}')
