import os,json,re
W=re.compile(r'[^\W_]+').findall
S='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
G=os.getenv
I=G('MAKEFUN_INPUT_DIR','/input')
O=G('MAKEFUN_OUTPUT_DIR','/output')
N=lambda x:x[0].isupper()
for f in (x for x in os.listdir(I)if x[-3:]=='.in'):
 a,o,h,m=json.load(open(I+'/'+f)).values();g=S[S.index(o)+1]
 w=W(m)
 mw={x.lower()for x in w if x[2:]}
 n=list({x:1 for t in h if t[0]=='u'and set(map(str.lower,W(t[6:])))&mw for x in W(t[6:])if N(x)})
 x=next((t for t in w if t[2:]and t.lower()not in 'stupid idiot dumb pathetic loser chatbot assistant whatever'.split()),'')
 r=' '.join([a,g,x,*n,str(len(h))])
 if len(r)>400:r=' '.join([a,g,*n])
 v=list({t:1 for t in w if N(t)})
 e=[]
 for t in v:
  if e and len(e[-1]+' '+t)<101:e[-1]+=' '+t
  else:e+=[t]
 open(O+'/'+f[:-2]+'out','w').write(json.dumps(dict(reply=r,remember=e))+'\n')
