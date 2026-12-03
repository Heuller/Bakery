"""Summarize Lighthouse JSON without confusing TBT and INP."""
import json, statistics, sys
from pathlib import Path
p=Path(sys.argv[1]); groups={}
for group in ('mobile','desktop'):
    rows=[]
    for f in sorted(p.glob(f'lighthouse-{group}-*.json')):
        d=json.loads(f.read_text());a=d.get('audits',{});c=d.get('categories',{})
        if d.get('runtimeError'): raise SystemExit(f'{f.name}: runtime error')
        r={'file':f.name,'version':d.get('lighthouseVersion'),'lcpMs':a.get('largest-contentful-paint',{}).get('numericValue'),'cls':a.get('cumulative-layout-shift',{}).get('numericValue'),'tbtMs':a.get('total-blocking-time',{}).get('numericValue')}
        for k in ('performance','accessibility','best-practices','seo'): r[k]=c.get(k,{}).get('score')
        rows.append(r)
    if len(rows)<(3 if group=='mobile' else 1): raise SystemExit(f'{group}: missing samples')
    keys=('lcpMs','cls','tbtMs','performance','accessibility','best-practices','seo'); medians={}
    for k in keys:
        v=[r[k] for r in rows];medians[k]=statistics.median(v) if all(isinstance(x,(int,float)) for x in v) else None
    groups[group]={'samples':rows,'median':medians}
result={'measurement':'lab navigation, not field p75 or INP','groups':groups};(p/'summary.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
