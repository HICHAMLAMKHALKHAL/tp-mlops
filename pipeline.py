import subprocess,json,yaml,joblib,mlflow,mlflow.sklearn
P=yaml.safe_load(open('params.yaml',encoding='utf-8-sig')); mlflow.set_tracking_uri('http://127.0.0.1:5000'); mlflow.set_experiment('tp2-pipeline')
with mlflow.start_run(run_name='pipeline'):
 for step in ['preparer','entrainer','evaluer']:
  with mlflow.start_run(run_name=step,nested=True): subprocess.run(['python',f'src/{step}.py'],check=True)
 mets=json.load(open('reports/metrics.json')); mlflow.log_params({**P['preparation'],**P['entrainement']}); mlflow.log_metrics(mets); mlflow.log_artifact('reports/confusion.png')
 threshold=P['validation']['seuil_f1']
 if mets['f1']>=threshold:
  mlflow.sklearn.log_model(joblib.load('models/model.pkl'),name='model',registered_model_name='fraude-tp2',skops_trusted_types=['sklearn.tree._tree.Tree']); print('modele accepte')
 else: mlflow.set_tag('statut','refuse'); raise SystemExit(f"modele refuse : {mets['f1']} < {threshold}")
