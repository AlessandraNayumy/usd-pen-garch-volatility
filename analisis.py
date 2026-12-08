from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import minimize
import matplotlib.pyplot as plt
p=Path(__file__).parent
x=pd.read_csv(p/'datos_bcrp.csv',parse_dates=['fecha']).sort_values('fecha')
r=100*np.diff(np.log(x.pen_usd.to_numpy())); dates=x.fecha.iloc[1:].to_numpy(); n=int(.8*len(r)); mu=r[:n].mean(); e=r-mu; base=np.mean(e[:n]**2)
def variances(par,errors):
    o,a,b=par; h=np.empty(len(errors)); h[0]=base
    for t in range(1,len(h)): h[t]=o+a*errors[t-1]**2+b*h[t-1]
    return h
def loss(par):
    h=variances(par,e[:n]); return .5*np.sum(np.log(h)+e[:n]**2/h)
fit=minimize(loss,[base*.05,.1,.85],bounds=[(1e-8,None),(0,.999),(0,.999)],constraints=[{'type':'ineq','fun':lambda q:.999-q[1]-q[2]}],method='SLSQP')
if not fit.success: raise RuntimeError(fit.message)
h=variances(fit.x,e); qlike=lambda v:float(np.mean(np.log(v)+e[n:]**2/v))
o,a,b=fit.x; pred=o+a*e[-1]**2+b*h[-1]
pd.DataFrame({'fecha':dates,'retorno_pct':r,'volatilidad_pct':np.sqrt(h),'muestra':['train']*n+['test']*(len(r)-n)}).to_csv(p/'resultados.csv',index=False)
report=f'Observaciones de nivel: {len(x)}; retornos: {len(r)}; test: {len(r)-n}\nOmega: {o:.6f}; alpha: {a:.5f}; beta: {b:.5f}; persistencia: {a+b:.5f}\nQLIKE GARCH: {qlike(h[n:]):.4f}; constante: {qlike(np.full(len(r)-n,base)):.4f} (menor es mejor)\nVolatilidad pronosticada siguiente observación: {np.sqrt(pred):.4f}%\n'
(p/'metricas.txt').write_text(report); print(report)
plt.figure(figsize=(10,4));plt.plot(dates,r,label='Retorno',alpha=.65);plt.plot(dates,np.sqrt(h),label='Volatilidad condicional');plt.axvline(dates[n],ls='--',color='gray',label='Inicio de prueba');plt.ylabel('% diario');plt.legend();plt.tight_layout();plt.savefig(p/'volatilidad.png',dpi=150)
