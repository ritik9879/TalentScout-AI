from market import dedupe,metrics,confidence

def test_empty(): assert metrics([], {})['median'] is None

def test_duplicates(): assert len(dedupe([{'title':'A'},{'title':'a'}]))==1

def test_skills_salary():
    rows=[{'id':'1','salary_min':10,'salary_max':20},{'id':'2','salary_min':20,'salary_max':30}]
    m=metrics(rows,{'1':['Postgres','PostgreSQL'],'2':['Postgres']});assert m['skills']==[('postgresql',2)];assert m['median']==20

def test_predicted(): assert metrics([{'id':'1','salary_min':10,'salary_max':20,'salary_is_predicted':True}],{})['salary_count']==0

def test_confidence(): assert [confidence(n) for n in [0,15,50]]==['Low','Medium','High']
