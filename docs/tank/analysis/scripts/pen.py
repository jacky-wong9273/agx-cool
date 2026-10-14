# Per-player replay metrics (extends gen.py): threats, shield timing, exposure.
import json,glob,collections,os,sys,math
JOBS={};[JOBS.update(json.load(open(f))) for f in ['pub/jobs.json','pen/jobs.json']]
FOCUS={'Penumbra','Anoxia D','Jacky Wong'}
OUR_V6_FROM='2026-10-14T11:50'   # v6 tipped ~11:45 UTC; 11:45 job excluded as ambiguous
DIRS={0:(0,-1),1:(1,-1),2:(1,0),3:(1,1),4:(0,1),5:(-1,1),6:(-1,0),7:(-1,-1)}
def sh(t): return bool((t.get('effects') or {}).get('shield')) or t.get('shield_hp',0)>0
def analyze(fn,jid,want_timeline=None):
  d=json.load(open(fn));s=d['streams'];res=d['descriptor']['result']
  rp=s['public_static'][0]['replay'];tiles=rp['map']['tiles'];roster={r['seat']:r['skill'] for r in rp['roster']}
  names={p['seat']:p['display_name'] for p in JOBS[jid]['participants']}
  F={fr['state']['tick']:fr['state'] for fr in s['public_frames']};ticks=sorted(F);T=ticks[-1]
  ev=[(e['frame'],e['event']) for e in s['public_events']]
  TK={t:{x['seat']:x for x in F[t]['tanks']} for t in ticks}
  def tk(t,seat):
    while t not in TK: t-=1
    return TK[t][seat]
  cell=lambda t:(int(t['x']),int(t['y']))
  hits=[(f,e) for f,e in ev if e['type']=='hit'];kills=[(f,e) for f,e in ev if e['type']=='kill']
  blocks=[(f,e) for f,e in ev if e['type']=='shield_block']
  seen={};spawns=[]
  for t in ticks:
    for p in F[t]['pickups']:
      if p['kind']=='star' and p['id'] not in seen: seen[p['id']]=t;spawns.append((t,p))
  picks={e['id']:(f,e) for f,e in ev if e['type']=='pickup' and e['kind']=='star'}
  out=[]
  for seat,nm in names.items():
    if nm not in FOCUS: continue
    if nm=='Jacky Wong' and JOBS[jid]['created_at']<OUR_V6_FROM: continue
    R=collections.Counter();R['n']=1;R['win']=res['ranks'][seat]==0;R['place']=res['ranks'][seat]+1;R['loadout_'+roster[seat]]=1
    end=tk(T,seat);R['score']=end['score'];R['stars']=end['stars'];R['kills']=end['kills']
    dts=[f for f,e in kills if e['victim']==seat];R['deaths']=len(dts);R['early']=sum(x<400 for x in dts)
    R['shots']=sum(1 for f,e in ev if e['type']=='shot' and e.get('seat')==seat);R['hits']=sum(1 for f,e in hits if e['shooter']==seat)
    R['blocks']=sum(1 for f,e in blocks if e['target']==seat)
    R['hits_on']=sum(1 for f,e in hits if e['target']==seat)
    R['dmg']=sum(e['damage'] for f,e in hits if e['target']==seat)-R['blocks']   # a blocked shell still logs a hit event; net hp loss
    R['repair']=sum(1 for f,e in ev if e['type']=='pickup' and e['seat']==seat and e['kind']=='repair');R['ammo_pk']=sum(1 for f,e in ev if e['type']=='pickup' and e['seat']==seat and e['kind']=='ammo')
    myhits=[(f,e) for f,e in hits if e['shooter']==seat];bset={(f,e['target']) for f,e in blocks}
    R['myhits_real']=sum(1 for f,e in myhits if (f,e['target']) not in bset)
    casts=[f for f,e in ev if e['type']=='skill' and e['seat']==seat];R['casts']=len(casts)
    # incoming = hits + blocks on us; shielded share
    R['incoming']=R['hits_on']
    # threats: enemy shells on collision course within 4 cells
    threat={} # shell id -> first tick
    tl=[]
    prev=None
    for t in ticks:
      m=TK[t][seat]
      if not m['alive']: prev=None;continue
      R['alive']+=1;c=cell(m);tile=tiles[c[1]][c[0]]
      R['hp1_t']+=m['hp']<=1;R['hp1_center']+=(m['hp']<=1 and max(abs(c[0]-10),abs(c[1]-10))<=3)
      R['center3']+=max(abs(c[0]-10),abs(c[1]-10))<=3;R['grass']+=tile=='g'
      if prev==(m['x'],m['y']): R['idle']+=1;R['idle_open']+=tile=='.'
      prev=(m['x'],m['y']);R['shield_up']+=sh(m)
      rv=[TK[t][r] for r in TK[t] if r!=seat and TK[t][r]['alive']]
      if rv:
        dn=min(max(abs(r['x']-m['x']),abs(r['y']-m['y'])) for r in rv);R['near_sum']+=dn;R['near_n']+=1;R['close3']+=dn<=3
        exp=False
        for r in rv:
          (rx,ry)=cell(r);dx,dy=rx-c[0],ry-c[1];ch=max(abs(dx),abs(dy))
          if 0<ch<=8 and (dx==0 or dy==0 or abs(dx)==abs(dy)):
            sx_,sy_=(dx>0)-(dx<0),(dy>0)-(dy<0)
            if all(tiles[c[1]+sy_*k][c[0]+sx_*k] not in 'bsm' for k in range(1,ch)): exp=True
        R['exposed']+=exp
      for shl in F[t]['shells']:
        if shl['owner']==seat or shl['id'] in threat: continue
        vx,vy=DIRS[shl['dir']];n=math.hypot(vx,vy);vx/=n;vy/=n
        rx,ry=m['x']-shl['x'],m['y']-shl['y'];along=rx*vx+ry*vy;perp=abs(rx*vy-ry*vx)
        if 0<along<=4 and perp<0.7: threat[shl['id']]=t
    R['threats']=len(threat)
    hit_ids={e.get('id') for f,e in hits if e['target']==seat}
    bt=[f for f,e in blocks if e['target']==seat]
    for sid,t0 in threat.items():
      if sid in hit_ids: R['thr_hit']+=1
      elif any(t0<=f<=t0+8 for f in bt): R['thr_block']+=1
      else: R['thr_avoid']+=1
    # shield cast timing: threat within 3 ticks before/at cast, or rival exposed
    for c0 in casts:
      R['cast_reactive']+=any(c0-3<=t0<=c0 for t0 in threat.values())
      R['cast_near_star']+=any(t0<=c0<=picks.get(p['id'],(t0+60,))[0] for t0,p in spawns)
    # shield up when shot at
    shot_at=[f for f,e in hits if e['target']==seat]+bt
    R['shotat_shield']=len(bt)
    # stars
    for t0,p in spawns:
      if p['id'] not in picks: continue
      tp,pe=picks[p['id']];sx,sy=int(p['x']),int(p['y']);me=tk(t0,seat)
      if not me['alive']: continue
      dd=lambda q:abs(cell(q)[0]-sx)+abs(cell(q)[1]-sy)
      md=dd(me);rd=min([dd(tk(t0,r)) for r in range(4) if r!=seat and tk(t0,r)['alive']],default=99)
      k='fav' if md<rd else 'unfav';R['sp_'+k]+=1
      mend=tk(tp,seat);won=pe['seat']==seat;appr=won or (mend['alive'] and dd(mend)<md-1)
      R[k+'_appr']+=appr;R[k+'_won']+=won
      if won: R['pick_shield']+=sh(tk(tp,seat));R['pick_hp']+=tk(tp,seat)['hp'];R['pick_hp1']+=tk(tp,seat)['hp']<=1
      if appr and not won: R['lost_cont']+=1;R['lost_cont_death']+=any(t0<=f<=tp+20 for f in dts)
      R['cwin_dmg']+=sum(e['damage'] for f,e in hits if e['target']==seat and t0<=f<=tp+10)
    out.append((nm,jid,seat,R))
  tline=None
  if want_timeline:
    tline=[]
    for f,e in ev:
      if e['type'] in('hit','shield_block','skill','kill','pickup','shot','respawn') and any(e.get(k) in want_timeline for k in('seat','target','shooter','victim','killer')):
        snap={s_:(round(TK[max(x for x in ticks if x<=f)][s_]['x'],1),round(TK[max(x for x in ticks if x<=f)][s_]['y'],1),TK[max(x for x in ticks if x<=f)][s_]['hp']) for s_ in want_timeline}
        tline.append((f,e,snap))
  return out,tline,res,names,roster
if __name__=='__main__':
  rows=[]
  files={}
  for fn in glob.glob('pen/*.replay.json')+glob.glob('pub/*.replay.json'): files[os.path.basename(fn).split('.')[0]]=fn
  for fn in glob.glob('pub/*.v6.json'): files[os.path.basename(fn).split('.')[0]]=fn
  for jid,fn in files.items():
    if jid not in JOBS: continue
    o,_,_,_,_=analyze(fn,jid);rows+=o
  json.dump([(a,b,c,dict(d)) for a,b,c,d in rows],open('pen_rows.json','w'),ensure_ascii=False)
  G=collections.defaultdict(collections.Counter);J=collections.defaultdict(list)
  for nm,jid,seat,R in rows: G[nm].update(R);J[nm].append((jid[:8],R['place'],R['dmg']))
  for nm,g in G.items():
    n=g['n'];p=lambda a,b:f"{g[a]/max(g[b],1):.0%}"
    print(f"\n## {nm} n={n} wins {g['win']} ({g['win']/n:.0%}) place {g['place']/n:.2f} loadout { {k[8:]:v for k,v in g.items() if k.startswith('loadout_')} }")
    print(f" /match score {g['score']/n:.1f} stars {g['stars']/n:.1f} kills {g['kills']/n:.1f} deaths {g['deaths']/n:.2f} early {g['early']/n:.2f} DMG TAKEN {g['dmg']/n:.1f} blocks {g['blocks']/n:.1f} casts {g['casts']/n:.1f} shots {g['shots']/n:.0f} hit {p('hits','shots')}")
    print(f" shielded share of incoming {p('blocks','incoming')} incoming/match {g['incoming']/n:.1f} | threats/match {g['threats']/n:.1f}: hit {p('thr_hit','threats')} blocked {p('thr_block','threats')} avoided {p('thr_avoid','threats')} | casts reactive(threat<=3t) {p('cast_reactive','casts')} during star window {p('cast_near_star','casts')} | shield-up time {p('shield_up','alive')} at own pickup {p('pick_shield','stars')}")
    print(f" center {p('center3','alive')} grass {p('grass','alive')} idle {p('idle','alive')} idle-open {p('idle_open','alive')} mean nearest rival {g['near_sum']/max(g['near_n'],1):.1f} rival<=3 {p('close3','near_n')} exposed(LOS<=8) {p('exposed','alive')} alive/match {g['alive']/n:.0f}")
    print(f" fav {g['sp_fav']} appr {p('fav_appr','sp_fav')} won {p('fav_won','sp_fav')} | unfav {g['sp_unfav']} appr {p('unfav_appr','sp_unfav')} won {p('unfav_won','sp_unfav')} | lost cont {g['lost_cont']} deaths {g['lost_cont_death']} | dmg in star windows {g['cwin_dmg']/n:.1f}/match")
    print(f" NET hp lost/match {g['dmg']/n:.1f} hits on them {g['hits_on']/n:.1f} | real (unblocked) hits dealt {g['myhits_real']/n:.1f} of {g['hits']/n:.1f} | repair {g['repair']/n:.1f} ammo {g['ammo_pk']/n:.1f} | mean hp at own star pickup {g['pick_hp']/max(g['stars'],1):.2f} pickups at hp1 {p('pick_hp1','stars')} | time at hp<=1 {p('hp1_t','alive')} of which in center {p('hp1_center','hp1_t')}")
    print(' jobs',J[nm])
