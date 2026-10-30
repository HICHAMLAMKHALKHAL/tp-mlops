import sys,time,warnings; warnings.filterwarnings("ignore")
import pandas as pd,mlflow
from flaml import AutoML
from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score
budget=int(sys.argv[1]) if len(sys.argv)>1 else 60
df=pd.read_csv('data/transactions.csv'); X,y=df.drop(columns='fraude'),df.fraude; Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42)
t=time.time(); a=AutoML(); a.fit(Xtr,ytr,task='classification',metric='f1',time_budget=budget,estimator_list=['lgbm','rf','extra_tree','lrl1'],verbose=0); dur=round(time.time()-t,1); f=f1_score(yte,a.predict(Xte))
print('budget',budget,'s | modele',a.best_estimator,'| F1',round(f,4),'| secondes',dur)
mlflow.set_tracking_uri('http://127.0.0.1:5000'); mlflow.set_experiment('tp5-automl')
with mlflow.start_run(run_name=f'flaml-{budget}s'):
 mlflow.log_params({'outil':'flaml','budget_s':budget,'modele_retenu':a.best_estimator}); mlflow.log_metrics({'f1':f,'duree_s':dur})

