#!/usr/bin/env python3
"""Check skill structure, references and basic frontmatter; no dependency required.

This static check is not an agent eval and does not prove actual runtime/visual parity.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'SKILL.md'
REQUIRED = (
    'references/input-contract.md',
    'references/workflow-pattern.md',
    'references/screen-contract.md',
    'references/asset-contract.md',
    'references/batch-implementation.md',
    'references/framework-checks.md',
    'references/visual-qa-checklist.md',
    'references/visual-acceptance-v2.md',
    'references/qa-report-template.md',
    'references/eval-cases.md',
    'references/design-handoff.md',
    'references/handoff-checklist.md',
)


def main():
    errors = []
    src = SKILL.read_text(encoding='utf-8') if SKILL.exists() else ''
    fm_match = re.match(r'\A---\s*\n(.*?)\n---\s*\n(.*)\Z', src, re.S)
    if not fm_match:
        errors.append('SKILL.md must have YAML-style frontmatter')
        fm, body = '', ''
    else:
        fm, body = fm_match.groups()
    name = re.search(r'^name:\s*(.+)$', fm, re.M)
    desc = re.search(r'^description:\s*(.+)$', fm, re.M)
    ver = re.search(r'^\s*version:\s*["\']?([^\s"\']+)', fm, re.M)
    if not name or name.group(1).strip() != ROOT.name:
        errors.append('frontmatter name must match directory')
    if not name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name.group(1).strip()):
        errors.append('name must be kebab-case')
    if not desc or not (1 <= len(desc.group(1).strip()) <= 1024):
        errors.append('description length must be 1..1024 chars')
    if not ver or ver.group(1) != '2.1.1':
        errors.append('version metadata must be 2.1.1')
    if len(src.splitlines()) > 500:
        errors.append('SKILL.md must be <=500 lines')

    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append('missing required file: ' + rel)
        if rel not in body:
            errors.append('SKILL.md does not route: ' + rel)

    files = [SKILL, ROOT / 'README.md', *list((ROOT / 'references').glob('*.md'))]
    pat = re.compile(r'(?<!!)\[[^\]]+\]\(([^\s)]+\.md(?:#[^)]*)?)\)')
    for file in files:
        if not file.is_file():
            continue
        text = file.read_text(encoding='utf-8')
        for link in pat.findall(text):
            path = link.split('#')[0]
            if path.startswith(('http://', 'https://')):
                continue
            if not (file.parent / path).resolve().is_file():
                errors.append(f'{file.relative_to(ROOT)}: unresolved link {path}')

    print('File count:', sum(1 for f in ROOT.rglob('*') if f.is_file()))
    print('SKILL.md line count:', len(src.splitlines()))
    if errors:
        for e in errors:
            print('FAIL:', e)
        sys.exit(1)
    print('PASS: V2.1.1 static structure and local reference links')
    print('NOTE: Real agent eval, visual QA and cross-platform checks NOT EXECUTED')


if __name__ == '__main__':
    main()
