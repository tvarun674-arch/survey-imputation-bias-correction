import numpy as np
import pandas as pd
from model import run
from streamlit.testing.v1 import AppTest

def test_imputation():
    metrics,table=run(n=500)
    assert 0<metrics["sample_size"]<500
    assert set(table.method)=={"median","knn","mice","forest"}
    assert np.isfinite(table.select_dtypes("number")).all().all()
    assert (table.rmse>=0).all()
    assert (table.weighted_mean-table.population_mean).abs().mean() < (table.unweighted_mean-table.population_mean).abs().mean()

def test_reproducibility():
    a,x=run(n=500)
    b,y=run(n=500)
    assert a==b
    pd.testing.assert_frame_equal(x,y)

def test_dashboard():
    app=AppTest.from_file("app.py",default_timeout=60).run()
    assert not app.exception
    app.slider[0].set_value(500)
    app.button[0].click().run()
    assert not app.exception
    assert len(app.metric)==3
    assert len(app.dataframe)==1
