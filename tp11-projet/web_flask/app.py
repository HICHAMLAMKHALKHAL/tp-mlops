from flask import Flask, render_template, request
import joblib,pandas as pd
app=Flask(__name__); model=joblib.load('../api/models/model.pkl')
FIELDS=['montant','anciennete','freq_24h','nuit']
@app.route('/',methods=['GET','POST'])
def index():
 result=None; error=None; values={'montant':'1800','anciennete':'30','freq_24h':'4','nuit':'1'}
 if request.method=='POST':
  values={k:request.form.get(k,'') for k in FIELDS}
  try:
   row={'montant':float(values['montant']),'anciennete':int(values['anciennete']),'freq_24h':int(values['freq_24h']),'nuit':int(values['nuit'])}
   if not (0<row['montant']<=1_000_000 and 0<=row['anciennete']<=600 and 0<=row['freq_24h']<=500 and row['nuit'] in (0,1)): raise ValueError()
   prob=float(model.predict_proba(pd.DataFrame([row]))[0,1]); result={'fraude':prob>.5,'probabilite':round(prob,4)}
  except (ValueError,TypeError): error='Donn?es saisies invalides.'
 return render_template('index.html',values=values,result=result,error=error)
