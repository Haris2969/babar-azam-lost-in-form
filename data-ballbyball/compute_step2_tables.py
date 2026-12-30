import pickle, csv, collections
from pathlib import Path
matches,innings,deliveries,dismissals=pickle.load(open('/tmp/babar-cricsheet/derived.pkl','rb'))
OUT=Path.home()/"workspace/your_files/babar-azam-form-analysis/data-ballbyball"
AGG=list(csv.DictReader(open(Path.home()/"workspace/your_files/babar-azam-form-analysis/babar-azam-verified-aggregates.csv")))
def write(name,rows):
    with open(OUT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print('\n==',name)
    for r in rows: print(r)
def r2(x): return round(x,2) if x is not None else ''
FORMATS=['Test','ODI','T20I']; ERAS=['Before 2023','2023-2026']

# ---- official aggregates by era/format and year
off={}
for a in AGG:
    k=(a['format'],a['era']); o=off.setdefault(k,dict(matches=0,innings=0,not_outs=0,runs=0,balls=0))
    for f in o: o[f]+=int(a[f])
off_year={(a['format'],int(a['year'])):a for a in AGG}

# ---- coverage
rows=[]
for fmt in FORMATS:
    for e in ERAS+['Career']:
        mm=[m for m in matches if m['format']==fmt and (e=='Career' or m['era']==e)]
        ii=[i for i in innings if i['format']==fmt and (e=='Career' or i['era']==e)]
        if e=='Career':
            o=dict(matches=sum(off[(fmt,x)]['matches'] for x in ERAS),innings=sum(off[(fmt,x)]['innings'] for x in ERAS),
                   not_outs=sum(off[(fmt,x)]['not_outs'] for x in ERAS),runs=sum(off[(fmt,x)]['runs'] for x in ERAS),balls=sum(off[(fmt,x)]['balls'] for x in ERAS))
        else: o=off[(fmt,e)]
        runs=sum(i['runs'] for i in ii); balls=sum(i['balls'] for i in ii); dis=sum(i['dismissed'] for i in ii)
        rows.append(dict(format=fmt,era=e,cricsheet_matches_in_XI=len(mm),official_matches=o['matches'],
            matches_missing=o['matches']-len(mm),cricsheet_innings=len(ii),official_innings=o['innings'],
            innings_missing=o['innings']-len(ii),cricsheet_runs=runs,official_runs=o['runs'],runs_missing=o['runs']-runs,
            runs_coverage_pct=r2(100*runs/o['runs']),cricsheet_balls=balls,official_balls=o['balls'],balls_missing=o['balls']-balls,
            cricsheet_dismissals=dis,cricsheet_not_outs=len(ii)-dis,official_not_outs=o['not_outs'],
            cricsheet_average=r2(runs/dis) if dis else '',official_average=r2(o['runs']/(o['innings']-o['not_outs'])),
            cricsheet_strike_rate=r2(100*runs/balls),official_strike_rate=r2(100*o['runs']/o['balls'])))
write('coverage_vs_official.csv',rows)

# ---- yearly reconciliation (pinpoint gaps)
rows=[]
for fmt in FORMATS:
    for y in sorted({int(a['year']) for a in AGG if a['format']==fmt}):
        a=off_year[(fmt,y)]; mm=[m for m in matches if m['format']==fmt and int(m['date'][:4])==y]
        ii=[i for i in innings if i['format']==fmt and int(i['date'][:4])==y]
        rows.append(dict(format=fmt,year=y,cricsheet_matches=len(mm),official_matches=int(a['matches']),
            cricsheet_innings=len(ii),official_innings=int(a['innings']),cricsheet_runs=sum(i['runs'] for i in ii),
            official_runs=int(a['runs']),runs_missing=int(a['runs'])-sum(i['runs'] for i in ii),
            cricsheet_balls=sum(i['balls'] for i in ii),official_balls=int(a['balls'])))
write('yearly_reconciliation.csv',rows)

# ---- dismissal types
rows=[]
for fmt in FORMATS:
    for e in ERAS+['Career']:
        dd=[d for d in dismissals if d['format']==fmt and d['kind']!='retired hurt' and (e=='Career' or d['era']==e)]
        total=len(dd); c=collections.Counter(d['kind'] for d in dd)
        for kind in ['caught','caught and bowled','bowled','lbw','stumped','run out']:
            rows.append(dict(format=fmt,era=e,dismissal_kind=kind,count=c.get(kind,0),pct_of_dismissals=r2(100*c.get(kind,0)/total) if total else '',total_dismissals=total))
        caught_all=c.get('caught',0)+c.get('caught and bowled',0)
        rows.append(dict(format=fmt,era=e,dismissal_kind='caught (incl. caught & bowled)',count=caught_all,pct_of_dismissals=r2(100*caught_all/total),total_dismissals=total))
        bowled_lbw=c.get('bowled',0)+c.get('lbw',0)
        rows.append(dict(format=fmt,era=e,dismissal_kind='bowled+lbw',count=bowled_lbw,pct_of_dismissals=r2(100*bowled_lbw/total),total_dismissals=total))
write('dismissal_types.csv',rows)

# ---- scoring profile
rows=[]
for fmt in FORMATS:
    for e in ERAS+['Career']:
        dd=[d for d in deliveries if d['format']==fmt and not d['is_wide'] and (e=='Career' or d['era']==e)]
        balls=len(dd); runs=sum(d['runs_batter'] for d in dd)
        dots=sum(1 for d in dd if d['runs_batter']==0)
        dots_no_team=sum(1 for d in dd if d['runs_total']==0)
        singles=sum(1 for d in dd if d['runs_batter']==1); twos=sum(1 for d in dd if d['runs_batter']==2); threes=sum(1 for d in dd if d['runs_batter']==3)
        fours=sum(1 for d in dd if d['runs_batter']==4); sixes=sum(1 for d in dd if d['runs_batter']==6)
        bound_runs=4*fours+6*sixes; nonbound_runs=runs-bound_runs; nonbound_balls=balls-fours-sixes
        rows.append(dict(format=fmt,era=e,balls_faced=balls,runs=runs,strike_rate=r2(100*runs/balls),
            dot_balls_0_off_bat=dots,dot_pct=r2(100*dots/balls),dot_balls_0_team_runs=dots_no_team,dot_pct_team=r2(100*dots_no_team/balls),
            singles=singles,singles_pct_of_balls=r2(100*singles/balls),twos=twos,threes=threes,
            rotation_balls_1_2_3=singles+twos+threes,rotation_pct=r2(100*(singles+twos+threes)/balls),
            fours=fours,sixes=sixes,boundary_balls=fours+sixes,boundary_ball_pct=r2(100*(fours+sixes)/balls),
            boundary_runs=bound_runs,boundary_run_pct=r2(100*bound_runs/runs) if runs else '',
            non_boundary_runs=nonbound_runs,non_boundary_sr=r2(100*nonbound_runs/nonbound_balls) if nonbound_balls else '',
            balls_per_boundary=r2(balls/(fours+sixes)) if fours+sixes else ''))
write('scoring_profile.csv',rows)

# ---- first 10 balls + balls-faced bands
def band_stats(fmt,e,lo,hi,label):
    dd=[d for d in deliveries if d['format']==fmt and not d['is_wide'] and (e=='Career' or d['era']==e) and lo<=d['ball_faced_no']<=hi]
    dis=[d for d in dismissals if d['format']==fmt and d['kind']!='retired hurt' and (e=='Career' or d['era']==e) and lo<=d['balls_faced_at_dismissal']<=hi]
    # note: run out as non-striker with balls_faced in band counts; if 0 balls faced, in band 0
    ii=[i for i in innings if i['format']==fmt and (e=='Career' or i['era']==e)]
    balls=len(dd); runs=sum(d['runs_batter'] for d in dd)
    return dict(format=fmt,era=e,band=label,innings=len(ii),balls=balls,runs=runs,
        strike_rate=r2(100*runs/balls) if balls else '',dismissals=len(dis),
        dismissals_pct_of_innings=r2(100*len(dis)/len(ii)) if ii else '',
        balls_per_dismissal=r2(balls/len(dis)) if dis else '',runs_per_dismissal=r2(runs/len(dis)) if dis else '',
        dot_pct=r2(100*sum(1 for d in dd if d['runs_batter']==0)/balls) if balls else '',
        boundary_run_pct=r2(100*sum(d['runs_batter'] for d in dd if d['runs_batter'] in (4,6))/runs) if runs else '')
rows=[band_stats(fmt,e,1,10,'First 10 balls faced') for fmt in FORMATS for e in ERAS+['Career']]
write('first_10_balls.csv',rows)
rows=[]
for fmt in FORMATS:
    for e in ERAS:
        for lo,hi,label in [(1,10,'Balls 1-10'),(11,20,'Balls 11-20'),(21,30,'Balls 21-30'),(31,50,'Balls 31-50'),(51,100,'Balls 51-100'),(101,9999,'Balls 101+')]:
            rows.append(band_stats(fmt,e,lo,hi,label))
write('balls_faced_bands.csv',rows)

# ---- match phase by over (ODI/T20I); Test by balls-faced (labelled)
rows=[]
phase_defs={'ODI':[(1,10,'Powerplay overs 1-10'),(11,40,'Middle overs 11-40'),(41,50,'Death overs 41-50')],
            'T20I':[(1,6,'Powerplay overs 1-6'),(7,15,'Middle overs 7-15'),(16,20,'Death overs 16-20')]}
for fmt,defs in phase_defs.items():
    for e in ERAS+['Career']:
        for lo,hi,label in defs:
            dd=[d for d in deliveries if d['format']==fmt and not d['is_wide'] and (e=='Career' or d['era']==e) and lo<=d['over']<=hi]
            dis=[d for d in dismissals if d['format']==fmt and d['kind']!='retired hurt' and (e=='Career' or d['era']==e) and lo<=d['over']<=hi]
            balls=len(dd); runs=sum(d['runs_batter'] for d in dd)
            rows.append(dict(format=fmt,era=e,phase=label,balls=balls,runs=runs,strike_rate=r2(100*runs/balls) if balls else '',
                dismissals=len(dis),balls_per_dismissal=r2(balls/len(dis)) if dis else '',runs_per_dismissal=r2(runs/len(dis)) if dis else '',
                dot_pct=r2(100*sum(1 for d in dd if d['runs_batter']==0)/balls) if balls else '',
                boundary_run_pct=r2(100*sum(d['runs_batter'] for d in dd if d['runs_batter'] in (4,6))/runs) if runs else ''))
# Test: balls-faced bands as phase (he bats 3/4, innings over is misleading) - also innings-over bands for reference in separate rows
for e in ERAS+['Career']:
    for lo,hi,label in [(1,20,'Test balls faced 1-20'),(21,60,'Test balls faced 21-60'),(61,9999,'Test balls faced 61+')]:
        s=band_stats('Test',e,lo,hi,label)
        rows.append(dict(format='Test',era=e,phase=label,balls=s['balls'],runs=s['runs'],strike_rate=s['strike_rate'],
            dismissals=s['dismissals'],balls_per_dismissal=s['balls_per_dismissal'],runs_per_dismissal=s['runs_per_dismissal'],
            dot_pct=s['dot_pct'],boundary_run_pct=s['boundary_run_pct']))
write('match_phase.csv',rows)

# Test innings-over reference
rows=[]
for e in ERAS:
    for lo,hi,label in [(1,20,'Innings overs 1-20'),(21,80,'Innings overs 21-80'),(81,9999,'Innings overs 81+')]:
        dd=[d for d in deliveries if d['format']=='Test' and not d['is_wide'] and d['era']==e and lo<=d['over']<=hi]
        dis=[d for d in dismissals if d['format']=='Test' and d['kind']!='retired hurt' and d['era']==e and lo<=d['over']<=hi]
        balls=len(dd); runs=sum(d['runs_batter'] for d in dd)
        rows.append(dict(format='Test',era=e,phase=label,balls=balls,runs=runs,strike_rate=r2(100*runs/balls) if balls else '',dismissals=len(dis)))
write('test_innings_over_phase_reference.csv',rows)

# ---- score distribution
rows=[]
buckets=[(0,0,'0 (duck)'),(1,9,'1-9'),(10,29,'10-29'),(30,49,'30-49'),(50,99,'50-99'),(100,9999,'100+')]
for fmt in FORMATS:
    for e in ERAS+['Career']:
        ii=[i for i in innings if i['format']==fmt and (e=='Career' or i['era']==e)]
        for lo,hi,label in buckets:
            bb=[i for i in ii if lo<=i['runs']<=hi]
            rows.append(dict(format=fmt,era=e,score_bucket=label,count=len(bb),pct_of_innings=r2(100*len(bb)/len(ii)) if ii else '',
                not_outs_in_bucket=sum(1 for i in bb if not i['dismissed']),total_innings=len(ii)))
        under10=sum(1 for i in ii if i['runs']<10); under30=sum(1 for i in ii if i['runs']<30); fifty_plus=sum(1 for i in ii if i['runs']>=50)
        rows.append(dict(format=fmt,era=e,score_bucket='<10 (incl ducks)',count=under10,pct_of_innings=r2(100*under10/len(ii)),not_outs_in_bucket=sum(1 for i in ii if i['runs']<10 and not i['dismissed']),total_innings=len(ii)))
        rows.append(dict(format=fmt,era=e,score_bucket='<30',count=under30,pct_of_innings=r2(100*under30/len(ii)),not_outs_in_bucket=sum(1 for i in ii if i['runs']<30 and not i['dismissed']),total_innings=len(ii)))
        rows.append(dict(format=fmt,era=e,score_bucket='50+ (incl 100s)',count=fifty_plus,pct_of_innings=r2(100*fifty_plus/len(ii)),not_outs_in_bucket=sum(1 for i in ii if i['runs']>=50 and not i['dismissed']),total_innings=len(ii)))
write('score_distribution.csv',rows)

# ---- vs opposition
rows=[]
for fmt in FORMATS:
    opps=sorted({i['opposition'] for i in innings if i['format']==fmt})
    for e in ERAS+['Career']:
        for opp in opps:
            ii=[i for i in innings if i['format']==fmt and i['opposition']==opp and (e=='Career' or i['era']==e)]
            if not ii: continue
            runs=sum(i['runs'] for i in ii); balls=sum(i['balls'] for i in ii); dis=sum(i['dismissed'] for i in ii)
            rows.append(dict(format=fmt,era=e,opposition=opp,innings=len(ii),not_outs=len(ii)-dis,runs=runs,balls=balls,
                average=r2(runs/dis) if dis else 'not dismissed',strike_rate=r2(100*runs/balls) if balls else '',
                hundreds=sum(1 for i in ii if i['runs']>=100),fifties=sum(1 for i in ii if 50<=i['runs']<100),
                small_sample_flag='yes (<5 innings)' if len(ii)<5 else ''))
rows.sort(key=lambda x:(x['format'],x['era'],x['opposition']))
write('vs_opposition.csv',rows)

# ---- batting position (extra, useful context)
rows=[]
for fmt in FORMATS:
    for e in ERAS:
        ii=[i for i in innings if i['format']==fmt and i['era']==e]
        c=collections.Counter(i['batting_position'] for i in ii)
        for pos in sorted(c): rows.append(dict(format=fmt,era=e,batting_position=pos,innings=c[pos],pct=r2(100*c[pos]/len(ii))))
write('batting_position.csv',rows)
