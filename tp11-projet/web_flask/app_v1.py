# Version de d?monstration : aucune validation m?tier avant le mod?le.
from flask import Flask,render_template,request
import joblib,pandas as pd
app=Flask(__name__); model=joblib.load('../api/models/model.pkl')
@app.route('/',methods=['GET','POST'])
def index():
 result=None; values={'montant':'1800','anciennete':'30','freq_24h':'4','nuit':'1'}
 if request.method=='POST':
  values={k:request.form.get(k,'') for k in ['montant','anciennete','freq_24h','nuit']}
  try:
   row={k:float(v) for k,v in values.items()}; prob=float(model.predict_proba(pd.DataFrame([row]))[0,1]);result={'fraude':prob>.5,'probabilite':round(prob,4)}
  except Exception: result={'fraude':False,'probabilite':'erreur technique'}
 return render_template('index.html',values=values,result=result,error=None)
