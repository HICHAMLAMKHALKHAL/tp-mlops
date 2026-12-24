import os,requests
from django.shortcuts import render
from .forms import TransactionForm
from .models import Prediction
def index(request):
 form=TransactionForm(request.POST or None); error=None; result=None
 if request.method=='POST' and form.is_valid():
  try:
   response=requests.post(os.getenv('API_URL','http://127.0.0.1:8000/v1/predict'),json={**form.cleaned_data,'nuit':int(form.cleaned_data['nuit'])},headers={'X-API-Key':os.getenv('API_KEY','cle-app-mobile-tp11')},timeout=3)
   response.raise_for_status(); result=response.json(); Prediction.objects.create(**{**form.cleaned_data,**result,'nuit':int(form.cleaned_data['nuit'])})
  except requests.RequestException: error='Service de pr?diction indisponible, r?essayez plus tard.'
 return render(request,'controle/index.html',{'form':form,'error':error,'result':result,'history':Prediction.objects.order_by('-cree_le')[:10]})
