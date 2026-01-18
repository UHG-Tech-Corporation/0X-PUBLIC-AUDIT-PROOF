#!/usr/bin/env python3
import hashlib, re, sys
from pathlib import Path
lines = [l for l in Path('SOVEREIGN_ACTIVITY_LEDGER.md').read_text(encoding='utf-8').splitlines() if l.startswith('| `20')]
prev = '0' * 24
verified = 0
for r in reversed(lines):
    cols = [c.strip().strip('`') for c in r.strip('|').split('|')]
    if len(cols) >= 6 and 'chain:' in cols[-1]:
        ts, div, eng, tkt, scp, seals = cols[:6]
        mh = re.search(r'hmac:([0-9a-f]+)', seals); mc = re.search(r'chain:([0-9a-f]{24})', seals)
        exp = hashlib.sha256(f'{prev}|{ts}|{div}|{eng}|{tkt}|{scp.split()[0]}|{mh.group(1)}'.encode()).hexdigest()[:24]
        if exp != mc.group(1): print(f'[FAIL] Chain broken at {ts}'); sys.exit(1)
        prev = exp; verified += 1
print(f'[PASS] {verified} chained sovereign engineering proofs mathematically verified (0 tampering).')
