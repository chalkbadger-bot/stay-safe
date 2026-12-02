import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FORMATS = {
    'json': ['--format', 'json'],
    'markdown': ['--format', 'markdown'],
    'sarif': ['--format', 'sarif'],
    'plain': [],
    'save': ['--save'],
}
TIMEOUT = 120


def lay_out(root, files):
    for part in ('home', 'files'):
        (root / part).mkdir(parents=True)
    for name, content in files.items():
        relative = Path(name)
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError(f'file name leaves the fixture folder: {name}')
        base = root if relative.parts[0] == 'home' else root / 'files'
        target = base / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8')


ALLOWED_ENV = {'CLAUDE_CONFIG_DIR', 'CLAUDE_CODE_REMOTE', 'CODEX_HOME'}


def fill(text, root):
    return text.replace('{files}', str(root / 'files')).replace('{home}', str(root / 'home'))


def invoke(root, label, run, agent, extra):
    filled = [fill(arg, root) for arg in run.get('args', [])]
    environment = {
        'HOME': str(root / 'home'),
        'PATH': os.defpath,
        'PYTHONPATH': str(REPO),
        'LANG': 'C.UTF-8',
    }
    for name, value in run.get('env', {}).items():
        if name not in ALLOWED_ENV:
            raise ValueError(f'environment variable not allowed in a case: {name}')
        environment[name] = fill(value, root)
    if run.get('cwd'):
        work = Path(fill(run['cwd'], root))
        work.mkdir(parents=True, exist_ok=True)
    else:
        work = root / f'work-{label}'
        work.mkdir()
    before = {path.name for path in work.iterdir()}
    command = [sys.executable, '-m', 'stay_safe', '--agent', agent, *filled, *extra]
    try:
        done = subprocess.run(command, cwd=work, env=environment, capture_output=True,
                              timeout=TIMEOUT)
        result = {'exit': done.returncode, 'stdout': done.stdout.decode('utf-8', 'replace'),
                  'stderr': done.stderr.decode('utf-8', 'replace')}
    except subprocess.TimeoutExpired:
        result = {'exit': None, 'stdout': '', 'stderr': f'timed out after {TIMEOUT}s'}
    new = sorted(path for path in work.iterdir() if path.is_file() and path.name not in before)
    result['saved'] = {path.name: path.read_text(encoding='utf-8', errors='replace') for path in new}
    for path in new:
        path.unlink()
    return result


def scrub(result, root):
    text = json.dumps(result, sort_keys=True)
    return text.replace(str(root), '<root>')


def observe(run, agent):
    outputs = []
    for _ in range(2):
        with tempfile.TemporaryDirectory(prefix='hunt-') as folder:
            root = Path(folder).resolve()
            lay_out(root, run.get('files', {}))
            observed = {label: invoke(root, label, run, agent, extra)
                        for label, extra in FORMATS.items()}
            outputs.append((observed, {label: scrub(result, root) for label, result in observed.items()}))
    first, second = outputs
    unstable = sorted(label for label in FORMATS if first[1][label] != second[1][label])
    return first[0], unstable


def matches_risk(risk, wanted):
    if risk.get('rule') != wanted.get('rule'):
        return False
    if 'entry' in wanted and risk.get('entry') != wanted['entry']:
        return False
    if 'explanation' in wanted and not re.search(wanted['explanation'], risk.get('explanation', '')):
        return False
    if 'evidence' in wanted and not any(re.search(wanted['evidence'], item)
                                        for item in risk.get('configured_evidence', [])):
        return False
    return True


def check(expect, observed):
    failures = []
    report = None
    try:
        report = json.loads(observed['json']['stdout'])
    except ValueError:
        failures.append('json: the JSON report did not parse')
    if 'exit' in expect:
        for label, result in observed.items():
            if result['exit'] != expect['exit']:
                failures.append(f'exit: {label} exited {result["exit"]}, expected {expect["exit"]}')
    risks = report.get('risks', []) if isinstance(report, dict) else []
    gaps = report.get('inspection_gaps', []) if isinstance(report, dict) else []
    gaps = [gap if isinstance(gap, str) else json.dumps(gap, sort_keys=True) for gap in gaps]
    if report is not None:
        for wanted in expect.get('risks_include', []):
            if not any(matches_risk(risk, wanted) for risk in risks):
                failures.append(f'risks_include: no finding matches {json.dumps(wanted, sort_keys=True)}')
        for unwanted in expect.get('risks_exclude', []):
            if any(matches_risk(risk, unwanted) for risk in risks):
                failures.append(f'risks_exclude: a finding matches {json.dumps(unwanted, sort_keys=True)}')
        if 'risks_count' in expect and len(risks) != expect['risks_count']:
            failures.append(f'risks_count: {len(risks)} findings, expected {expect["risks_count"]}')
        for pattern in expect.get('gaps_match', []):
            if not any(re.search(pattern, gap) for gap in gaps):
                failures.append(f'gaps_match: no inspection gap matches /{pattern}/')
        for pattern in expect.get('gaps_none_match', []):
            if any(re.search(pattern, gap) for gap in gaps):
                failures.append(f'gaps_none_match: an inspection gap matches /{pattern}/')
        if 'gaps_count' in expect and len(gaps) != expect['gaps_count']:
            failures.append(f'gaps_count: {len(gaps)} inspection gaps, expected {expect["gaps_count"]}')
    for pattern in expect.get('markdown_match', []):
        if not re.search(pattern, observed['markdown']['stdout']):
            failures.append(f'markdown_match: the Markdown report does not match /{pattern}/')
    for pattern in expect.get('markdown_none_match', []):
        if re.search(pattern, observed['markdown']['stdout']):
            failures.append(f'markdown_none_match: the Markdown report matches /{pattern}/')
    for secret in expect.get('absent', []):
        for label, result in observed.items():
            places = [result['stdout'], result['stderr'], *result['saved'].values()]
            if any(secret in place for place in places):
                failures.append(f'absent: {label} output contains the planted value {secret!r}')
    summary = {
        'exits': {label: result['exit'] for label, result in observed.items()},
        'risks': sorted(f'{risk.get("rule")} @ {risk.get("entry")}' for risk in risks),
        'gaps': gaps,
    }
    return failures, summary


def signature(failures):
    return ' | '.join(sorted({failure.split(':', 1)[0] for failure in failures}))


def keep(out, case, run, observed):
    folder = out / case['id'] / run['name']
    folder.mkdir(parents=True, exist_ok=True)
    for name, content in run.get('files', {}).items():
        target = folder / 'input' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8')
    for label, result in observed.items():
        (folder / f'{label}.stdout').write_text(result['stdout'], encoding='utf-8')
        (folder / f'{label}.stderr').write_text(result['stderr'], encoding='utf-8')
        (folder / f'{label}.exit').write_text(f'{result["exit"]}\n', encoding='utf-8')
        for name, content in result['saved'].items():
            (folder / f'{label}.saved.{name}').write_text(content, encoding='utf-8')


def revision():
    done = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=REPO, capture_output=True, text=True)
    return done.stdout.strip() or 'unknown'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('cases', help='JSON file holding a list of cases')
    parser.add_argument('out', help='folder for raw outputs and results.json')
    parser.add_argument('--expect-known', action='store_true',
                        help='fail unless every known-issue case reproduces and every control matches')
    options = parser.parse_args()
    cases = json.loads(Path(options.cases).read_text(encoding='utf-8'))
    out = Path(options.out)
    out.mkdir(parents=True, exist_ok=True)
    results = []
    problems = []
    for case in cases:
        for run in case['runs']:
            agent = run.get('agent', case.get('agent', 'codex'))
            observed, unstable = observe(run, agent)
            failures, summary = check(run.get('expect', {}), observed)
            if unstable:
                failures.append('unstable: two identical runs differed in ' + ', '.join(unstable))
            keep(out, case, run, observed)
            status = 'mismatch' if failures else 'match'
            results.append({
                'case': case['id'], 'run': run['name'], 'role': run.get('role', 'probe'),
                'agent': agent, 'claim': case.get('claim'), 'class': case.get('class'),
                'known_issue': case.get('known_issue'), 'status': status,
                'signature': signature(failures), 'failures': failures, 'observed': summary,
            })
            print(f'{status:8} {case["id"]} / {run["name"]} ({run.get("role", "probe")})')
            for failure in failures:
                print(f'         - {failure}')
        if options.expect_known and case.get('known_issue'):
            mine = [result for result in results if result['case'] == case['id']]
            if not any(r['role'] == 'probe' and r['status'] == 'mismatch' for r in mine):
                problems.append(f'{case["id"]}: the known issue {case["known_issue"]} did not reproduce')
            for result in mine:
                if result['role'] == 'control' and result['status'] != 'match':
                    problems.append(f'{case["id"]} / {result["run"]}: the control did not match')
    record = {'stay_safe_revision': revision(), 'python': sys.version.split()[0],
              'platform': sys.platform, 'cases_file': str(options.cases), 'results': results}
    (out / 'results.json').write_text(json.dumps(record, indent=1) + '\n', encoding='utf-8')
    counts = {}
    for result in results:
        counts[result['status']] = counts.get(result['status'], 0) + 1
    print('totals: ' + ', '.join(f'{count} {status}' for status, count in sorted(counts.items())))
    for problem in problems:
        print(f'PROBLEM {problem}')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
