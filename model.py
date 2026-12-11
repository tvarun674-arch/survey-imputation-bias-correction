import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer,KNNImputer
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

def run(n=2000,seed=42):
    rng=np.random.default_rng(seed)
    g=rng.binomial(1,.5,n); age=rng.normal(40+8*g,10,n)
    hours=2+.05*age+g+rng.normal(0,.5,n)
    population=pd.DataFrame({'group':g,'age':age,'hours':hours})
    sample=population[rng.random(n)<np.where(g==1,.3,.8)].copy()
    truth=sample.hours.to_numpy().copy()
    mask=rng.random(len(sample))<.25
    sample.loc[mask,'hours']=np.nan
    models={'median':SimpleImputer(strategy='median'),'knn':KNNImputer(n_neighbors=5),'mice':IterativeImputer(random_state=seed),'forest':IterativeImputer(estimator=RandomForestRegressor(n_estimators=30,random_state=seed),max_iter=3,random_state=seed)}
    rows=[]
    for name,model in models.items():
        filled=model.fit_transform(sample)[:,2]
        weights=sample.group.map(population.group.value_counts(normalize=True)/sample.group.value_counts(normalize=True)).to_numpy()
        rows.append({'method':name,'rmse':float(np.sqrt(mean_squared_error(truth[mask],filled[mask]))),'unweighted_mean':filled.mean(),'weighted_mean':np.average(filled,weights=weights),'population_mean':hours.mean()})
    return {'sample_size':len(sample),'population_size':n},pd.DataFrame(rows)
