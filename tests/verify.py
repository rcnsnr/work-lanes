#!/usr/bin/env python3
"""Offline checks of the distributed template and fictional first path."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
errors = []
files = [p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts]
md_files = [p for p in files if p.suffix == '.md']
for path in md_files:
    text = path.read_text(encoding='utf-8')
    if not text.endswith('\n') or '\t' in text or re.search(r' +$', text, re.M):
        errors.append(f'{path.relative_to(root)}: Markdown whitespace')
    if text.count('```') % 2:
        errors.append(f'{path.relative_to(root)}: unclosed code fence')
    for target in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)', text):
        target = target.split('#', 1)[0]
        if target and not re.match(r'\w+://', target) and not (path.parent / target).exists():
            errors.append(f'{path.relative_to(root)}: missing link {target}')
for path in files:
    if path.suffix not in ('.md', '') or path.name == 'verify.py':
        continue
    text = path.read_text(encoding='utf-8')
    patterns = [r'gh[pousr]_[A-Za-z0-9]{30,}', r'-----BEGIN [A-Z ]*PRIVATE KEY-----', r'/home/[A-Za-z0-9_-]+/', r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b']
    if any(re.search(p, text) for p in patterns):
        errors.append(f'{path.relative_to(root)}: possible sensitive data')
contract = (root / 'docs/contract.md').read_text()
for phrase in ('one writer', 'checker', 'read it back', 'cursor only after', 'Duplicate', 'older revision', 'parked', 'offline / unverified', 'sent', 'started', 'committed locally', 'pushed', 'tests passed', 'accepted by user'):
    if phrase.lower() not in contract.lower():
        errors.append(f'contract: missing {phrase}')
rehearsal = (root / 'examples/rehearsal.md').read_text().lower()
for phrase in ('offline / unverified', 'stale', 'duplicate', 'sent', 'started', 'local commit', 'pushed', 'tests passed', 'accepted', 'parked', 'readback', 'cursor'):
    if phrase not in rehearsal:
        errors.append(f'rehearsal: missing {phrase}')
monitoring = (root / 'docs/scheduled-monitoring.md').read_text().lower()
for phrase in ('live read-only rehearsal', 'desired frequency', 'permitted', 'offline', 'last verified evidence', 'meaningful verified change', 'conflict', 'read it back', 'cursor', 'stop checking', 'do not create or enable a schedule', 'real decision or blocker'):
    if phrase not in monitoring:
        errors.append(f'scheduled monitoring: missing {phrase}')
for guide in ('README.md', 'docs/hizli-baslangic.md'):
    if 'scheduled-monitoring.md' not in (root / guide).read_text():
        errors.append(f'{guide}: missing scheduled monitoring link')
guide = (root / 'docs/apply-with-dot.md').read_text().lower()
for phrase in ('use this template', 'download zip', 'docs/board.md', 'docs/contract.md', 'docs/roles.md', 'docs/setup-prompt.md', 'docs/scheduled-monitoring.md', 'read-only', 'salt okunur', 'offline', 'fictional', 'kurgusal'):
    if phrase not in guide:
        errors.append(f'dot guide: missing {phrase}')
if 'docs/apply-with-dot.md' not in (root / 'README.md').read_text():
    errors.append('README.md: missing Dot guide link')
readme = (root / 'README.md').read_text()
for phrase in ('Who it is for', 'not a Codex UI', 'Fictional example', 'https://github.com/sponsors/rcnsnr'):
    if phrase not in readme:
        errors.append(f'README: missing {phrase}')
if (root / '.github/FUNDING.yml').read_text() != 'github: rcnsnr\n':
    errors.append('funding: unexpected sponsor configuration')
demo = (root / 'examples/demo.md').read_text().splitlines()
rows = [line for line in demo if line.startswith('| Sample guide |')]
if len(rows) != 1 or len(rows[0].split('|')) != 7:
    errors.append('demo: expected one lane with five fields')
if not any(line.startswith('Coordinator:') and 'Executor:' in line and '](' in line for line in demo):
    errors.append('demo: missing one-line detail and evidence link')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
print(f'PASS: {len(md_files)} Markdown files; local links, hygiene, sensitive-data patterns, contract and fictional rehearsal')
