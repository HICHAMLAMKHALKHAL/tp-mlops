import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score
df=pd.read_csv('data/transactions.csv'); X,y=df.drop(columns='fraude'),df.fraude; a,b,c,d=train_test_split(X,y,test_size=.25,random_state=42)
m=LogisticRegression(max_iter=1000).fit(a,c); print('reference F1 =',round(f1_score(d,m.predict(b)),4))
