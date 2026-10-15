import json,statistics as S,collections
rows=json.load(open('out/rows.json'));deaths=json.load(open('out/v6_deaths.json'))
ME='Jacky Wong'
def grp(r):
  if r['name']==ME: return 'us_v6'
  k=r['lb_rank']
  if k is None: return 'unranked'
  return 'top10' if k<=10 else ('bottom20' if k>=75 else 'mid')
for r in rows: r['grp']=grp(r)
G=collections.defaultdict(list)
for r in rows: G[r['grp']].append(r);G['all_field' if r['name']!=ME else 'x'].append(r)
order=['top10','mid','bottom20','us_v6','all_field']
g=lambda r,k:r.get(k,0)
mean=lambda xs:(sum(xs)/len(xs)) if xs else float('nan')
out=[]
P=lambda *a:out.append(' '.join(str(x) for x in a))
P('## Groups (player-matches)');[P(k,len(G[k]),'players',len({r['name'] for r in G[k]})) for k in order]
P('\n## H1 phase table: mean per player-match by decile (120 ticks) — net hp lost / deaths / kills')
P('grp|n|'+'|'.join(f'd{i}' for i in range(10)))
for k in order:
  for m in ['dmg','death','kill']:
    P(f'{k} {m}|{len(G[k])}|'+'|'.join(f"{mean([g(r,f'{m}_d{i}') for r in G[k]]):.2f}" for i in range(10)))
P('\n## H1 star contest intensity (rivals alive within 4 cells of pickup); early = tick<400, late >=400')
for k in order:
  for ph in ['early','late']:
    n=sum(g(r,f'star_{ph}') for r in G[k]);P(k,ph,'stars n=',n,'mean rivals',round(sum(g(r,f'starriv_{ph}') for r in G[k])/max(n,1),2),'contested share',round(sum(g(r,f'starcont_{ph}') for r in G[k])/max(n,1),2))
P('\n## H1 early-contest split (all non-us player-matches): early hp lost (d0) and early close4 ticks')
F=[r for r in rows if r['name']!=ME]
def summ(lbl,xs):P(lbl,'n=',len(xs),'score',round(mean([r['score'] for r in xs]),1),'median',S.median([r['score'] for r in xs]) if xs else '-','late stars',round(mean([g(r,'star_late') for r in xs]),2),'deaths',round(mean([r['deaths'] for r in xs]),2),'kills',round(mean([r['kills'] for r in xs]),2),'win%',round(100*mean([r['place']==1 for r in xs]),1))
for lo,hi in [(0,0),(1,1),(2,2),(3,99)]: summ(f'early dmg d0 in [{lo},{hi}]',[r for r in F if lo<=g(r,'dmg_d0')<=hi])
summ('early death (d0) yes',[r for r in F if g(r,'death_d0')>0]);summ('early death no',[r for r in F if g(r,'death_d0')==0])
ec=sorted(g(r,'early_close4') for r in F);q1,q2=ec[len(ec)//3],ec[2*len(ec)//3]
P('early_close4 tercile cuts',q1,q2)
summ('early close4 low',[r for r in F if g(r,'early_close4')<q1]);summ('early close4 mid',[r for r in F if q1<=g(r,'early_close4')<q2]);summ('early close4 high',[r for r in F if g(r,'early_close4')>=q2])
# rank correlation
def sp(a,b):
  def rk(v):
    o=sorted(range(len(v)),key=lambda i:v[i]);R=[0]*len(v);i=0
    while i<len(o):
      j=i
      while j+1<len(o) and v[o[j+1]]==v[o[i]]: j+=1
      for x in range(i,j+1): R[o[x]]=(i+j)/2
      i=j+1
    return R
  ra,rb=rk(a),rk(b);ma,mb=mean(ra),mean(rb)
  num=sum((x-ma)*(y-mb) for x,y in zip(ra,rb));den=(sum((x-ma)**2 for x in ra)*sum((y-mb)**2 for y in rb))**.5
  return round(num/den,3)
P('spearman(early dmg d0, score)',sp([g(r,'dmg_d0') for r in F],[r['score'] for r in F]),'n',len(F))
P('spearman(early dmg d0, late stars)',sp([g(r,'dmg_d0') for r in F],[g(r,'star_late') for r in F]))
P('spearman(early close4, score)',sp([g(r,'early_close4') for r in F],[r['score'] for r in F]))
P('spearman(early close4, late stars)',sp([g(r,'early_close4') for r in F],[g(r,'star_late') for r in F]))
P('spearman(deaths, late stars)',sp([r['deaths'] for r in F],[g(r,'star_late') for r in F]))
P('spearman(lives left at t400 proxy: early deaths d0-d3, late stars)',sp([sum(g(r,f'death_d{i}') for i in range(4)) for r in F],[g(r,'star_late') for r in F]))
P('\n## H2 repairs at low hp (episode = first tick hp<=2 in a life stretch; outcome window 150 ticks)')
for k in order:
  xs=G[k];e=sum(g(r,'ep_n') for r in xs);av=sum(g(r,'ep_rep_avail') for r in xs);tk=sum(g(r,'ep_took') for r in xs)
  P(k,'player-matches',len(xs),'episodes',e,'repair on field at onset',av,f'({av/max(e,1):.0%})','within6',sum(g(r,'ep_rep_near6') for r in xs),'took repair<=150t',tk,f'({tk/max(e,1):.0%}; of avail {tk/max(av,1):.0%})',
    'died<=150t',sum(g(r,'ep_died') for r in xs),'died|took',f"{sum(g(r,'ep_took_died') for r in xs)}/{tk}",'died|avail&skip',f"{sum(g(r,'ep_avail_notook_died') for r in xs)}/{sum(g(r,'ep_avail_notook') for r in xs)}",
    'mean path cells to kit',round(sum(g(r,'ep_took_dist') for r in xs)/max(tk,1),1),'repair pickups/match',round(mean([g(r,'repair_pk') for r in xs]),2))
  ls=sum(g(r,'low_s') for r in xs);P('   low-hp samples(5t)',ls,'repair on field',f"{sum(g(r,'low_rep_avail_s') for r in xs)/max(ls,1):.0%}",'idle on grass',f"{sum(g(r,'low_idle_grass_s') for r in xs)/max(ls,1):.1%}",'idle on grass while kit on field',f"{sum(g(r,'low_idle_grass_rep_s') for r in xs)/max(ls,1):.1%}")
P('\n## H3 behaviour by group (shares of alive ticks)')
for k in order:
  xs=G[k];al=sum(g(r,'alive') for r in xs);h=sum(g(r,'hits') for r in xs)
  P(k,'n',len(xs),'score',round(mean([r['score'] for r in xs]),1),'win%',round(100*mean([r['place']==1 for r in xs]),1),'stars',round(mean([r['stars'] for r in xs]),2),'kills',round(mean([r['kills'] for r in xs]),2),'deaths',round(mean([r['deaths'] for r in xs]),2),
    'idle',f"{sum(g(r,'idle') for r in xs)/al:.0%}",'grass',f"{sum(g(r,'grass') for r in xs)/al:.0%}",'rival<=4',f"{sum(g(r,'close4') for r in xs)/al:.0%}",'early rival<=4 ticks',round(mean([g(r,'early_close4') for r in xs]),1),
    'early starcont share',f"{sum(g(r,'starcont_early') for r in xs)/max(1,sum(g(r,'star_early') for r in xs)):.0%}",'shots',round(mean([g(r,'shots') for r in xs]),1),'real hits',round(mean([g(r,'hits') for r in xs]),1),'hits on 1hp target',f"{sum(g(r,'hit_tlow') for r in xs)/max(h,1):.0%}",'hits on target with >= our stars',f"{sum(g(r,'hit_trich') for r in xs)/max(h,1):.0%}",
    'hp1 share',f"{sum(g(r,'hp1_t') for r in xs)/al:.0%}",'loadouts',dict(collections.Counter(r['loadout'] for r in xs).most_common(5)))
P('\n## Top-10 players individually')
for nm in sorted({r['name'] for r in G['top10']},key=lambda n:next(r['lb_rank'] for r in rows if r['name']==n)):
  xs=[r for r in rows if r['name']==nm];al=sum(g(r,'alive') for r in xs)
  P(f"#{xs[0]['lb_rank']} {nm} wr{xs[0]['wr']}% n={len(xs)} score {mean([r['score'] for r in xs]):.1f} stars {mean([r['stars'] for r in xs]):.1f} kills {mean([r['kills'] for r in xs]):.1f} deaths {mean([r['deaths'] for r in xs]):.2f} idle {sum(g(r,'idle') for r in xs)/al:.0%} grass {sum(g(r,'grass') for r in xs)/al:.0%} early_close4 {mean([g(r,'early_close4') for r in xs]):.0f} dmg_d0 {mean([g(r,'dmg_d0') for r in xs]):.2f} repairs {mean([g(r,'repair_pk') for r in xs]):.2f} loadout {collections.Counter(r['loadout'] for r in xs).most_common(1)[0][0]}")
P('\n## v6 gates (n=%d)'%len(G['us_v6']))
U=G['us_v6']
P('score median',S.median([r['score'] for r in U]),'(>=31)','scores',[r['score'] for r in U])
P('deaths/match',round(mean([r['deaths'] for r in U]),3),'(<=1.8)')
P('time at 1hp share of alive',[f"{r['hp1_t']/r['alive']:.0%}" for r in U],'pooled',f"{sum(r['hp1_t'] for r in U)/sum(r['alive'] for r in U):.1%}",'median',f"{S.median([r['hp1_t']/r['alive'] for r in U]):.1%}",'(<=18%)','median ticks',S.median([r['hp1_t'] for r in U]))
P('stars median',S.median([r['stars'] for r in U]),'(>=8)');P('fired every match',all(r['fired'] for r in U));P('place',[r['place'] for r in U],'wins',sum(r['place']==1 for r in U))
for D in ['D1_ep','D2_ep','D4_ep','D4_took','D5_ep','D5_t','D5_t_grass']: P(D,'total',sum(g(r,D) for r in U),'per match',[g(r,D) for r in U])
P('\n## v6 deaths (n=%d)'%len(deaths))
c=collections.Counter
P('hp before',c(d['hp_before'] for d in deaths));P('decile',sorted(c(d['decile'] for d in deaths).items()))
P('killer loadout',c(d['killer_loadout'] for d in deaths));P('killer effects',c(json.dumps(d['killer_effects'] and sorted(d['killer_effects'])) for d in deaths))
P('killer names',c(d['killer'] for d in deaths).most_common());P('killer dist',c(d['killer_dist'] for d in deaths));P('killer hp',c(d['killer_hp'] for d in deaths))
P('our effects',c(json.dumps(d['our_effects'] and sorted(d['our_effects'])) for d in deaths));P('tile',c(d['tile'] for d in deaths))
P('center cheb',c(max(abs(d['cell'][0]-10.5),abs(d['cell'][1]-10.5)) for d in deaths))
P('repair on field',sum(d['rep_dist'] is not None for d in deaths),'dists',sorted(d['rep_dist'] for d in deaths if d['rep_dist'] is not None))
P('star live',sum(d['star_dist'] is not None for d in deaths),'dists',sorted(d['star_dist'] for d in deaths if d['star_dist'] is not None),'picked star in last 10t',sum(d['picked_star_10'] for d in deaths))
P('rivals within 4',c(d['rivals4'] for d in deaths));P('ammo',c(d['our_ammo'] for d in deaths))
for d in deaths: P(' ',d['job'][:8],d['tick'],d['killer'],d['killer_loadout'],d['killer_effects'],'kdist',d['killer_dist'],'rep',d['rep_dist'],'star',d['star_dist'],'tile',d['tile'],'cell',d['cell'])
open('out/agg.txt','w').write('\n'.join(out));print('\n'.join(out))
