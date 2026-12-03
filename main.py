import json,re,os
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()]
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'together','bored':'game'}
A=os.getenv('MAKEFUN_INPUT_DIR','/input')
B=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for i in os.listdir(A):
 if i[-3:]=='.in':
  d=json.load(open(A+'/'+i))
  m={w.lower()for w in W(d['message'])if len(w)>2}
  n=[]
  for h in d['history']:
   if h[:6]=='user: ':
    t=h[6:]
    if m&{w.lower()for w in W(t)}:
     for w in N(t):
      if w not in n:n.append(w)
  r=' '.join(['Oh '+d['name']+',',M[d['mood']]+'!']+n+['again'])
  open(B+'/'+i[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':N(d['message'])})+'\n')
