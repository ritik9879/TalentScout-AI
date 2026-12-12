import os
from agent import search_jobs
from langchain_groq import ChatGroq
import json
try:
    model=ChatGroq(model=os.getenv('GROQ_MODEL','openai/gpt-oss-20b'),max_retries=0)
    model.invoke('Reply OK')
    print('Groq: SUCCESS')
except Exception as exc: print('Groq:',type(exc).__name__,getattr(exc,'status_code',''))
try:
    r=json.loads(search_jobs.invoke(dict(title='Data Analyst',location='Bangalore',country='in',days=30,page=1)))
    print('Adzuna:',r.get('error') or f"SUCCESS: {len(r['rows'])} postings")
except Exception as exc: print('Adzuna:',type(exc).__name__)
