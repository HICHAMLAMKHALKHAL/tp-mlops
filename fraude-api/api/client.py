import collections
import json
import sys
import time
import urllib.request

URL = "http://fraude-api/predict"
PAYLOAD = json.dumps({"montant": 1800, "anciennete": 30, "freq_24h": 4, "nuit": 1}).encode()
duration = int(sys.argv[1]) if len(sys.argv) > 1 else 10
counts = collections.Counter()
errors = 0
start = time.monotonic()
last_report = start

def call():
    request = urllib.request.Request(URL, PAYLOAD, {"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(request, timeout=2) as response:
        return json.load(response)

while time.monotonic() - start < duration:
    try:
        result = call()
        counts[f"v{result['version']}"] += 1
        host = result["hote"]
        globals().setdefault("hosts", collections.Counter())[host] += 1
    except Exception as exc:
        errors += 1
        print(f"erreur: {exc}", flush=True)
    now = time.monotonic()
    if now - last_report >= 2:
        print(f"{time.strftime('%H:%M:%S')} {dict(counts)} pods: {len(globals().get('hosts', {}))} erreurs: {errors}", flush=True)
        last_report = now
    time.sleep(0.05)
print(f"réponses par pod : {dict(globals().get('hosts', {}))} | versions: {dict(counts)} | erreurs: {errors}", flush=True)
