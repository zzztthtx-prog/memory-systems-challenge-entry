import json,os,re,glob
S={*"the a an and or of to in on for with is are do does how what when where which who my our your i you it we they this that".split()}
T=lambda x:re.findall("[a-z0-9]+",(x or"").lower())
def F(a,b):
 if a==b:return 1
 if min(a+b)<":":return 0
 x,y=len(a),len(b)
 if x==y:return b in[a[:i]+a[i+1]+a[i]+a[i+2:]for i in range(x-1)]
 if x>y:a,b,x,y=b,a,y,x
 if y-x>1:return 0
 return a in[b[:i]+b[i+1:]for i in range(y)]
D=lambda s:{t[7:]for t in s or[]if t[:7]=="domain:"}
def V(c):
 r=c["request"];q=(r.get("query")or"").strip();qd=D(r.get("scope"));m=(r.get("budget")or{}).get("maxBeliefs")
 t=T(q);u=set(t);j=" "+" ".join(t)+" ";w=u-S;R=[];L=[];O=[];n=0;NC=0
 for e in c["events"]:
  a=e.get("attributes")or{};h=a.get;s=h("scope");ds=D(s);cn=h("canonical_name");pn=h("pinned");ow=e["owner"]==r["user"];X=qd and ds and not qd&ds;NC=NC or cn
  if ow and pn and not(s and"user:universal"not in s and X):n+=1
  if not ow or h("superseded_by")or h("resolved_at")or pn or h("epistemic_status")in("superseded","archived")or h("type")=="open_question"or s and("user:universal"in s or X):continue
  L.append(e);v=0.;Y=h("aliases")or[]
  if cn:Y=[cn.replace("_"," ")]+Y
  for p in Y:
   z=T(p)
   if z:v+=10+2*len(z)if" "+" ".join(z)+" "in j else 8 if len(z)==1and len(z[0])>=4and any(F(z[0],x)for x in u if len(x)>=4)else 1.5*len(set(z)&u)/len(z)
  ct=len(w&set(T(e["content"])));v+=.3*ct;O.append(ct)
  if v>=6:R.append((-v,e["sequence"],e["id"]))
 if not q or m is not None and m<=n:return
 R.sort()
 if R:return[x[2]for x in R][:10]
 if L and not NC:
  k=O.index(max(O))
  if O[k]:return[L[k]["id"]]
  if"city"in u or"where"in u:
   for e in L:
    if any(x[:1].isupper()and x.lower().strip(".,;:!?()")not in"january february march april may june july august september october november december monday tuesday wednesday thursday friday saturday sunday jan feb mar apr jun jul aug sep sept oct nov dec mon tue tues wed thu thur thurs fri sat sun".split()for x in e["content"].split()[1:]):return[e["id"]]
d,o=[os.environ[k]for k in("MAKEFUN_INPUT_DIR","MAKEFUN_OUTPUT_DIR")];n=[x[len(d)+1:]for x in glob.glob(d+"/*.in")];A=[]
if n:
 try:A=V(json.load(open(d+"/"+n[0],encoding="utf-8")))or[]
 except Exception:A=[]
 open(o+"/"+n[0][:-3]+".out","w").write(json.dumps(A)+"\n")
