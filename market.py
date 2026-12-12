import statistics as s
import math
from collections import Counter
from datetime import datetime, timezone

def dedupe(rows):
    seen=set(); out=[]
    for r in rows:
        key=('id',str(r.get('id',''))) if r.get('id') else tuple(str(r.get(k,'')).lower().strip() for k in ('title','company','location'))
        if key not in seen: seen.add(key); out.append(r)
    return out

def metrics(rows, extracted):
    skills=Counter(); employers=Counter(); salaries=[]; recent=0
    aliases={'postgres':'postgresql','js':'javascript','py':'python','amazon web services':'aws'}
    for r in rows:
        employers[r.get('company') or 'Unknown']+=1
        skills.update({aliases.get(x.lower().strip(),x.lower().strip()) for x in extracted.get(str(r.get('id','')),[]) if x.strip()})
        lo,hi=r.get('salary_min'),r.get('salary_max')
        factor={'annual':1,'yearly':1,'hourly':2080,'monthly':12,'weekly':52}.get(str(r.get('salary_period','annual')).lower())
        if factor and not r.get('salary_is_predicted') and isinstance(lo,(int,float)) and isinstance(hi,(int,float)) and math.isfinite(lo) and math.isfinite(hi) and 0<lo<=hi:
            salaries.append((lo+hi)/2*factor)
        try:
            age=(datetime.now(timezone.utc)-datetime.fromisoformat(r['created'].replace('Z','+00:00'))).days
            recent+=0<=age<=30
        except (ValueError,KeyError,TypeError): pass
    q=s.quantiles(salaries,n=4,method='inclusive') if len(salaries)>1 else salaries*3
    return dict(count=len(rows),recent_30_days=recent,employers=employers.most_common(10),skills=skills.most_common(15),salary_count=len(salaries),salary_share=len(salaries)/len(rows) if rows else 0,median=s.median(salaries) if salaries else None,middle_50=[q[0],q[2]] if q else None)

def confidence(n): return 'High' if n>=50 else 'Medium' if n>=15 else 'Low'
