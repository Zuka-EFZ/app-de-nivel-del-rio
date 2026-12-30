"""Calcula los pesos W0 y W de index.html (San Fernando -> arroyo Carapachay).

Requiere numpy. Uso: python3 calibrar.py CARPETA
CARPETA debe tener los CSV del INA con nombre y52_*.csv (San Fernando) e
y3279_*.csv (Carapachay), bajados por tramos de unos 4 meses desde:
https://alerta.ina.gob.ar/a5/getObservaciones?tipo=puntual&series_id=52&timestart=2026-01-01&timeend=2026-05-01&format=csvless&no_id=true

La linea "W" de la salida es [W0, peso hora 0, extra hora 0, peso hora 1, ...].
"""
import numpy as np,glob,datetime as D,sys
def load(s):
  a={}
  for f in glob.glob(f'{sys.argv[1]}/y{s}_*.csv'):
    for l in open(f):
      p=l.strip().split(',')
      try:a[D.datetime.fromisoformat(p[0].replace('Z','+00:00')).timestamp()]=float(p[-1])
      except Exception:pass
  t=np.array(sorted(a));return t,np.array([a[x] for x in t])
G=np.arange(D.datetime(2026,1,1,tzinfo=D.timezone.utc).timestamp(),D.datetime(2026,12,30,1,tzinfo=D.timezone.utc).timestamp(),900)
def grid(t,v):
  g=np.interp(G,t,v);i=np.clip(np.searchsorted(t,G),1,len(t)-1)
  g[(t[i]-t[i-1]>5400)|(G<t[0])|(G>t[-1])]=np.nan;return g
H=G[::4];S=grid(*load(52))[::4];Y=grid(*load(3279))[::4]-(1.459-.53)
def feats(S,K,kn):
  c=[np.ones(len(S))]
  for k in K:
    x=np.roll(S,k);x[:k]=np.nan;c.append(x)
    for q in kn:c.append(np.where(np.isnan(x),np.nan,np.maximum(x-q,0)))
  return np.array(c).T
fold=((H-H[0])//(10*86400)).astype(int)%5
def fit(X,Y,m,l):
  A=X[m];R=np.eye(A.shape[1])*l;R[0,0]=0;return np.linalg.solve(A.T@A+R,A.T@Y[m])
def ev(name,K,kn,l=3):
  X=feats(S,K,kn);m=np.isfinite(X).all(1)&np.isfinite(Y);P=np.full(len(Y),np.nan)
  for f in range(5):P[m&(fold==f)]=X[m&(fold==f)]@fit(X,Y,m&(fold!=f),l)
  e=(Y-P)[m];out=[]
  for i in range(8,len(H)-14):
    w=S[i-8:i+9]
    if np.isfinite(w).all() and S[i]==w.max() and S[i]>=2.3 and (not out or i-out[-1][0]>8):
      a,b=Y[i:i+13],P[i:i+13]
      if np.isfinite(a).all() and np.isfinite(b).all():out.append((i,S[i],a.max(),b.max(),a.argmax(),b.argmax()))
  o=np.array(out);d=o[:,3]-o[:,2];t=o[:,5]-o[:,4]
  print(f'{name} n={m.sum()} rmse={e.std():.3f} p5/95 {np.percentile(e,[5,95]).round(2)} | big n={len(o)} hbias={d.mean():.2f} hrmse={np.sqrt((d**2).mean()):.2f} tbias={t.mean():.1f}h tmae={abs(t).mean():.1f}h');return X,m,o
ev('shift2h',[2],[]);ev('lags',range(0,9),[]);r=ev('nonlin',range(0,9),[1.8]);ev('nonlin2',range(0,9),[1.4,2.2]);ev('nl-even',range(0,11,2),[1.8])
X,m,o=r;w=fit(X,Y,m,3);print('W',w.round(4).tolist())
for q in o[o[:,1].argsort()[::-1]][:9]:print(D.datetime.fromtimestamp(H[int(q[0])]-10800,D.timezone.utc).strftime('%m-%d %H'),q[1:].round(2).tolist())
print('Y max/pct99',np.nanmax(Y).round(2),np.nanpercentile(Y,99).round(2))
