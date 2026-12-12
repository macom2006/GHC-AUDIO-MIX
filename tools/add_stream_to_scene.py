import json, copy, sys
SRC,REF,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
base=json.load(open(SRC)); ref=json.load(open(REF))['ae_data']
d=copy.deepcopy(base); ae=d['ae_data']; L=[]
log=lambda w,f,t: L.append((w,str(f),str(t)))
def num(old,new):            # keep the JSON number type the desk wrote
    return float(new) if isinstance(old,float) else (int(new) if float(new).is_integer() else float(new))
def send_on(s,lvl,mode=None):
    s['on']=True; s['lvl']=num(s['lvl'],lvl)
    if mode and 'mode' in s: s['mode']=mode
def send_off(s):
    s['on']=False; s['lvl']=num(s['lvl'],-144)

VOX ={13:0,14:0,15:0,16:0,20:2,22:0,24:0,25:0,26:0,27:0}
BAND={1:0,2:-1,3:-2,4:-1,5:-1,6:-1,7:1,8:-2,9:-6,10:-5,11:-5,12:-5,17:-6,18:-6}
BB='11'   # Bus 11 is empty and unrouted in this scene -> BC BAND (Slap on Bus 16 is left alone)
b11=ae['bus'][BB]
assert b11['name']=='' and not any(ae['ch'][str(c)]['send'][BB]['on'] and ae['ch'][str(c)]['send'][BB]['lvl']>-100 for c in range(1,41))
assert not any(b11['send'][k]['on'] for k in b11['send']) and not any(b11['main'][m]['on'] for m in '1234')

# 1. vocals: off Bus 7 direct, onto BC VOX (Bus 13)
for c,l in VOX.items():
    s7=ae['ch'][str(c)]['send']['7']; s13=ae['ch'][str(c)]['send']['13']
    log('ch%-2d %-12s'%(c,ae['ch'][str(c)]['name']),'-> Bus 7 %s'%(('%+.1f'%s7['lvl']) if s7['on'] else 'off'),'-> BC VOX %+.1f'%l)
    send_off(s7); send_on(s13,l,'POST')
# 2. band and drums: onto BC BAND (Bus 11)
for c,l in BAND.items():
    s7=ae['ch'][str(c)]['send']['7']; sb=ae['ch'][str(c)]['send'][BB]
    log('ch%-2d %-12s'%(c,ae['ch'][str(c)]['name']),'-> Bus 7 %s'%(('%+.1f'%s7['lvl']) if s7['on'] else 'off (not in the stream)'),'-> BC BAND %+.1f'%l)
    send_off(s7); send_on(sb,l,'POST'); sb['pan']=num(sb['pan'],0)
# 3. speech stays direct
for c,l in ((21,3),(23,3),(33,-6)):
    s=ae['ch'][str(c)]['send']['7']; log('ch%-2d %-12s'%(c,ae['ch'][str(c)]['name'] or '(lapel)'),'-> Bus 7 %+.1f'%s['lvl'],'-> Bus 7 %+.1f'%l); send_on(s,l,'POST')
# 4. crowd: off the direct matrix feed, into Bus 7 underneath
for c in (29,30):
    ch=ae['ch'][str(c)]; log('ch%-2d %-12s'%(c,ch['name']),'-> Matrix 5 DIRECT at %+.1f'%ch['send']['MX5']['lvl'],'-> Bus 7 -14.0, matrix send off')
    send_off(ch['send']['MX5']); ch['send']['7']=copy.deepcopy(ref['ch'][str(c)]['send']['7'])
# 5. stems and reverbs into Bus 7
b13=ae['bus']['13']
log('Bus 13','%r muted, fader %+.1f, -> Bus 7 %+.1f'%(b13['name'],b13['fdr'],b13['send']['7']['lvl']),"'BC VOX' on, fader 0, F670 on, -> Bus 7 -9.0")
b13['name']='BC VOX'; b13['mute']=False; b13['fdr']=num(b13['fdr'],0); b13['eq']=copy.deepcopy(ref['bus']['13']['eq'])
b13['dyn']=copy.deepcopy(ref['bus']['13']['dyn']); b13['send']['7']['lvl']=num(b13['send']['7']['lvl'],-9)
log('Bus 11','empty, unnamed, fader -144',"'BC BAND' fader 0, compressor off, -> Bus 7 -4.0")
b11['name']='BC BAND'; b11['fdr']=num(b11['fdr'],0); b11['dyn']['on']=False; send_on(b11['send']['7'],-4)
for b,l in ((14,-5),(15,-8)):
    s=ae['bus'][str(b)]['send']['7']; log('Bus %d %s'%(b,ae['bus'][str(b)]['name']),'-> Bus 7 %+.1f'%s['lvl'],'-> Bus 7 %+.1f'%l); s['lvl']=num(s['lvl'],l)
# 6. Bus 7 itself (insert slot left exactly as on the desk: no free FX processor)
b7=ae['bus']['7']
log('Bus 7 BROADCAST','fader %+.1f, width %s, desk EQ/comp'%(b7['fdr'],b7['wid']),'fader 0, width 100, stream EQ + 2:1 glue')
b7['fdr']=num(b7['fdr'],0); b7['wid']=num(b7['wid'],100); b7['eq']=copy.deepcopy(ref['bus']['7']['eq']); b7['dyn']=copy.deepcopy(ref['bus']['7']['dyn'])
# 7. Matrix 5: only Bus 7 feeds it, tape out, level as set at the desk for the GoStream
s=ae['main']['1']['send']['MX5']; log('Main 1 -> Matrix 5','ON %+.2f (whole house mix doubled into the stream)'%s['lvl'],'off'); send_off(s)
m=ae['mtx']['5']
log('Matrix 5 STREAM','trim %+.1f, fader %+.2f, tape ON'%(m['in']['set']['trim'],m['fdr']),'trim 0, fader -30.0, tape bypassed')
m['in']['set']['trim']=num(m['in']['set']['trim'],0); m['fdr']=num(m['fdr'],-30); m['preins']['on']=False
for k in ('1hb','1lb','5hb'): m['eq'][k]=ref['mtx']['5']['eq'][k]
# 8. the physical feed to the GoStream
o=ae['io']['out']['LCL']; log('LCL out 4 / 5','%s / %s'%(o['4']['grp'],o['5']['grp']),'Matrix 5 L / R')
o['4']={'grp':'MTX','in':9}; o['5']={'grp':'MTX','in':10}
json.dump(d,open(OUT,'w'),separators=(',',':'))

# ---------------- verification ----------------
def shape(o):
    if isinstance(o,dict): return {k:shape(v) for k,v in o.items()}
    return 'bool' if isinstance(o,bool) else ('num' if isinstance(o,(int,float)) else type(o).__name__)
def diff(x,y,p=''):
    r=[]
    if isinstance(x,dict) and isinstance(y,dict):
        for k in set(x)|set(y):
            if k not in x or k not in y: r.append((p+'/'+k,'KEY'))
            else: r+=diff(x[k],y[k],p+'/'+k)
    elif x!=y: r.append((p,(x,y)))
    return r
n=json.load(open(OUT)); N=n['ae_data']; O=base['ae_data']
print('structure:',diff(shape(base),shape(n)) or 'IDENTICAL')
for w,a,b in L: print('  %-22s %-52s -> %s'%(w,a,b))
ok=lambda c:'PASS' if c else '*** FAIL ***'
D=[p for p,_ in diff(O,N)]
print('\nvalues changed: %d'%len(D))
allowed=lambda p:(p.startswith('/ch/') and '/send/' in p and p.split('/')[4] in ('7','11','13','MX5')) or p.startswith(('/bus/7/','/bus/11/','/bus/13/','/mtx/5/','/io/out/LCL/4','/io/out/LCL/5','/main/1/send/MX5','/bus/14/send/7','/bus/15/send/7'))
print(ok(all(allowed(p) for p in D)),'every change is inside the stream path:',sorted({'/'.join(p.split('/')[1:3]) for p in D if not p.startswith('/ch/')}),'+ channel sends to 7/11/13/MX5 only')
strip=lambda ch:{k:v for k,v in ch.items() if k!='send'}
print(ok(all(strip(N['ch'][str(c)])==strip(O['ch'][str(c)]) for c in range(1,41))),'all 40 channels: fader, mute, EQ, comp, gate, filters, inserts, pan, MAIN sends identical')
print(ok(all(N['ch'][str(c)]['send'][k]==O['ch'][str(c)]['send'][k] for c in range(1,41) for k in O['ch'][str(c)]['send'] if k not in ('7','11','13','MX5'))),'every channel send to wedges (1-5), P16 buses, reverbs and other matrices identical')
print(ok(N['aux']==O['aux'] and N['fx']==O['fx'] and N['dca']==O['dca'] and N['mgrp']==O['mgrp'] and N['cfg']==O['cfg']),'AUX, all 16 FX, DCAs, mute groups, config identical')
print(ok(all(N['bus'][str(b)]==O['bus'][str(b)] for b in (1,2,3,4,5,6,8,9,10,12,16))),'buses 1-6, 8, 9, 10, 12, 16 identical (wedges, P16, Slap untouched)')
print(ok(all(N['mtx'][str(i)]==O['mtx'][str(i)] for i in (1,2,3,4,6,7,8)) and {k:v for k,v in N['main']['1'].items() if k!='send'}=={k:v for k,v in O['main']['1'].items() if k!='send'}),'PA matrices and Main 1 processing identical')
print(ok(N['io']['in']==O['io']['in'] and all(N['io']['out'][g]==O['io']['out'][g] for g in O['io']['out'] if g!='LCL')),'input patch and every other output identical')
print('\nsignal path:')
for b in ('11','13','7'):
    bs=N['bus'][b]; print('  Bus %-2s %-10s -> sends %s  mains %s'%(b,bs['name'],[(k,bs['send'][k]['lvl']) for k in bs['send'] if bs['send'][k]['on']],[x for x in '1234' if bs['main'][x]['on']] or 'none'))
feeds=[('ch%d'%c) for c in range(1,41) if N['ch'][str(c)]['send']['MX5']['on']]+[('aux%d'%i) for i in range(1,9) if N['aux'][str(i)]['send'].get('MX5',{}).get('on')]+[('bus%d'%b) for b in range(1,17) if N['bus'][str(b)]['send']['MX5']['on']]+[('main%d'%i) for i in range(1,5) if N['main'][str(i)]['send']['MX5']['on']]
print('  Matrix 5 is fed by:',feeds,' -> LCL',N['io']['out']['LCL']['4'],N['io']['out']['LCL']['5'])
print('  into Bus 7:',[('ch%d %s'%(c,N['ch'][str(c)]['name']),N['ch'][str(c)]['send']['7']['lvl']) for c in range(1,41) if N['ch'][str(c)]['send']['7']['on'] and N['ch'][str(c)]['send']['7']['lvl']>-100])
