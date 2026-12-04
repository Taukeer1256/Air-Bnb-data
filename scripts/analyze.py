import os
for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
 os.environ.setdefault(variable,'1')
from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import mean_absolute_error
P=Path(__file__).resolve().parents[1]; L=pd.read_csv(P/'data/processed/Listings.csv'); O=P/'outputs'; O.mkdir(exist_ok=True)
L.groupby(['city','currency']).agg(listings=('listing_key','size'),median_price=('price','median'),mean_rating=('rating','mean')).to_csv(O/'city_summary.csv')
results=[]
for city,g in L.dropna(subset=['price']).groupby('city'):
 if g.host_key.nunique()<5: continue
 cols=['room_type','property_type','neighborhood','accommodates']; X=g[cols]; y=g.price
 tr,te=next(GroupShuffleSplit(n_splits=1,test_size=.25,random_state=42).split(X,y,g.host_key))
 pre=ColumnTransformer([('cat',make_pipeline(SimpleImputer(strategy='most_frequent'),OneHotEncoder(handle_unknown='ignore')),cols[:3]),('num',SimpleImputer(strategy='median'),cols[3:])]); model=make_pipeline(pre,RandomForestRegressor(n_estimators=100,random_state=42)); model.fit(X.iloc[tr],y.iloc[tr]); pred=model.predict(X.iloc[te]); results.append({'city':city,'currency':g.currency.iloc[0],'source':g.source_type.iloc[0],'mae':mean_absolute_error(y.iloc[te],pred),'baseline_mae':mean_absolute_error(y.iloc[te],[y.iloc[tr].median()]*len(te))})
pd.DataFrame(results).to_csv(O/'model_metrics.csv',index=False)
print(pd.DataFrame(results))
