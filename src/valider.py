import sys,pandas as pd
f=sys.argv[1] if len(sys.argv)>1 else 'data/transactions.csv'; df=pd.read_csv(f); e=[]
cols={'montant','anciennete','freq_24h','nuit','fraude'}
if not cols.issubset(df.columns): e.append('colonnes attendues manquantes')
if df.isna().any().any(): e.append(f"valeurs manquantes : {int(df.isna().sum().sum())}")
if 'montant' in df and (df.montant<=0).any(): e.append(f"montants <= 0 : {int((df.montant<=0).sum())} lignes")
if 'nuit' in df and not df.nuit.isin([0,1]).all(): e.append('nuit doit valoir 0 ou 1')
if 'freq_24h' in df and (df.freq_24h<1).any(): e.append('freq_24h doit etre >= 1')
if 'fraude' in df and not .01<=df.fraude.mean()<=.5: e.append('taux de fraude hors intervalle [1%, 50%]')
if e: print('VALIDATION ECHOUEE'); print(*[' - '+x for x in e],sep='\n'); sys.exit(1)
print(f"validation OK : {len(df)} lignes, taux fraude {df.fraude.mean():.1%}")
