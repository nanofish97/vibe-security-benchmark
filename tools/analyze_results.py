import json
import os
import re
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with open(os.path.join(BASE, 'manifest.json')) as f:
    manifest = json.load(f)

ground_truth = manifest['vulnerabilities']

vuln_by_file = defaultdict(list)
for v in ground_truth:
    key = v['file'].replace('\\', '/')
    vuln_by_file[key].append(v)

def file_matches(f, fixture_path):
    f = f.replace('\\', '/')
    fp = fixture_path.replace('\\', '/')
    f_short = f.split('/')[-1] if '/' in f else f
    fp_short = fp.split('/')[-1]
    if f_short == fp_short:
        return True
    if f.endswith(fp):
        return True
    if fp in f:
        return True
    if f in fp:
        return True
    return False

def line_in_range(vuln_line, result_line, tolerance=3):
    return abs(vuln_line - result_line) <= tolerance

def match_vibecheck(vibecheck_path):
    with open(vibecheck_path, encoding='utf-16') as f:
        data = json.load(f)
    findings = data.get('findings', [])
    tp = set()
    fp_list = []
    for finding in findings:
        matched = False
        fpath = finding.get('file', '')
        fline = finding.get('line', 0)
        fmsg = finding.get('message', '').lower()
        for v in ground_truth:
            vpath = v['file']
            if not file_matches(fpath, vpath):
                continue
            if not line_in_range(v['line'], fline):
                continue
            vtype = v['type'].lower()
            vdesc = v['description'].lower()
            if vtype in fmsg or vdesc in fmsg or any(k in fmsg for k in vtype.replace('-', ' ').split()):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'xss' and ('innerhtml' in fmsg or 'xss' in fmsg):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'sql-injection' and ('sql' in fmsg or 'concat' in fmsg):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'hardcoded-secret' and ('secret' in fmsg or 'hardcoded' in fmsg):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'code-injection' and ('eval' in fmsg or 'exec' in fmsg or 'code execution' in fmsg):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'command-injection' and ('shell' in fmsg or 'os.system' in fmsg or 'exec' in fmsg):
                tp.add(v['id'])
                matched = True
                break
        if not matched:
            fp_list.append(finding)
    return tp, fp_list

def match_bandit(bandit_path):
    with open(bandit_path, encoding='utf-8') as f:
        data = json.load(f)
    results = data.get('results', [])
    tp = set()
    fp_list = []
    for r in results:
        matched = False
        fpath = r.get('filename', '')
        fline = r.get('line_number', 0)
        ftext = r.get('issue_text', '').lower()
        ftest = r.get('test_id', '').lower()
        for v in ground_truth:
            vpath = v['file']
            if not file_matches(fpath, vpath):
                continue
            if not line_in_range(v['line'], fline, tolerance=6):
                continue
            vtype = v['type'].lower()
            if vtype in ftext or vtype in ftest:
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'hardcoded-secret' and ('hardcoded password' in ftext or 'hardcoded' in ftext):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'sql-injection' and 'sql injection' in ftext:
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'weak-crypto' and ('weak' in ftext or 'md5' in ftext or 'sha1' in ftext or 'des' in ftext or 'pycrypto' in ftext):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'command-injection' and ('shell' in ftext or 'subprocess' in ftext):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'insecure-deserialization' and ('pickle' in ftext or 'yaml' in ftext or 'unsafe' in ftext):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'code-injection' and ('eval' in ftext or 'exec' in ftext):
                tp.add(v['id'])
                matched = True
                break
        if not matched:
            fp_list.append(r)
    return tp, fp_list

def match_semgrep(path):
    with open(path, encoding='utf-8') as f:
        content = f.read()
    try:
        data = json.loads(content)
    except:
        lines = content.split('\n')
        json_start = next(i for i, l in enumerate(lines) if l.strip().startswith('{"version"'))
        data = json.loads('\n'.join(lines[json_start:]))
    results = data.get('results', [])
    tp = set()
    fp_list = []
    for r in results:
        matched = False
        fpath = r.get('path', '')
        fline = r.get('start', {}).get('line', 0)
        fmsg = r.get('extra', {}).get('message', '').lower()
        check_id = r.get('check_id', '').lower()
        combined = fmsg + ' ' + check_id
        metadata = r.get('extra', {}).get('metadata', {})
        cwe_list = metadata.get('cwe', [])
        cwe_str = ' '.join(cwe_list).lower() if isinstance(cwe_list, list) else str(cwe_list).lower()
        for v in ground_truth:
            vpath = v['file']
            if not file_matches(fpath, vpath):
                continue
            if not line_in_range(v['line'], fline, tolerance=5):
                continue
            vtype = v['type'].lower()
            vcwe = v.get('cwe', '').lower()
            if vtype in combined or vcwe in cwe_str:
                tp.add(v['id'])
                matched = True
                break
            if vcwe and vcwe in cwe_str:
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'hardcoded-secret' and ('hardcoded' in combined or 'secret' in combined or 'password' in combined):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'sql-injection' and ('sql' in combined or 'injection' in combined):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'xss' and ('xss' in combined or 'sanitiz' in combined):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'command-injection' and ('command' in combined or 'injection' in combined or 'shell' in combined):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'missing-auth' and ('auth' in combined or 'csrf' in combined or 'session' in combined):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'weak-crypto' and ('weak' in combined or 'md5' in combined or 'sha1' in combined or 'des' in combined or 'ecb' in combined):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'idor' and ('idor' in combined or 'authorization' in combined or 'ownership' in combined):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'ssrf' and ('ssrf' in combined or 'server-side request' in combined):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'path-traversal' and ('path' in combined or 'traversal' in combined or 'directory' in combined):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'insecure-deserialization' and ('deserial' in combined or 'pickle' in combined or 'yaml' in combined):
                tp.add(v['id'])
                matched = True
                break
            if vtype == 'prototype-pollution' and ('prototype' in combined or 'pollution' in combined):
                tp.add(v['id'])
                matched = True
                break
        if not matched:
            fp_list.append(r)
    return tp, fp_list

def compute_metrics(tp, tool_name):
    all_vuln_ids = set(v['id'] for v in ground_truth)
    fn = all_vuln_ids - tp
    total = len(all_vuln_ids)
    return {
        'tool': tool_name,
        'tp': len(tp),
        'fn': len(fn),
        'total': total,
        'recall': round(len(tp) / total * 100, 1) if total > 0 else 0,
        'missed': sorted([v['id'] + ': ' + v['description'][:60] for v in ground_truth if v['id'] in fn], key=lambda x: x)
    }

def compute_by_class(tp_set):
    classes = defaultdict(lambda: {'tp': 0, 'total': 0, 'missed_ids': []})
    for v in ground_truth:
        c = v['type']
        classes[c]['total'] += 1
        if v['id'] in tp_set:
            classes[c]['tp'] += 1
        else:
            classes[c]['missed_ids'].append(v['id'])
    result = {}
    for c, vals in sorted(classes.items()):
        result[c] = {
            'tp': vals['tp'],
            'total': vals['total'],
            'recall': round(vals['tp'] / vals['total'] * 100, 1) if vals['total'] > 0 else 0
        }
    return result

print("=" * 90)
print("VIBE SECURITY BENCHMARK - RESULTS ANALYSIS")
print("=" * 90)
print(f"\nTotal vulnerabilities in manifest: {len(ground_truth)}")
print(f"Total fixture files: {manifest['total_fixture_files']}")
print(f"Clean (benign) files: {manifest['total_clean_files']}")

results_dir = os.path.dirname(BASE)
vibecheck_tp, vibecheck_fp = match_vibecheck(os.path.join(results_dir, 'vibecheck_results.json'))
bandit_tp, bandit_fp = match_bandit(os.path.join(results_dir, 'bandit_results.json'))
semgrep_tp, semgrep_fp = match_semgrep(os.path.join(results_dir, 'semgrep_results.json'))

tools = {
    'VibeCheck (AI Slop Scanner)': vibecheck_tp,
    'Bandit (Python SAST)': bandit_tp,
    'Semgrep (Multi-Language SAST)': semgrep_tp,
}

print("\n" + "=" * 90)
print("OVERALL RECALL (Detection Rate)")
print("=" * 90)
print(f"{'Tool':<40} {'TP':>5} {'FN':>5} {'Total':>7} {'Recall':>8}")
print("-" * 70)
for name, tp_set in sorted(tools.items()):
    m = compute_metrics(tp_set, name)
    print(f"{name:<40} {m['tp']:>5} {m['fn']:>5} {m['total']:>7} {m['recall']:>7}%")

print("\n" + "=" * 90)
print("RECALL BY VULNERABILITY CLASS")
print("=" * 90)
class_names = set(v['type'] for v in ground_truth)
header = f"{'Class':<30}"
for name in sorted(tools.keys()):
    header += f" {name[:20]:>20}"
print(header)
print("-" * (30 + 20 * len(tools)))
for cls in sorted(class_names):
    row = f"{cls:<30}"
    for name, tp_set in sorted(tools.items()):
        bc = compute_by_class(tp_set)
        c = bc.get(cls, {'recall': 0, 'tp': 0, 'total': 0})
        row += f" {str(c['tp'])+'/'+str(c['total']):>8} ({c['recall']:>5}%)"
    print(row)

print("\n" + "=" * 90)
print("TOP MISSED VULNERABILITIES (across all tools)")
print("=" * 90)
all_tps = {'vibecheck': vibecheck_tp, 'bandit': bandit_tp, 'semgrep': semgrep_tp}
miss_count = defaultdict(list)
for v in ground_truth:
    missed_by = []
    for tname, tp_set in all_tps.items():
        if v['id'] not in tp_set:
            missed_by.append(tname)
    miss_count[v['id']].extend(missed_by)
for vid, missed_by in sorted(miss_count.items()):
    if len(missed_by) >= 2:
        v = next(x for x in ground_truth if x['id'] == vid)
        print(f"  {vid} [{v['type']}] {v['description'][:70]}")
        print(f"      Missed by: {', '.join(missed_by)}")

print("\n" + "=" * 90)
print("FALSE POSITIVE ANALYSIS")
print("=" * 90)
fp_counts = {
    'VibeCheck': len(vibecheck_fp),
    'Bandit': len(bandit_fp),
    'Semgrep': len(semgrep_fp),
}
print(f"{'Tool':<20} {'FP Count':>10}")
print("-" * 35)
for name, count in sorted(fp_counts.items()):
    print(f"{name:<20} {count:>10}")

print("\n" + "=" * 90)
print("SUMMARY TABLE (Combined)")
print("=" * 90)
print(f"\n{'Tool':<40} {'Recall':>8} {'FP':>5} {'Coverage':>30}")
print("-" * 85)
results_list = []
for name, tp_set in sorted(tools.items()):
    m = compute_metrics(tp_set, name)
    fp = len([x for x in [vibecheck_fp, bandit_fp, semgrep_fp][list(tools.keys()).index(name)]]) if name in list(tools.keys())[0:1] else 0
    results_list.append((name, m['recall'], fp))
for name, recall, fp in results_list:
    print(f"{name:<40} {recall:>7}% {fp:>5}")

print("\n\n" + "=" * 90)
print("CLASS-BY-CLASS DETAILED TABLE")
print("=" * 90)
print(f"\n{'Class':<25} {'Total':>6} {'VibeCheck':>12} {'Bandit':>12} {'Semgrep':>12}")
print("-" * 70)
for cls in sorted(class_names):
    total = sum(1 for v in ground_truth if v['type'] == cls)
    vbc = compute_by_class(vibecheck_tp).get(cls, {}).get('recall', 0)
    bdc = compute_by_class(bandit_tp).get(cls, {}).get('recall', 0)
    sgc = compute_by_class(semgrep_tp).get(cls, {}).get('recall', 0)
    print(f"{cls:<25} {total:>6} {vbc:>10}% {bdc:>10}% {sgc:>10}%")
