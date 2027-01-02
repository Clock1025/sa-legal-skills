#!/usr/bin/env python3
"""Fresh-checkout static/package checks; no model or legal-quality claims."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import BadZipFile, ZipFile

SKILLS = ('regulation-review', 'large-scale-reform', 'amendment-drafting')
GUIDE = 'FOR-AI.md'
READ_TO_END = re.compile(r'\n---\n\n這份規則到此結束。確認碼：(\S+)\n\Z')
BASE_MEMBERS = ('START-HERE.md', GUIDE, 'LICENSE', *(f'skills/{s}/SKILL.md' for s in SKILLS))
WORD_TEMPLATE = 'skills/amendment-drafting/assets/proposal-template.docx'
MODES = 'skills/amendment-drafting/modes'
MODE_HEADER = re.compile(r'---\nmode: ([a-z-]+)\nstatus: (testing|prerelease|accepted)\n---\n')
WORD_TEMPLATE_PARTS = ('[Content_Types].xml', '_rels/.rels', 'docProps/core.xml', 'word/_rels/document.xml.rels',
                       'word/document.xml', 'word/settings.xml', 'word/styles.xml')
PACKAGED = {'prerelease': ('prerelease', 'accepted'), 'stable': ('accepted',)}
BETA = re.compile(r'v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)-beta\.(0|[1-9][0-9]*)')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def mode_statuses(root):
    """Each document mode file states its own acceptance status."""
    statuses = {}
    for path in sorted((root / MODES).glob('*.md')):
        header = MODE_HEADER.match(path.read_text(encoding='utf-8'))
        require(header is not None and header.group(1) == path.stem,
                f'invalid document mode header: {MODES}/{path.name}')
        statuses[path.stem] = header.group(2)
    require(bool(statuses), f'missing document mode files: {MODES}')
    return statuses


def members(root, channel='prerelease'):
    """Release files: the fixed six, the Word template and the document modes that may be published."""
    return (*BASE_MEMBERS, WORD_TEMPLATE,
            *(f'{MODES}/{mode}.md' for mode, status in mode_statuses(root).items() if status in PACKAGED[channel]))


def validate_modes(root):
    text = (root / 'skills/amendment-drafting/SKILL.md').read_text(encoding='utf-8')
    statuses = mode_statuses(root)
    for mode, status in statuses.items():
        rows = [line for line in text.splitlines() if line.startswith('|') and f'(modes/{mode}.md)' in line]
        require(len(rows) == 1, f'Skill must list the document mode once: {mode}')
        require(rows[0].split('|')[4].strip().split(' ')[0] == status,
                f'document mode status differs from its file: {mode}')
    listed = set(re.findall(r'\(modes/([a-z-]+)\.md\)', text))
    require(listed == set(statuses), f'Skill lists unknown document modes: {sorted(listed ^ set(statuses))}')


def validate_read_to_end(root):
    """Each rule file ends with its own code, so a person can tell whether the AI read to the last line."""
    names = [*(f'skills/{skill}/SKILL.md' for skill in SKILLS), *(f'{MODES}/{mode}.md' for mode in mode_statuses(root))]
    codes = {}
    for name in names:
        found = READ_TO_END.search((root / name).read_text(encoding='utf-8'))
        require(found is not None, f'missing read-to-end code in the last line: {name}')
        codes[name] = found.group(1)
    require(len(set(codes.values())) == len(codes), 'read-to-end codes must differ')
    for name in (GUIDE, 'README.md', 'START-HERE.md'):  # Showing a code here would let an unread file pass.
        text = (root / name).read_text(encoding='utf-8')
        require(not any(code in text for code in codes.values()), f'read-to-end code is given away in {name}')


def validate_word_template(root):
    """The public template stays blank: no names, comments, revisions, macros or outside links."""
    path = root / WORD_TEMPLATE
    require(path.is_file(), f'missing required file: {WORD_TEMPLATE}')
    with ZipFile(path) as archive:
        require(archive.testzip() is None, 'Word template CRC integrity failure')
        names = sorted(archive.namelist())
        require(names == sorted(WORD_TEMPLATE_PARTS), f'Word template has unexpected parts: {names}')
        parts = {name: archive.read(name).decode('utf-8') for name in names}
    require(re.search(r'<\w+:(creator|lastModifiedBy|description|keywords)\b', parts['docProps/core.xml']) is None,
            'Word template stores personal data')
    require(not any('TargetMode="External"' in text for text in parts.values()), 'Word template links outside the file')
    require(re.search(r'<w:(ins|del|commentReference)\b|w:rsid', parts['word/document.xml']) is None,
            'Word template contains revision marks or comments')


def validate_sources(root):
    for name in (*BASE_MEMBERS, 'README.md', 'scripts/package-release.sh'):
        require((root / name).is_file(), f'missing required file: {name}')
        require(bool((root / name).read_text(encoding='utf-8').strip()), f'empty file: {name}')
    for skill in SKILLS:
        path = f'skills/{skill}/SKILL.md'
        text = (root / path).read_text(encoding='utf-8')
        parts = text.split('---\n', 2)
        require(text.startswith('---\n') and len(parts) == 3, f'invalid frontmatter: {path}')
        header = parts[1].splitlines()
        require(f'name: {skill}' in header, f'Skill name mismatch: {path}')
        require(any(line.startswith('description: ') and line[13:].strip() for line in header),
                f'missing description: {path}')
        require(parts[2].strip().startswith('# '), f'missing Skill heading: {path}')
        for entry in ('README.md', 'START-HERE.md'):
            require(path in (root / entry).read_text(encoding='utf-8'), f'{entry} does not name {path}')
    validate_modes(root)
    validate_word_template(root)
    validate_read_to_end(root)


def validate_zip(root, archive, channel='prerelease'):
    expected = members(root, channel)
    with ZipFile(archive) as zipped:
        names = zipped.namelist()
        require(len(names) == len(expected) and set(names) == set(expected),
                f'ZIP members mismatch: {names}')
        require(zipped.testzip() is None, 'ZIP CRC integrity failure')
        for name in expected:
            info = zipped.getinfo(name)
            require(not info.is_dir() and not info.flag_bits & 1, f'invalid ZIP member: {name}')
            require(zipped.read(name) == (root / name).read_bytes(), f'ZIP content mismatch: {name}')
        with tempfile.TemporaryDirectory(prefix='sa-unzip-') as directory:
            zipped.extractall(directory)
            for name in expected:
                require((Path(directory) / name).read_bytes() == (root / name).read_bytes(),
                        f'extracted content mismatch: {name}')


def validate_package(root, channel='prerelease'):
    validate_sources(root)
    subprocess.run(['bash', '-n', 'scripts/package-release.sh'], cwd=root, check=True)
    output = root / 'sa-legal-skills.zip'
    digests = []
    for _ in range(2):
        # Each build starts without an output from a previous invocation.
        output.unlink(missing_ok=True)
        subprocess.run(['bash', 'scripts/package-release.sh', channel], cwd=root, check=True)
        validate_zip(root, output, channel)
        digests.append(hashlib.sha256(output.read_bytes()).hexdigest())
    require(digests[0] == digests[1], 'independent package SHA-256 values differ')
    print(f'PASS: {channel} package, sources, ZIP members/bytes/CRC/extraction, deterministic SHA-256 {digests[0]}')


def validate_beta(root, tag, develop_ref='refs/remotes/origin/develop'):
    require(BETA.fullmatch(tag) is not None, f'illegal Beta tag: {tag!r}')
    def git(*args):
        return subprocess.check_output(['git', *args], cwd=root, text=True).strip()
    require(git('rev-parse', '--is-shallow-repository') == 'false',
            'Beta validation requires complete Git history; shallow checkout rejected')
    branch = subprocess.run(['git', 'rev-parse', '--verify', f'{develop_ref}^{{commit}}'],
                            cwd=root, capture_output=True, text=True)
    require(branch.returncode == 0, f'develop history ref missing or invalid: {develop_ref}')
    commit = git('rev-parse', '--verify', f'refs/tags/{tag}^{{commit}}')
    require(git('rev-parse', 'HEAD') == commit, 'checkout HEAD is not the Beta tag commit')
    result = subprocess.run(['git', 'merge-base', '--is-ancestor', commit, develop_ref], cwd=root)
    require(result.returncode == 0, 'Beta tag commit is not in develop history (or history unavailable)')
    print(f'PASS: Beta tag {tag} resolves to checked-out develop-history commit {commit}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--beta-tag')
    parser.add_argument('--channel', choices=sorted(PACKAGED), default='prerelease')
    args = parser.parse_args()
    try:
        if args.beta_tag is not None:
            validate_beta(args.root, args.beta_tag)
        validate_package(args.root, args.channel)
    except (ValueError, OSError, BadZipFile, subprocess.SubprocessError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
