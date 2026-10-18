import json,glob,collections,os
jobs=json.load(open('pub/jobs.json'))
TOP={'Anoxia D','hhx200405','Jason Su','Wade Gentry I','重生之KENNY'}
rows=[]
def sh(t): return bool((t.get('effects') or {}).get('shield')) or t.get('shield_hp',0)>0
for fn in glob.glob('pub/*.replay.json')+glob.glob('pub/*.v6.json'):
  jid=os.path.basename(fn).split('.')[0]; v6=fn.endswith('v6.json')
  d=json.load(open(fn));s=d['streams'];res=d['descriptor']['result']
  rp=s['public_static'][0]['replay'];tiles=rp['map']['tiles'];roster={r['seat']:r['skill'] for r in rp['roster']}
  names={p['seat']:p['display_name'] for p in jobs[jid]['participants']} if jid in jobs else {2:'Jacky Wong v6'}
  if v6: names={2:'Jacky Wong v6'}
  F={fr['state']['tick']:fr['state'] for fr in s['public_frames']};T=max(F);ticks=sorted(F)
  ev=[(e['frame'],e['event']) for e in s['public_events']]
  def tk(t,seat):
    st=F.get(t) or F[max(k for k in F if k<=t)];return next(x for x in st['tanks'] if x['seat']==seat)
  cell=lambda t:(int(t['x']),int(t['y']))
  seen={};spawns=[]
  for t in ticks:
    for p in F[t]['pickups']:
      if p['kind']=='star' and p['id'] not in seen: seen[p['id']]=t;spawns.append((t,p))
  picks={e['id']:(f,e) for f,e in ev if e['type']=='pickup' and e['kind']=='star'}
  hits=[(f,e) for f,e in ev if e['type']=='hit'];kills=[(f,e) for f,e in ev if e['type']=='kill']
  for seat,nm in names.items():
    if not (nm in TOP or v6): continue
    R=collections.Counter();R['n']=1;R['win']=res['ranks'][seat]==0;R['place']=res['ranks'][seat]+1
    R['loadout_'+roster[seat]]=1
    end=tk(T,seat);R['score']=end['score'];R['stars']=end['stars'];R['kills']=end['kills']
    dts=[f for f,e in kills if e['victim']==seat];R['deaths']=len(dts);R['early']=sum(x<400 for x in dts)
    R['shots']=sum(1 for f,e in ev if e['type']=='shot' and e.get('seat')==seat);R['hits']=sum(1 for f,e in hits if e['shooter']==seat)
    R['dmg_taken']=sum(e['damage'] for f,e in hits if e['target']==seat);R['blocks']=sum(1 for f,e in ev if e['type']=='shield_block' and e['target']==seat)
    R['skill_uses']=sum(1 for f,e in ev if e['type']=='skill' and e['seat']==seat)
    prev=None
    for t in ticks:
      m=tk(t,seat)
      if not m['alive']: prev=None;continue
      R['alive']+=1;c=cell(m);tl=tiles[c[1]][c[0]]
      if max(abs(c[0]-10),abs(c[1]-10))<=3: R['center3']+=1
      if tl=='g': R['grass']+=1
      if prev==(m['x'],m['y']):
        R['idle']+=1; R['idle_open']+= tl=='.'
      prev=(m['x'],m['y'])
    # contests
    for t0,p in spawns:
      if p['id'] not in picks: continue
      tp,pe=picks[p['id']];sx,sy=int(p['x']),int(p['y'])
      me=tk(t0,seat)
      if not me['alive']: continue
      dd=lambda q:abs(cell(q)[0]-sx)+abs(cell(q)[1]-sy)
      md=dd(me);rd=min([dd(tk(t0,r)) for r in range(4) if r!=seat and tk(t0,r)['alive']],default=99)
      fav=md<rd; R['sp_fav' if fav else 'sp_unfav']+=1
      mend=tk(tp,seat);approach= mend['alive'] and dd(mend)<md-1 or pe['seat']==seat
      won=pe['seat']==seat
      k='fav' if fav else 'unfav'
      R[f'{k}_approach']+=approach;R[f'{k}_won']+=won
      if won: R['won_sh']+=any(sh(tk(t,seat)) for t in range(max(0,tp-5),tp+1) if t in F)
      if not fav and not approach and mend['alive']:
        R['skip_grass']+= tiles[cell(mend)[1]][cell(mend)[0]]=='g'
        R['skip_n']+=1
        R['skip_dmg']+=sum(e['damage'] for f,e in hits if e['target']==seat and t0<=f<=tp+10)
        R['skip_dealt']+=sum(e['damage'] for f,e in hits if e['shooter']==seat and t0<=f<=tp+10)
      if approach and not won: R['lost_cont']+=1;R['lost_cont_death']+=any(t0<=f<=tp+20 for f in dts)
    rows.append((nm,jid,R))
json.dump([(a,b,dict(c)) for a,b,c in rows],open('rows.json','w'))
groups=collections.defaultdict(collections.Counter);gj=collections.defaultdict(list)
for nm,jid,R in rows: groups[nm].update(R);gj[nm].append((jid[:8],R['place']))
for nm,G in sorted(groups.items(),key=lambda x:-x[1]['n']):
  n=G['n'];pc=lambda a,b:f"{G[a]/max(G[b],1):.0%}"
  print(f"\n## {nm} n={n} wins={G['win']} ({G['win']/n:.0%}) avg place {G['place']/n:.2f} loadouts { {k[8:]:v for k,v in G.items() if k.startswith('loadout_')} }")
  print(f" per match: score {G['score']/n:.1f} stars {G['stars']/n:.1f} kills {G['kills']/n:.1f} deaths {G['deaths']/n:.1f} early {G['early']/n:.1f} shots {G['shots']/n:.0f} hit {pc('hits','shots')} dmg taken {G['dmg_taken']/n:.1f} blocks {G['blocks']/n:.1f} skill uses {G['skill_uses']/n:.1f}")
  print(f" alive {G['alive']/n:.0f}t center<=3 {pc('center3','alive')} grass {pc('grass','alive')} idle {pc('idle','alive')} idle-open {pc('idle_open','alive')}")
  print(f" spawns fav {G['sp_fav']} approach {pc('fav_approach','sp_fav')} won {pc('fav_won','sp_fav')} | unfav {G['sp_unfav']} approach {pc('unfav_approach','sp_unfav')} won {pc('unfav_won','sp_unfav')} | shield up at own pickup {pc('won_sh','stars')} | lost contests {G['lost_cont']} deaths within {G['lost_cont_death']} | skips {G['skip_n']} ended on grass {pc('skip_grass','skip_n')} dmg taken {G['skip_dmg']} dealt {G['skip_dealt']}")
  print(' jobs',gj[nm])
