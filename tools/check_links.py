#!/usr/bin/env python3
"""Asks every web address in docs/links/*.csv for a page and prints the ones that do not answer 200.
About 5 minutes:  python3 tools/check_links.py   (needs curl; LinkedIn and Facebook always refuse robots)"""
import concurrent.futures as cf, csv, pathlib, subprocess, sys
D = pathlib.Path(__file__).resolve().parent.parent/'docs/links'
urls = sorted({c.split('#')[0] for f in D.glob('*.csv') for r in csv.reader(f.open()) for c in r if c.startswith('http') and '...' not in c})
def status(u): return u, subprocess.run(['curl', '-sL', '-m', '60', '-o', '/dev/null', '-w', '%{http_code}', u], capture_output=True, text=True).stdout
with cf.ThreadPoolExecutor(4) as ex: bad = [(u, s) for u, s in ex.map(status, urls) if s != '200']
for u, s in bad: print(s, u)
print(f'{len(urls) - len(bad)} of {len(urls)} addresses answer 200')
sys.exit(bool(bad))
