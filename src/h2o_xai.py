import h2o, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from h2o.automl import H2OAutoML
from sklearn.model_selection import train_test_split
import shap

h2o.init(url='http://127.0.0.1:54321', nthreads=-1, max_mem_size='4G')
df=pd.read_csv('data/transactions.csv'); tr,te=train_test_split(df,test_size=.25,random_state=42)
htr,hte=h2o.H2OFrame(tr),h2o.H2OFrame(te)
for f in (htr,hte): f['fraude']=f['fraude'].asfactor()
aml=H2OAutoML(max_models=10,seed=42,exclude_algos=['DeepLearning'],sort_metric='AUC'); aml.train(y='fraude',training_frame=htr)
model=aml.get_best_model(algorithm='xgboost')
if model is None:
    print('XGBoost absent dans cette installation Windows; recours au meilleur GBM compatible SHAP.')
    model=aml.get_best_model(algorithm='gbm')
if model is None: raise RuntimeError('AutoML ne fournit ni XGBoost ni GBM')
casdf=pd.DataFrame([{'montant':1800.,'anciennete':30,'freq_24h':4,'nuit':1}]); cas=h2o.H2OFrame(casdf)
contrib=model.predict_contributions(cas).as_data_frame().iloc[0].to_dict(); p=float(model.predict(cas).as_data_frame()['p1'][0])
print('modele:',model.model_id,'contributions log-cotes:',contrib,'P(fraude):',p)
contrib_all=model.predict_contributions(hte.drop('fraude')).as_data_frame(); X=te.drop(columns='fraude')
exp=shap.Explanation(values=contrib_all[X.columns].values,base_values=contrib_all['BiasTerm'].values,data=X.values,feature_names=list(X.columns))
shap.plots.beeswarm(exp,show=False); plt.tight_layout(); plt.savefig('reports/h2o_shap.png',dpi=110,bbox_inches='tight')
open('reports/h2o_xai.txt','w').write(f'model={model.model_id}\nP={p}\ncontributions_log_odds={contrib}\n')
h2o.shutdown(prompt=False)
