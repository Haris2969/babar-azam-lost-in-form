import zipfile, json, collections, csv, os, statistics
from pathlib import Path

OUT=Path.home()/"workspace/your_files/babar-azam-form-analysis/data-ballbyball"
OUT.mkdir(parents=True, exist_ok=True)
AGG=Path.home()/"workspace/your_files/babar-azam-form-analysis/babar-azam-verified-aggregates.csv"
FILES=[('Test','tests_json.zip'),('ODI','odis_json.zip'),('T20I','t20s_json.zip')]
BABAR='Babar Azam'

def era(date): return 'Before 2023' if date<'2023-01-01' else '2023-2026'

deliveries=[]  # Babar batting deliveries (incl wides flagged)
innings=[]     # one per innings he came to crease
matches=[]     # matches in XI
dismissal_events=[]

for fmt,zname in FILES:
    zf=zipfile.ZipFile('/tmp/babar-cricsheet/'+zname)
    for name in sorted(zf.namelist()):
        if not name.endswith('.json'): continue
        d=json.loads(zf.read(name)); info=d['info']
        if info.get('gender')!='male' or info.get('team_type')!='international': continue
        if 'Pakistan' not in info.get('teams',[]): continue
        players=info.get('players',{}).get('Pakistan',[])
        if BABAR not in players: continue
        date=info['dates'][0]; opp=[t for t in info['teams'] if t!='Pakistan'][0]
        mid=name[:-5]
        matches.append(dict(format=fmt,match_id=mid,date=date,era=era(date),opposition=opp,venue=info.get('venue',''),city=info.get('city','')))
        for idx,inn in enumerate(d.get('innings',[])):
            if inn.get('team')!='Pakistan': continue
            # Exclude super overs in limited overs (innings 3rd/4th of match)
            if fmt in ('ODI','T20I') and idx>=2:
                # record if he batted there for caveat check
                batted=any(dl.get('batter')==BABAR or dl.get('non_striker')==BABAR for ov in inn.get('overs',[]) for dl in ov.get('deliveries',[]))
                if batted: print('SUPER OVER Babar batted (excluded):',fmt,date,opp,mid)
                continue
            # batting order by first appearance at crease
            order=[]
            for ov in inn.get('overs',[]):
                for dl in ov.get('deliveries',[]):
                    for p in (dl.get('batter'),dl.get('non_striker')):
                        if p and p not in order: order.append(p)
            came = BABAR in order
            # also player_out without appearing? (shouldn't happen)
            ball_no=0; runs=0; fours=sixes=0; dismissal=None; bowler_out=''; fielder_out=''
            inn_dels=[]
            for ov in inn.get('overs',[]):
                over_no=ov['over']+1  # 1-indexed over of innings
                for dl in ov.get('deliveries',[]):
                    extras=dl.get('extras',{})
                    is_wide='wides' in extras
                    if dl.get('batter')==BABAR:
                        if not is_wide: ball_no+=1
                        r=dl['runs']['batter']; runs+=r
                        if r==4: fours+=1
                        if r==6: sixes+=1
                        rec=dict(format=fmt,match_id=mid,date=date,era=era(date),opposition=opp,
                                 innings_idx=idx,over=over_no,batter=BABAR,bowler=dl.get('bowler',''),
                                 runs_batter=r,runs_total=dl['runs'].get('total',r),
                                 extras=';'.join(f"{k}={v}" for k,v in extras.items()),
                                 is_wide=int(is_wide),ball_faced_no=(ball_no if not is_wide else None))
                        deliveries.append(rec); inn_dels.append(rec)
                    for w in dl.get('wickets',[]):
                        if w.get('player_out')==BABAR:
                            # balls faced at dismissal: if he was batter and not wide, ball_no already incremented; if non-striker, current ball_no
                            dismissal=w.get('kind',''); bowler_out=dl.get('bowler','')
                            fielder_out='; '.join(f.get('name','') for f in w.get('fielders',[]))
                            dismissal_events.append(dict(format=fmt,match_id=mid,date=date,era=era(date),opposition=opp,
                                innings_idx=idx,over=over_no,kind=dismissal,bowler=bowler_out,fielder=fielder_out,
                                was_batter=int(dl.get('batter')==BABAR),balls_faced_at_dismissal=ball_no,score_at_dismissal=runs))
            if came:
                innings.append(dict(format=fmt,match_id=mid,date=date,era=era(date),opposition=opp,venue=info.get('venue',''),
                    innings_idx=idx,batting_position=(order.index(BABAR)+1),runs=runs,balls=ball_no,fours=fours,sixes=sixes,
                    dismissal_kind=dismissal or 'not out',dismissed=int(dismissal is not None and dismissal!='retired hurt'),
                    bowler_out=bowler_out,fielder_out=fielder_out))

print('matches',collections.Counter(m['format'] for m in matches))
print('innings',collections.Counter(i['format'] for i in innings))
print('deliveries incl wides',collections.Counter(d['format'] for d in deliveries))
print('dismissals',collections.Counter((d['format'],d['kind']) for d in dismissal_events))
print('0-ball innings',[i for i in innings if i['balls']==0])
print('retired',[d for d in dismissal_events if 'retired' in d['kind']])
for fmt in ['Test','ODI','T20I']:
    for e in ['Before 2023','2023-2026']:
        ii=[i for i in innings if i['format']==fmt and i['era']==e]
        print(fmt,e,'inn',len(ii),'runs',sum(i['runs'] for i in ii),'balls',sum(i['balls'] for i in ii),'dismissed',sum(i['dismissed'] for i in ii),'notout/retired',len(ii)-sum(i['dismissed'] for i in ii))

# save raw derived
def write_csv(path, rows, fields=None):
    if not rows: print('empty',path); return
    fields=fields or list(rows[0].keys())
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    print(path.name,len(rows))

write_csv(OUT/'babar_innings_list_cricsheet.csv', sorted(innings,key=lambda x:(x['date'],x['format'])))
write_csv(OUT/'babar_dismissals_list_cricsheet.csv', sorted(dismissal_events,key=lambda x:x['date']))
# deliveries file is large-ish but useful audit (~17k rows)
write_csv(OUT/'babar_deliveries_cricsheet.csv', deliveries)

import pickle
with open('/tmp/babar-cricsheet/derived.pkl','wb') as f: pickle.dump((matches,innings,deliveries,dismissal_events),f)
