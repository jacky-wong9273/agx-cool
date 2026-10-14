import json,collections
from pen import analyze,JOBS,sh
jid='a1113fde-b650-4068-8836-bcc574a181eb'
o,tl,res,names,roster=analyze(f'pen/{jid}.replay.json',jid,want_timeline=[1,2])
print(res['ranks'],res['reason'],names,roster)
for nm,j,seat,R in o:
  R=dict(R);print(nm,seat,{k:R.get(k,0) for k in ['place','score','stars','kills','deaths','dmg','blocks','casts','shots','hits','threats','thr_hit','thr_block','thr_avoid','cast_reactive','center3','grass','idle','idle_open','exposed','close3','alive','sp_fav','fav_won','sp_unfav','unfav_appr','unfav_won','lost_cont','cwin_dmg','pick_shield']},'nearest',round(R['near_sum']/R['near_n'],1))
d=json.load(open(f'pen/{jid}.replay.json'));s=d['streams']
F={fr['state']['tick']:fr['state'] for fr in s['public_frames']}
ev=[(e['frame'],e['event']) for e in s['public_events']]
# damage/blocks/kills/pickups timeline for seats 1,2
for f,e in ev:
  if e['type'] in('hit','shield_block','kill','pickup','skill','respawn') and (e.get('target') in(1,2) or e.get('victim') in(1,2) or (e['type'] in('pickup','skill','respawn') and e.get('seat') in(1,2)) or (e['type']=='hit' and e.get('shooter') in(1,2))):
    st=F[f] if f in F else F[max(k for k in F if k<=f)];t={x['seat']:x for x in st['tanks']}
    print(f,e['type'],{k:v for k,v in e.items() if k in('seat','kind','shooter','target','victim','killer','damage')},'| us',(t[1]['x'],t[1]['y'],t[1]['hp'],sh(t[1])),'pen',(t[2]['x'],t[2]['y'],t[2]['hp'],sh(t[2])))
# phase summary
for a in range(0,1200,200):
  for seat in(1,2):
    xs=[F[t]['tanks'][seat] for t in F if a<=t<a+200 and F[t]['tanks'][seat]['alive']]
    if not xs: continue
    dc=sum(max(abs(int(x['x'])-10),abs(int(x['y'])-10)) for x in xs)/len(xs)
    print(a,'seat',seat,'alive',len(xs),'mean cheb to center',round(dc,1))
