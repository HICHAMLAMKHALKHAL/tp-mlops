from mlflow import MlflowClient
import mlflow,pandas as pd
mlflow.set_tracking_uri('http://127.0.0.1:5000'); c=MlflowClient(); c.set_registered_model_alias('fraude','staging',2); c.set_registered_model_alias('fraude','production',1)
X=pd.DataFrame([{'montant':8500.0,'anciennete':3,'freq_24h':9,'nuit':1}]); c.set_registered_model_alias('fraude','production',2); print('v2',mlflow.pyfunc.load_model('models:/fraude@production').predict(X)); c.set_registered_model_alias('fraude','production',1); print('rollback v1',mlflow.pyfunc.load_model('models:/fraude@production').predict(X))
