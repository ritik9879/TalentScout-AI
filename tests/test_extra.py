from market import metrics,dedupe

def test_hourly_monthly():
    rows=[dict(id='1',salary_min=20,salary_max=20,salary_period='hourly'),dict(id='2',salary_min=4000,salary_max=4000,salary_period='monthly')]
    assert metrics(rows,{})['median']==44800

def test_invalid_period():
    assert metrics([dict(salary_min=1,salary_max=2,salary_period='unknown')],{})['salary_count']==0

def test_distinct_ids():
    assert len(dedupe([dict(id='1',title='A'),dict(id='2',title='A'),dict(id='1',title='A')]))==2

def test_large_batch_metrics():
    rows=[dict(id=str(i)) for i in range(251)]
    assert metrics(rows,{str(i):['SQL','sql'] for i in range(251)})['skills']==[('sql',251)]
