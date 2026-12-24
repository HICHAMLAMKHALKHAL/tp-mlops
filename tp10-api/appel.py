import sys,requests
method,url,*args=sys.argv[1:]; headers={}; body={'montant':1800,'anciennete':30,'freq_24h':4,'nuit':1}
if '--cle' in args:
 i=args.index('--cle'); headers['X-API-Key']=args[i+1]; args=args[:i]+args[i+2:]
for a in args:
 k,v=a.split('=',1)
 try: v=int(v)
 except ValueError:
  try:v=float(v)
  except ValueError:pass
 body[k]=v
r=requests.request(method,url,json=body if method.upper()=='POST' else None,headers=headers,verify='certs/client.pem' if url.startswith('https') else True,timeout=10)
print(r.status_code,r.reason);print(r.text[:500])
