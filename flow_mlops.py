import json,subprocess,yaml,pathlib
from prefect import flow,task,get_run_logger
@task(retries=2,retry_delay_seconds=10)
def rejouer_pipeline():
 dvc=pathlib.Path('.venv/Scripts/dvc.exe')
 cmd=[str(dvc.resolve()),'repro'] if dvc.exists() else ['dvc','repro']
 r=subprocess.run(cmd,capture_output=True,text=True); get_run_logger().info(r.stdout[-800:])
 if r.returncode: raise RuntimeError(r.stderr[-500:])
@task
def lire_metriques(): return json.load(open('reports/metrics.json'))
@task
def valider(m):
 seuil=yaml.safe_load(open('params.yaml'))['validation']['seuil_f1']
 if m['f1']<seuil: raise ValueError(f"F1 {m['f1']} < {seuil}")
 get_run_logger().info(f"F1 {m['f1']} >= {seuil} : accepte")
@task
def notifier(m): get_run_logger().info(f"NOTIFICATION equipe : F1={m['f1']}")
@flow(name='reentrainement-fraude',log_prints=True)
def reentrainement():
 rejouer_pipeline(); m=lire_metriques(); valider(m); notifier(m)
if __name__=='__main__': reentrainement()


