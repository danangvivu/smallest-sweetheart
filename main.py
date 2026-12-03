import json,re,os
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'together','bored':'game'}
i=os.listdir('/input')[0]
d=json.load(open('/input/'+i))
m={w.lower()for w in W(d['message'])if len(w)>2}
n=[]
for h in d['history']:
 if h[:6]=='user: ':
  t=h[6:]
  if m&{w.lower()for w in W(t)}:
   for w in N(t):
    if w not in n:n.append(w)
r=f"Oh {d['name']}, {M[d['mood']]}!"+(' '+', '.join(n)if n else'')+' again'
os.makedirs('/output',exist_ok=True)
open('/output/'+i[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':N(d['message'])})+'\n')
