import numpy as np, pandas as pd, sqlite3
rng=np.random.default_rng(2026)
N=2000
regions=['Bavaria','Baden-Wuerttemberg','Saxony','North Rhine-Westphalia','Rhineland-Palatinate','Lower Saxony','Hesse','Hamburg']
occ=rng.choice(['Residential','Commercial','Industrial'],N,p=[.65,.25,.10])
cons=rng.choice(['Masonry','Reinforced concrete','Timber','Steel'],N,p=[.5,.3,.12,.08])
storeys=np.where(occ=='Residential',rng.integers(1,6,N),rng.integers(1,13,N))
basement=rng.choice(['Yes','No'],N,p=[.55,.45])
year=rng.integers(1880,2025,N)
tiv=np.round(np.where(occ=='Residential',rng.lognormal(12.9,.45,N),np.where(occ=='Commercial',rng.lognormal(14.2,.6,N),rng.lognormal(15.2,.7,N))),-3)
loc=pd.DataFrame({'loc_id':[f'L{i:05d}' for i in range(1,N+1)],'region':rng.choice(regions,N,p=[.2,.15,.12,.18,.08,.1,.1,.07]),
 'occupancy':occ,'construction':cons,'storeys':storeys,'basement':basement,'year_built':year,'tiv':tiv})
# data issues
i=rng.choice(N,100,replace=False); loc.loc[i,'construction']=None
i=rng.choice(N,40,replace=False); loc.loc[i,'occupancy']=None
i=rng.choice(N,60,replace=False); loc.loc[i,'year_built']=None
loc.loc[rng.choice(N,4,replace=False),'tiv']=[0,-50000,0,-1000]
loc.loc[rng.choice(N,2,replace=False),'storeys']=[0,150]
loc.loc[rng.choice(N,2,replace=False),'year_built']=[2031,1650]
dups=loc.sample(8,random_state=1)
loc=pd.concat([loc,dups]).reset_index(drop=True)
# events
E=600
peril=rng.choice(['Flood','Windstorm','Hail'],E,p=[.4,.4,.2])
rate=np.round(rng.uniform(0.0005,0.01,E),5)
ev=pd.DataFrame({'event_id':[f'E{i:04d}' for i in range(1,E+1)],'peril':peril,'annual_rate':rate})
base=loc.drop_duplicates('loc_id').copy()
valid=base[(base.tiv>0)]

rows=[]
for _,e in ev.iterrows():
    regs=rng.choice(regions,rng.integers(1,3),replace=False)
    pool=valid[valid.region.isin(regs)]
    frac={'Flood':.08,'Windstorm':.35,'Hail':.15}[e.peril]
    hit=pool.sample(frac=frac*rng.uniform(.3,1.0),random_state=int(rng.integers(1e9)))
    inten=rng.uniform(.2,1.0)
    for _,b in hit.iterrows():
        if e.peril=='Flood':
            dr=0.10*inten*(1.8 if b.basement=='Yes' else 1.0)*(1.4 if b.storeys<=2 else 1.0)
        elif e.peril=='Windstorm':
            dr=0.02*inten*({'Timber':2.0,'Masonry':1.0,'Reinforced concrete':.7,'Steel':.9}.get(b.construction,1.2))*(1.2 if b.storeys>5 else 1.0)
        else:
            dr=0.015*inten*(1.3 if b.occupancy=='Industrial' else 1.0)
        dr=min(dr*rng.lognormal(0,.3),1.0)
        f2=1.0
        if e.peril=='Flood' and b.basement=='Yes': f2=1.25
        if e.peril=='Windstorm' and b.construction=='Timber': f2=1.4
        if e.peril=='Windstorm' and pd.isna(b.construction): f2=0.8
        rows.append((e.event_id,b.loc_id,round(b.tiv*dr,2),round(min(b.tiv*dr*f2,b.tiv),2)))
df=pd.DataFrame(rows,columns=['event_id','loc_id','loss','loss_v2'])
el1=df[['event_id','loc_id','loss']]
el2=df[['event_id','loc_id','loss_v2']].rename(columns={'loss_v2':'loss'})
import os; os.makedirs('out',exist_ok=True)
loc.to_csv('out/locations.csv',index=False); ev.to_csv('out/events.csv',index=False)
el1.to_csv('out/event_losses.csv',index=False); el2.to_csv('out/event_losses_v2.csv',index=False)
con=sqlite3.connect('out/cat_portfolio.db')
loc.to_sql('locations',con,index=False,if_exists='replace'); ev.to_sql('events',con,index=False,if_exists='replace')
el1.to_sql('event_losses',con,index=False,if_exists='replace'); el2.to_sql('event_losses_v2',con,index=False,if_exists='replace')
con.close()
print(len(loc),len(ev),len(el1))
