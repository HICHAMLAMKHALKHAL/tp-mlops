import concurrent.futures as cf,statistics,sys,time,requests
url=sys.argv[1]; n=int(sys.argv[2]); workers=int(sys.argv[3]); key=sys.argv[4] if len(sys.argv)>4 else ''
def call(_):
 t=time.perf_counter(); r=requests.post(url,json={'montant':1800,'anciennete':30,'freq_24h':4,'nuit':1},headers={'X-API-Key':key},timeout=30);r.raise_for_status();return (time.perf_counter()-t)*1000
start=time.perf_counter()
with cf.ThreadPoolExecutor(workers) as pool: lat=sorted(pool.map(call,range(n)))
print(f'{n} requ?tes, {workers} clients: {n/(time.perf_counter()-start):.1f} req/s, m?diane {statistics.median(lat):.1f} ms, p95 {lat[int(.95*n)-1]:.1f} ms')
