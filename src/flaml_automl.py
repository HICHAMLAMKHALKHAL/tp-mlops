import warnings; warnings.filterwarnings('ignore')
import pandas as pd,joblib,mlflow,mlflow.sklearn
from flaml import AutoML
from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score
df=pd.read_csv('data/transactions.csv'); X,y=df.drop(columns='fraude'),df.fraude; Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42)
a=AutoML(); a.fit(Xtr,ytr,task='classification',metric='f1',time_budget=-1,max_iter=25,seed=42,estimator_list=['lgbm','rf','extra_tree','lrl1'],verbose=0)
f=f1_score(yte,a.predict(Xte)); print('modele retenu:',a.best_estimator,'F1 test=',round(f,4)); model=a.model.estimator; joblib.dump(model,'models/model_flaml.pkl')
mlflow.set_tracking_uri('http://127.0.0.1:5000'); mlflow.set_experiment('tp6-automl-deploiement')
with mlflow.start_run(run_name='flaml-25-essais'):
 mlflow.log_params({'outil':'flaml','max_iter':25,'modele':a.best_estimator}); mlflow.log_metric('f1',f); mlflow.sklearn.log_model(model,name='model',input_example=Xte[:3],serialization_format='cloudpickle',registered_model_name='fraude-flaml')
