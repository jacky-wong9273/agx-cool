# Inputs are replays fetched by id via GET https://agx.cool/api/v1/jobs/{id}/replay.json.
# Paths below point at /workspace scratch copies of those replays (and derived dumps).
import json,collections,math
files={'0fb4a326-a14e-443e-a250-7975a4b1c5fb':'db936327-562f-4e39-aac0-45c0a7594a7d.txt','5763ebf1-4f56-43c0-b438-3e9057a0ca9d':'489d76dd-55c5-4f39-8446-00335ffcf1a1.txt','7a873244-d5c5-44cc-8274-27ce7334c137':'00e1648c-b252-4bae-ade7-679a9abc5ef6.txt'}
ME=2;AG=collections.Counter();allst=[]
for jid,fn in files.items():
  d=json.load(open(fn));s=d['streams'];res=d['descriptor']['result']
  tiles=s['public_static'][0]['replay']['map']['tiles']
  roster={r['seat']:r['skill'] for r in s['public_static'][0]['replay']['roster']}
  F={}
  for fr in s['public_frames']: F[fr['state']['tick']]=fr['state']
  T=max(F)
  ev=[(e['frame'],e['event']) for e in s['public_events']]
  def tk(t,seat):
    st=F.get(t) or F[max(k for k in F if k<=t)]
    return next(x for x in st['tanks'] if x['seat']==seat)
  cell=lambda t:(int(t['x']),int(t['y']))
  sh=lambda t:bool((t.get('effects') or {}).get('shield')) or t.get('shield_hp',0)>0
  # spawns
  seen={};spawns=[]
  for t in sorted(F):
    for p in F[t]['pickups']:
      if p['kind']=='star' and p['id'] not in seen: seen[p['id']]=t;spawns.append((t,p))
  picks={e['id']:(f,e) for f,e in ev if e['type']=='pickup' and e['kind']=='star'}
  hits=[(f,e) for f,e in ev if e['type']=='hit']
  kills=[(f,e) for f,e in ev if e['type']=='kill']
  print(f"\n=== {jid} place {res['ranks'][ME]+1}/4 reason {res['reason']} ticks {T} skills {roster}")
  for t0,p in spawns:
    sx,sy=int(p['x']),int(p['y'])
    if p['id'] not in picks: print(' star',p['id'],'t',t0,'never picked');continue
    tp,pe=picks[p['id']];w=pe['seat']
    me=tk(t0,ME)
    def dist(tt):
      if not tt['alive']: return (99,99)
      cx,cy=cell(tt);return (max(abs(cx-sx),abs(cy-sy)),abs(cx-sx)+abs(cy-sy))
    dm=dist(me);riv=[(dist(tk(t0,r)),r) for r in range(4) if r!=ME];rd,rr=min(riv)
    mend=dist(tk(tp,ME))
    contested= w==ME or (me['alive'] and mend[1]<dm[1]-1) or mend[1]<=2
    end=tp+10;ma=tk(min(end,T),ME)
    dmg=sum(e['damage'] for f,e in hits if e['target']==ME and t0<=f<=end)
    blk=sum(1 for f,e in ev if e['type']=='shield_block' and e['target']==ME and t0<=f<=end)
    died=[f for f,e in kills if e['victim']==ME and t0<=f<=end+10]
    myshield=any(sh(tk(t,ME)) for t in range(t0,tp+1) if t in F)
    rshield=any(sh(tk(t,r)) for r in range(4) if r!=ME for t in range(t0,tp+1) if t in F)
    cf=None
    if w!=ME:
      c=tk(tp,w);m=tk(tp,ME)
      if m['alive']:
        (cx,cy),(mx,my)=cell(c),cell(m);dx,dy=cx-mx,cy-my;ch=max(abs(dx),abs(dy))
        al= dx==0 or dy==0 or abs(dx)==abs(dy)
        los=False
        if al and ch>0:
          sx_,sy_=(dx>0)-(dx<0),(dy>0)-(dy<0);los=all(tiles[my+sy_*k][mx+sx_*k] not in 'bsm' for k in range(1,ch))
        kk=[(f,e['killer']) for f,e in kills if e['victim']==w and tp<=f<=tp+20]
        cf=dict(cheb=ch,aligned=al,los=los,chp=c['hp'],cshield=sh(c),killed=kk)
    r=dict(job=jid[:8],id=p['id'],t=t0,site=(sx,sy),winner=w,tp=tp,me_d=dm,riv_d=rd,riv=rr,cont=contested,won=w==ME,hp0=me['hp'] if me['alive'] else 0,hp1=ma['hp'] if ma['alive'] else 0,dmg=dmg,blk=blk,died=died,mysh=myshield,rsh=rshield,cf=cf,wsh=sh(tk(tp,w)),wskill=roster[w])
    allst.append(r);print(' ',{k:v for k,v in r.items() if k!='job'})
  # idle
  idle=collections.Counter();spans=[];cur=0;prev=None;idmg=collections.Counter()
  hitt=collections.Counter()
  for f,e in hits:
    if e['target']==ME: hitt[f]+=e['damage']
  alive=0
  for t in sorted(F):
    m=tk(t,ME)
    if not m['alive']: prev=None;cur=0;continue
    alive+=1;pos=(m['x'],m['y'])
    if prev==pos and not m.get('moving'):
      tl=tiles[int(m['y'])][int(m['x'])];idle[tl]+=1;cur+=1;idmg[tl]+=hitt[t]
    else:
      if cur:spans.append((cur,t-cur,tiles[int(prev[1])][int(prev[0])] if prev else '?'))
      cur=0
    prev=pos
  spans.sort(reverse=True)
  me=tk(T,ME)
  shots=sum(1 for f,e in ev if e['type']=='shot' and e['seat']==ME)
  mh=sum(1 for f,e in hits if e['shooter']==ME)
  deaths=[f for f,e in kills if e['victim']==ME]
  print(f" GATES score {me['score']} stars {me['stars']} kills {me['kills']} deaths {len(deaths)} at {deaths} early {sum(1 for x in deaths if x<400)} shots {shots} hits {mh} ({mh/max(shots,1):.0%}) aliveticks {alive} idle {dict(idle)} idle share {sum(idle.values())/alive:.0%} idle dmg {dict(idmg)} top spans {spans[:5]}")
  for x in range(4): t=tk(T,x);print('   seat',x,roster[x],'score',t['score'],'stars',t['stars'],'kills',t['kills'],'deaths',t['deaths'])
json.dump(allst,open('/workspace/stars.json','w'))
