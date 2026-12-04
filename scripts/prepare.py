import argparse
from pathlib import Path
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data'/'processed'
OUT.mkdir(parents=True,exist_ok=True)
def read(path): return pd.read_csv(ROOT/path,low_memory=False)
def money(s): return pd.to_numeric(s.astype(str).str.replace(r'[^0-9.]','',regex=True),errors='coerce')
def num(s): return pd.to_numeric(s,errors='coerce')

CITY_CURRENCIES={
 'Bangkok':'THB',
 'Cape Town':'ZAR',
 'Hong Kong':'HKD',
 'Istanbul':'TRY',
 'Mexico City':'MXN',
 'New York':'USD',
 'Paris':'EUR',
 'Rio de Janeiro':'BRL',
 'Rome':'EUR',
 'Sydney':'AUD',
}

def prepare_sources(demo):
 ls=[]; cs=[]; rs=[]; hosts=[]
 for row in read('data/sources.csv').itertuples():
  paths=[row.listings,row.calendar,row.reviews]
  if demo: paths=[x.replace('data/raw/','data/demo/') for x in paths]
  l,c,r=map(read,paths)
  l=l.drop_duplicates('id').copy(); l['listing_key']=row.city+':'+l.id.astype(str); l['host_key']=row.city+':'+l.host_id.astype(str)
  l['city']=row.city; l['currency']=row.currency; l['source_type']='Synthetic demo' if demo else 'Inside Airbnb snapshot'
  l['price']=money(l.price).where(lambda x:x>0); l['rating']=num(l.review_scores_rating); l['accommodates']=num(l.accommodates); l['availability_365']=num(l.availability_365).where(lambda x:x.between(0,365)); l['number_of_reviews']=num(l.number_of_reviews)
  l['superhost']=l.host_is_superhost.map({'t':1,'f':0}); l['neighborhood']=l.neighbourhood_cleansed.fillna('Unknown'); l['location_key']=row.city+':'+l.neighborhood
  hosts.append(l[['host_key','city','superhost']].drop_duplicates('host_key'))
  ls.append(l[['listing_key','host_key','location_key','city','currency','source_type','neighborhood','room_type','property_type','latitude','longitude','price','rating','accommodates','availability_365','number_of_reviews']])
  c['listing_key']=row.city+':'+c.listing_id.astype(str); c['date']=pd.to_datetime(c.date,errors='coerce'); c['available_flag']=c.available.map({'t':1,'f':0}); c['calendar_price']=money(c.price).where(lambda x:x>0)
  cs.append(c[c.listing_key.isin(l.listing_key)].dropna(subset=['date']).drop_duplicates(['listing_key','date'])[['listing_key','date','available_flag','calendar_price']])
  r['listing_key']=row.city+':'+r.listing_id.astype(str); r['date']=pd.to_datetime(r.date,errors='coerce'); r['review_key']=row.city+':'+r.id.astype(str)
  rs.append(r[r.listing_key.isin(l.listing_key)].dropna(subset=['date']).drop_duplicates('review_key')[['review_key','listing_key','date']])
 L=pd.concat(ls,ignore_index=True); C=pd.concat(cs,ignore_index=True); R=pd.concat(rs,ignore_index=True); H=pd.concat(hosts,ignore_index=True)
 D=pd.DataFrame({'date':pd.date_range(min(C.date.min(),R.date.min()),max(C.date.max(),R.date.max()))}); D['year']=D.date.dt.year; D['month']=D.date.dt.month; D['year_month']=D.date.dt.strftime('%Y-%m'); D['weekday']=D.date.dt.day_name(); D['weekend']=D.date.dt.day_of_week>=5
 tables={'Listings':L,'Calendar':C,'Reviews':R,'Hosts':H,'Dates':D,'Locations':L[['location_key','city','neighborhood']].drop_duplicates()}
 for name,t in tables.items(): t.to_csv(OUT/(name+'.csv'),index=False)
 assert L.listing_key.is_unique and H.host_key.is_unique and not C.duplicated(['listing_key','date']).any() and R.review_key.is_unique
 print({k:len(v) for k,v in tables.items()})

def prepare_uploaded():
 data=ROOT/'Airbnb+Data'
 listings_path=data/'Listings.csv'
 reviews_path=data/'Reviews.csv'
 listing_columns=[
  'listing_id','host_id','city','host_is_superhost','neighbourhood',
  'latitude','longitude','property_type','room_type','accommodates','price',
  'review_scores_rating',
 ]
 raw=pd.read_csv(
  listings_path,usecols=listing_columns,dtype={'listing_id':'string','host_id':'string'},
  encoding='cp1252',encoding_errors='replace',low_memory=False,
 )
 raw['city']=raw['city'].astype('string').str.strip()
 if raw['city'].isna().any() or raw['listing_id'].isna().any():
  raise ValueError('Listings.csv contains rows missing city or listing_id.')
 cities=set(raw['city'].dropna().unique())
 unknown=cities-set(CITY_CURRENCIES)
 if unknown:
  raise ValueError(f'No currency mapping configured for city/cities: {sorted(unknown)}')
 raw=raw.drop_duplicates(['city','listing_id']).copy()
 if raw['listing_id'].duplicated().any():
  raise ValueError('Listing IDs are not unique across cities; reviews cannot be assigned safely.')

 raw['listing_key']=raw['city']+':'+raw['listing_id']
 raw['host_key']=raw['city']+':'+raw['host_id']
 raw.loc[raw['host_id'].isna(),'host_key']=pd.NA
 raw['currency']=raw['city'].map(CITY_CURRENCIES)
 raw['source_type']='Uploaded Airbnb data'
 raw['price']=money(raw['price']).where(lambda x:x>0)
 raw['rating']=num(raw['review_scores_rating'])
 raw['accommodates']=num(raw['accommodates'])
 raw['availability_365']=np.nan
 raw['number_of_reviews']=0
 raw['superhost']=raw['host_is_superhost'].astype('string').str.lower().map({'t':1,'f':0})
 raw['neighborhood']=raw['neighbourhood'].fillna('Unknown').astype('string').str.strip().replace('', 'Unknown')
 raw['location_key']=raw['city']+':'+raw['neighborhood']

 listing_city=raw.set_index('listing_id')['city']
 review_counts={}
 review_path=OUT/'Reviews.csv'
 review_columns=['review_key','listing_key','date']
 first_chunk=True
 review_min=None
 review_max=None
 for chunk in pd.read_csv(
  reviews_path,usecols=['listing_id','review_id','date'],
  dtype={'listing_id':'string','review_id':'string'},encoding='cp1252',
  encoding_errors='replace',chunksize=250_000,low_memory=False,
 ):
  chunk=chunk.dropna(subset=['listing_id','review_id']).drop_duplicates(['listing_id','review_id'])
  chunk['city']=chunk['listing_id'].map(listing_city)
  chunk=chunk.dropna(subset=['city'])
  for listing_id,count in chunk.groupby('listing_id',sort=False).size().items():
   review_counts[listing_id]=review_counts.get(listing_id,0)+int(count)
  chunk['date']=pd.to_datetime(chunk['date'],errors='coerce')
  chunk=chunk.dropna(subset=['date'])
  if not chunk.empty:
   chunk['listing_key']=chunk['city']+':'+chunk['listing_id']
   chunk['review_key']=chunk['city']+':'+chunk['review_id']
   review_min=chunk['date'].min() if review_min is None else min(review_min,chunk['date'].min())
   review_max=chunk['date'].max() if review_max is None else max(review_max,chunk['date'].max())
   chunk[review_columns].to_csv(review_path,index=False,mode='w' if first_chunk else 'a',header=first_chunk)
   first_chunk=False
 if first_chunk:
  pd.DataFrame(columns=review_columns).to_csv(review_path,index=False)

 raw['number_of_reviews']=raw['listing_id'].map(review_counts).fillna(0).astype('int64')
 listings=raw[[
  'listing_key','host_key','location_key','city','currency','source_type',
  'neighborhood','room_type','property_type','latitude','longitude','price',
  'rating','accommodates','availability_365','number_of_reviews',
 ]].copy()
 hosts=raw.dropna(subset=['host_key'])[['host_key','city','superhost']].drop_duplicates('host_key')
 calendar=pd.DataFrame(columns=['listing_key','date','available_flag','calendar_price'])
 if review_min is None:
  dates=pd.DataFrame(columns=['date','year','month','year_month','weekday','weekend'])
 else:
  dates=pd.DataFrame({'date':pd.date_range(review_min,review_max)})
  dates['year']=dates.date.dt.year
  dates['month']=dates.date.dt.month
  dates['year_month']=dates.date.dt.strftime('%Y-%m')
  dates['weekday']=dates.date.dt.day_name()
  dates['weekend']=dates.date.dt.day_of_week>=5
 locations=listings[['location_key','city','neighborhood']].drop_duplicates()
 tables={
  'Listings':listings,'Calendar':calendar,'Reviews':None,'Hosts':hosts,
  'Dates':dates,'Locations':locations,
 }
 for name,table in tables.items():
  if table is not None:
   table.to_csv(OUT/(name+'.csv'),index=False)
 assert listings.listing_key.is_unique and hosts.host_key.is_unique
 print({
  'Listings':len(listings),'Calendar':0,'Reviews':sum(review_counts.values()),
  'Hosts':len(hosts),'Dates':len(dates),'Locations':len(locations),
 })

def main():
 a=argparse.ArgumentParser()
 a.add_argument('--demo',action='store_true')
 a.add_argument('--uploaded',action='store_true',help='Use the combined files in Airbnb+Data')
 args=a.parse_args()
 if args.demo and args.uploaded:
  a.error('--demo and --uploaded cannot be used together')
 if args.uploaded:
  prepare_uploaded()
 else:
  prepare_sources(args.demo)
if __name__=='__main__': main()
