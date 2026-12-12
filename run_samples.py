"""Generate genuine sample runs locally. Never substitutes fabricated data."""
import json
from pathlib import Path
from uuid import uuid4
from agent import build, markdown, Command

def main():
    graph=build()
    for name,request in [('clear','Data Analyst, Bangalore, India'),('ambiguous','Engineer, Texas')]:
        config={'configurable':{'thread_id':str(uuid4())},'recursion_limit':80}
        result=graph.invoke({'request':request,'approve':False,'retries':0},config)
        while result.get('__interrupt__'):
            v=result['__interrupt__'][0].value
            print(v)
            result=graph.invoke(Command(resume=input('Your answers: ')),config)
        brief=result['brief']; path=Path('samples')/name;path.mkdir(parents=True,exist_ok=True)
        (path/'brief.json').write_text(json.dumps(brief,indent=2));(path/'brief.md').write_text(markdown(brief));print(name,brief['run_notes'])
if __name__=='__main__':main()
