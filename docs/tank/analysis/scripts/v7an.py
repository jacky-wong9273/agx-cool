# v7 leads: per player-match metrics from public replays (agx.public-replay.v1).
import json,glob,os,sys,collections
from multiprocessing import Pool
JOBS=json.load(open('jobs.json'));LB={e['display_name']:e for e in json.load(open('leaderboard.json'))}
V6=set(open('v6_ids.txt').read().split())
ME='Jacky Wong';DEC=120  # decile = 120 ticks of a 1200-tick match
cheb=lambda a,b:max(abs(a[0]-b[0]),abs(a[1]-b[1]))
def an(fn):
  jid=os.path.basename(fn)[:-5]
  try: d=json.load(open(fn))
  except Exception: return None
  s=d['streams'];rp=s['public_static'][0]['replay'];tiles=rp['map']['tiles']
  roster={r['seat']:r for r in rp['roster']}
  names={p['seat']:p['display_name'] for p in JOBS[jid]['participants']}
  F={}
  for fr in s['public_frames']: F[fr['state']['tick']]=fr['state']
  ticks=sorted(F);T=ticks[-1]
  TK={t:{x['seat']:x for x in F[t]['tanks']} for t in ticks}
  def tk(t,seat):
    while t not in TK and t>0: t-=1
    return TK[t][seat]
  ev=[(e['frame'],e['event']) for e in s['public_events']]
  hits=[(f,e) for f,e in ev if e['type']=='hit'];kills=[(f,e) for f,e in ev if e['type']=='kill']
  blk={(f,e['target']) for f,e in ev if e['type']=='shield_block'}
  picks=[(f,e) for f,e in ev if e['type']=='pickup']
  pos=lambda x:(x['x'],x['y'])
  def piks(t,kind):
    while t not in F and t>0: t-=1
    return [p for p in F[t]['pickups'] if p['kind']==kind]
  rows=[];deaths=[]
  for seat,nm in names.items():
    if nm==ME and jid not in V6: continue
    R=collections.Counter();lb=LB.get(nm,{})
    R.update(n=1,place=JOBS[jid]['result']['ranks'][seat]+1)
    end=tk(T,seat);R.update(score=end['score'],stars=end['stars'],kills=end['kills'],deaths=end['deaths'],lives=end['lives'])
    R['fired']=int(any(e['type']=='shot' and e.get('seat')==seat for f,e in ev))
    for f,e in hits:
      if e['target']==seat and (f,seat) not in blk: R[f'dmg_d{min(f//DEC,9)}']+=e['damage']
    for f,e in kills:
      if e['victim']==seat: R[f'death_d{min(f//DEC,9)}']+=1
      if seat in e.get('killers',[e['killer']]): R[f'kill_d{min(f//DEC,9)}']+=1
    # star contest intensity: rivals alive within 4 cells of the pickup at pickup tick
    for f,e in picks:
      if e['seat']!=seat: continue
      if e['kind']=='star':
        c=sum(1 for r in names if r!=seat and tk(f,r)['alive'] and cheb(pos(tk(f,r)),(e['x'],e['y']))<=4)
        ph='early' if f<400 else 'late'
        R[f'star_{ph}']+=1;R[f'starriv_{ph}']+=c;R[f'starcont_{ph}']+=c>0
      if e['kind']=='repair': R['repair_pk']+=1
    # early contest exposure (first 10% = 120 ticks): ticks with a live rival within 4 cells
    prev=None;low_ep=None
    for t in ticks:
      m=TK[t][seat]
      if not m['alive']: prev=None;continue
      R['alive']+=1;c=(int(m['x']),int(m['y']));tile=tiles[c[1]][c[0]]
      rv=[TK[t][r] for r in TK[t] if r!=seat and TK[t][r]['alive']]
      dn=min([cheb(pos(r),pos(m)) for r in rv] or [99])
      if t<DEC: R['early_close4']+=dn<=4
      R['close4']+=dn<=4
      idle= prev==(m['x'],m['y']);prev=(m['x'],m['y'])
      R['idle']+=idle;R['grass']+=tile=='g'
      if m['hp']<=1: R['hp1_t']+=1
      if m['hp']<=2:
        R['low_t']+=1
        rep=piks(t,'repair') if t%5==0 else None
        if rep is not None:
          R['low_s']+=1;R['low_rep_avail_s']+=bool(rep)
          if idle and tile=='g': R['low_idle_grass_s']+=1;R['low_idle_grass_rep_s']+=bool(rep)
        # low-hp episode start
        if low_ep is None:
          rep=piks(t,'repair');dr=min([cheb(pos(p),pos(m)) for p in rep] or [None]) if rep else None
          low_ep=dict(t=t,hp=m['hp'],dr=dr)
      elif low_ep is not None: low_ep=None
      if low_ep is not None and t==low_ep['t']:
        # outcome over next 150 ticks
        t2=t+150;died=any(e['victim']==seat and t<f<=t2 for f,e in kills)
        took=next((f for f,e in picks if e['seat']==seat and e['kind']=='repair' and t<=f<=t2),None)
        dist=0;pp=pos(m)
        if took:
          for u in range(t,took+1):
            if u in TK and TK[u][seat]['alive']: q=pos(TK[u][seat]);dist+=cheb(q,pp);pp=q
        R['ep_n']+=1;R['ep_rep_avail']+=low_ep['dr'] is not None;R['ep_rep_near6']+=(low_ep['dr'] is not None and low_ep['dr']<=6)
        R['ep_took']+=took is not None;R['ep_died']+=died
        R['ep_took_died']+=bool(took) and died;R['ep_avail_notook_died']+=(not took) and low_ep['dr'] is not None and died
        R['ep_took_dist']+=dist;R['ep_avail_notook']+=(not took) and low_ep['dr'] is not None
    # engagement: target hp when this seat lands a real hit; star value approx
    for f,e in hits:
      if e['shooter']==seat and (f,e['target']) not in blk:
        th=tk(f-1,e['target'])['hp'];R['hits']+=1;R['hit_tlow']+=th<=1
        ts=tk(f-1,e['target'])['stars'];R['hit_trich']+=ts>=tk(f-1,seat)['stars']
    R['shots']=sum(1 for f,e in ev if e['type']=='shot' and e.get('seat')==seat)
    if nm==ME:  # D1-D5 condition proxies from replay state (no decision tags in traces)
      st1=st2=st4=st5=False;pm=None
      for t in ticks:
        m=TK[t][seat]
        if not m['alive']: st1=st4=st5=False;pm=None;continue
        rv=[TK[t][r] for r in TK[t] if r!=seat and TK[t][r]['alive']]
        dn=min([cheb(pos(r),pos(m)) for r in rv] or [99]);shup=bool((m.get('effects') or {}).get('shield'))
        lowst= m['hp']<=1 and not shup and m.get('skill_cd',0)>0
        stars_live=piks(t,'star');rep=piks(t,'repair')
        c1= lowst and dn<=4 and any(cheb(pos(p),(10.5,10.5))<=3 for p in stars_live)
        if c1 and not st1: R['D1_ep']+=1
        st1=c1
        if pm is not None and pm and not shup and dn<=4: R['D2_ep']+=1
        pm=shup
        c4= m['hp']<=2 and any(cheb(pos(p),pos(m))<=8 for p in rep) and not stars_live
        if c4 and not st4:
          R['D4_ep']+=1;R['D4_took']+=any(e['seat']==seat and e['kind']=='repair' and t<=f<=t+30 for f,e in picks)
        st4=c4
        c5= lowst and not stars_live and dn<=8
        if c5 and not st5: R['D5_ep']+=1
        st5=c5
        if c5: R['D5_t']+=1;R['D5_t_grass']+=tiles[int(m['y'])][int(m['x'])]=='g'
    rows.append(dict(job=jid,seat=seat,name=nm,lb_rank=lb.get('rank'),wr=lb.get('win_rate_percent'),loadout=roster[seat]['skill'],T=T,created=JOBS[jid]['created_at'],**R))
    if nm==ME:
      for f,e in kills:
        if e['victim']!=seat: continue
        m=tk(f-1,seat);k=e['killer']
        kt=tk(f-1,k) if k is not None and k in names else None
        rep=piks(f-1,'repair');st=piks(f-1,'star')
        deaths.append(dict(job=jid,tick=f,decile=f//DEC,hp_before=m['hp'],cell=pos(m),tile=tiles[int(m['y'])][int(m['x'])],
          killer=names.get(k),killer_loadout=roster[k]['skill'] if k in roster else None,killer_effects=(kt or {}).get('effects'),killer_hp=(kt or {}).get('hp'),
          killer_dist=cheb(pos(kt),pos(m)) if kt else None,rep_dist=min([cheb(pos(p),pos(m)) for p in rep] or [None]),star_dist=min([cheb(pos(p),pos(m)) for p in st] or [None]),
          our_effects=m.get('effects'),our_stars=m['stars'],our_ammo=m['ammo'],
          picked_star_10=any(e2['seat']==seat and e2['kind']=='star' and f-10<=f2<=f for f2,e2 in picks),
          rivals4=sum(1 for r in names if r!=seat and tk(f-1,r)['alive'] and cheb(pos(tk(f-1,r)),pos(m))<=4)))
  return rows,deaths
if __name__=='__main__':
  fs=sorted(glob.glob('rp/*.json'))
  with Pool(8) as p: res=[r for r in p.map(an,fs) if r]
  rows=[x for r,_ in res for x in r];deaths=[x for _,d in res for x in d]
  json.dump(rows,open('out/rows.json','w'));json.dump(deaths,open('out/v6_deaths.json','w'))
  print(len(fs),len(rows),len(deaths))
