import sys,time,statistics,requests
port=sys.argv[1] if len(sys.argv)>1 else '8100'; url=f'http://127.0.0.1:{port}/invocations'
payload={'dataframe_records':[{'montant':8500.0,'anciennete':3,'freq_24h':9,'nuit':1}]}
r=requests.post(url,json=payload,timeout=10); print('reponse:',r.status_code,r.json()); times=[]
for _ in range(50):
 t=time.perf_counter(); requests.post(url,json=payload,timeout=10); times.append((time.perf_counter()-t)*1000)
times.sort(); print('mediane',round(statistics.median(times),1),'ms; p95',round(times[int(.95*len(times))],1),'ms')
