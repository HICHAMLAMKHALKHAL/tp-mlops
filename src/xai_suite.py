import json, warnings
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, joblib
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.inspection import permutation_importance, PartialDependenceDisplay
from sklearn.metrics import f1_score
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from xai_commun import m, df, X, y, Xtr, Xte, ytr, yte, CAS
from pathlib import Path
Path('reports').mkdir(exist_ok=True)
out={}
out['p_benali']=float(m.predict_proba(CAS)[0,1])
r=permutation_importance(m,Xte,yte,scoring='f1',n_repeats=10,random_state=0)
out['permutation']={k:round(float(v),4) for k,v in zip(X.columns,r.importances_mean)}
fig,ax=plt.subplots(1,2,figsize=(11,4)); PartialDependenceDisplay.from_estimator(m,Xte.astype(float),['montant','anciennete'],kind='both',subsample=60,random_state=0,ax=ax); plt.tight_layout(); plt.savefig('reports/pdp_ice.png',dpi=120); plt.close()
import shap
e=shap.TreeExplainer(m)(CAS)[0,:,1]
out['shap_local']={'base':float(e.base_values),'contributions':dict(zip(CAS.columns,map(float,e.values))),'sum':float(e.base_values+e.values.sum())}
shap.plots.waterfall(e,show=False); plt.tight_layout(); plt.savefig('reports/shap_benali.png',dpi=120); plt.close()
Xs=Xte.sample(min(400,len(Xte)),random_state=0); sv=shap.TreeExplainer(m)(Xs)[:,:,1]
out['shap_global']=dict(zip(Xs.columns,map(float,np.abs(sv.values).mean(0))))
shap.plots.beeswarm(sv,show=False); plt.tight_layout(); plt.savefig('reports/shap_global.png',dpi=120); plt.close()
plt.scatter(Xs.montant,sv[:,'montant'].values,c=Xs.nuit,s=12); plt.xscale('log'); plt.tight_layout(); plt.savefig('reports/shap_montant.png',dpi=120); plt.close()
from lime.lime_tabular import LimeTabularExplainer
lime_rows=[]
for n in (500,2000):
 for seed in range(5):
  ex=LimeTabularExplainer(Xtr.values,feature_names=list(X.columns),mode='classification',random_state=seed)
  vals=dict(ex.explain_instance(CAS.values[0],m.predict_proba,num_features=4,num_samples=n).as_list())
  lime_rows.append({'neighbors':n,'seed':seed,'rules':json.dumps(vals)})
pd.DataFrame(lime_rows).to_csv('reports/lime_stabilite.csv',index=False)
cf={}
for name,col,vals in [('jour','nuit',[0]),('montant','montant',range(1800,0,-10)),('anciennete','anciennete',range(30,121))]:
 for val in vals:
  c=CAS.copy(); c[col]=val; p=float(m.predict_proba(c)[0,1])
  if name=='jour' or p<.5: cf[name]={'value':val,'p_fraud':p}; break
out['counterfactuals']=cf
leak=df.copy(); leak['statut_enquete']=np.where(np.random.default_rng(1).random(len(df))<.97,y,1-y)
Xt, Xv, yt, yv=__import__('sklearn.model_selection',fromlist=['train_test_split']).train_test_split(leak.drop(columns='fraude'),y,test_size=.25,random_state=42)
lm=RandomForestClassifier(n_estimators=300,max_depth=12,random_state=42).fit(Xt,yt); out['leak_f1']=float(f1_score(yv,lm.predict(Xv))); joblib.dump(lm,'models/model_fuite.pkl'); leak.to_csv('data/transactions_fuite.csv',index=False)
feat=lambda d: d.assign(log_montant=np.log10(d.montant)).drop(columns='montant')
lr=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000)).fit(feat(Xtr),ytr); out['logistic_log_amount_f1']=float(f1_score(yte,lr.predict(feat(Xte))))
out['trees']={str(d):float(f1_score(yte,DecisionTreeClassifier(max_depth=d,random_state=0).fit(Xtr,ytr).predict(Xte))) for d in (2,3,4,6,None)}
from interpret.glassbox import ExplainableBoostingClassifier
ebm=ExplainableBoostingClassifier(interactions=0,random_state=42).fit(Xtr,ytr); out['ebm_f1']=float(f1_score(yte,ebm.predict(Xte))); out['ebm_benali_p']=float(ebm.predict_proba(CAS)[0,1])
fig,ax=plt.subplots();
for cst,label in [(None,'unconstrained'),([1,-1,1,1],'monotonic')]:
 h=HistGradientBoostingClassifier(random_state=0,monotonic_cst=cst).fit(Xtr,ytr); out['monotonic_'+str(cst)]=float(f1_score(yte,h.predict(Xte))); pdp=__import__('sklearn.inspection',fromlist=['partial_dependence']).partial_dependence(h,Xte.astype(float),['anciennete'],method='brute',response_method='predict_proba'); ax.plot(pdp['grid_values'][0],pdp['average'][0],label=label)
ax.legend(); plt.savefig('reports/monotonie.png',dpi=120); plt.close()
from fairlearn.metrics import MetricFrame,false_positive_rate,selection_rate
from sklearn.metrics import recall_score
g=np.random.default_rng(7).random(len(Xte))<np.where(Xte.anciennete<24,.75,.25); mf=MetricFrame(metrics={'alert_rate':selection_rate,'FPR':false_positive_rate,'recall':recall_score},y_true=yte,y_pred=m.predict(Xte),sensitive_features=np.where(g,'B','A')); out['equity']=mf.by_group.to_dict()
out['substitute']={}
for d in (3,5):
 s=DecisionTreeClassifier(max_depth=d,random_state=0).fit(Xtr,m.predict(Xtr)); pred=s.predict(Xte); out['substitute'][str(d)]={'agreement':float(np.mean(pred==m.predict(Xte))),'fraud_agreement':float(np.mean(pred[m.predict(Xte)==1]==1))}
json.dump(out,open('reports/tp08_metrics.json','w'),indent=2)
print(json.dumps(out,indent=2))
