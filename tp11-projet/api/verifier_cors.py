import os
from fastapi.testclient import TestClient
from api.main import app
c=TestClient(app); origin=os.getenv('ORIGINE_TEST','http://localhost:8081')
r=c.options('/v1/predict',headers={'Origin':origin,'Access-Control-Request-Method':'POST','Access-Control-Request-Headers':'content-type,x-api-key'})
print('origin=',origin,'status=',r.status_code,'allow-origin=',r.headers.get('access-control-allow-origin'))
