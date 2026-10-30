import joblib,numpy as np,pandas as pd,json
from sklearn.metrics import confusion_matrix
te=pd.read_csv('data/prepare/test.csv'); m=joblib.load('models/model.pkl'); proba=m.predict_proba(te.drop(columns='fraude'))[:,1]; y=te.fraude.to_numpy()
rows=[]
for threshold in np.arange(.05,.951,.01):
 tn,fp,fn,tp=confusion_matrix(y,(proba>=threshold).astype(int)).ravel(); cost=1000*fn+50*fp; rows.append((int(cost),round(float(threshold),2),int(fn),int(fp)))
best=min(rows); at05=next(x for x in rows if x[1]==.5); print('seuil 0.50:',at05); print('meilleur seuil/cout/fraudes manquees/fausses alertes:',best); print('economie MAD:',at05[0]-best[0]); json.dump({'baseline':at05,'best':best,'economie_mad':at05[0]-best[0]},open('reports/cout_seuil.json','w'),indent=2)

