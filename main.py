import json,os,re
w=lambda s:re.findall(r'[^\W_]+',s)
n=lambda s:[x for x in w(s)if x[0].isupper()and x!='I']
E=os.environ.get;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(os.listdir(I))[0]
d=json.load(open(I+'/'+f,encoding='utf-8'))
m={x.lower() for x in w(d['message'])if len(x)>2}
r=[]
for l in d['history']:
 if l[:6]=='user: ':
  t=l[6:]
  if any(x.lower() in m for x in w(t)if len(x)>2):r+=[x for x in n(t)if x not in r]
a=d['name']+', '+'yay hug nap calm vent hype alone game'.split()['happy sad tired anxious angry excited lonely bored'.split().index(d['mood'])]+'! Always here for you, spill it all.'
if r:a+=', '+', '.join(r)
e=list(dict.fromkeys(n(d['message'])))
b=[];c=''
for x in e:
 y=x if not c else c+' '+x
 if len(y)<101:c=y
 else:b+=[c];c=x
if c:b+=[c]
os.makedirs(O,exist_ok=True)
open(O+'/'+f[:-2]+'out','w',encoding='utf-8').write(json.dumps({'reply':a,'remember':b})+'\n')
