import mlflow
from mlflow import MlflowClient
mlflow.set_tracking_uri('http://127.0.0.1:5000'); c=MlflowClient(); e=c.get_experiment_by_name('tp1-decouverte'); rs=c.search_runs([e.experiment_id],order_by=['metrics.f1_test DESC']); best=rs[0]
print('best F1',best.data.metrics.get('f1_test'),'run',best.info.run_id)
mv=mlflow.register_model(f"runs:/{best.info.run_id}/model",'fraude-tp1'); c.set_registered_model_alias('fraude-tp1','production',mv.version); print('registered',mv.version)
