import sys, joblib, pandas as pd
from prefect import flow, task, get_run_logger
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

ALLOWED={'montant','anciennete','freq_24h','nuit'}
@task
def explain(model_path,data_path):
 m=joblib.load(model_path); df=pd.read_csv(data_path); X,y=df.drop(columns='fraude'),df.fraude
 _,xt,_,yt=train_test_split(X,y,test_size=.25,random_state=42)
 r=permutation_importance(m,xt,yt,scoring='f1',n_repeats=5,random_state=0)
 return pd.Series(r.importances_mean,index=X.columns).sort_values(ascending=False).to_dict()
@task
def guard(importance):
 log=get_run_logger(); log.info('importances=%s',importance)
 forbidden=set(importance)-ALLOWED
 if forbidden: raise ValueError(f'variables non autorisees: {sorted(forbidden)}')
 vals=[max(0,float(v)) for v in importance.values()]; share=max(vals)/sum(vals) if sum(vals)>0 else 0
 if share>.60: raise ValueError(f'{max(importance,key=importance.get)} concentre {share:.1%} de importance')
 log.info('explication plausible, part max %.1f%%',share*100)
@flow(name='controle-explicabilite')
def control(model='models/model.pkl',data='data/transactions.csv'):
 guard(explain(model,data))
if __name__=='__main__': control(*(sys.argv[1:]))
