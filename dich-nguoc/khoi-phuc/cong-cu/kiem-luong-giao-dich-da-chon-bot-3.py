"""Compare configured bot3 routing, virtual-table cleanup and continuous loop/tail.

generate | prepare|mql5(--build)|original|compare RUN. Native 19550..1fb77.
Only recognized-symbol path; dispatcher prefix/direct branch/full EA excluded.
"""
import copy,importlib.util,inspect,re,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
t=module('configured3_tail','kiem-vong-giao-dich-duoi-that-bot-3.py')
d=t.d;require,sha=t.require,t.sha;SCRIPT=t.SCRIPT.with_name('Bot3ConfiguredRealTradingCheck.mq5')
PATTERNS=['XAUUSD','xauusd','GOLD','gold','Gold','XAU','xau','XAG','xag','GC','gc']
def cases(bot=3):
    rows=t.cases()
    for c in rows:c.update(chart='XAUUSD',route_virtual=c['id']%2);c['extra']['TableGuard']=1
    for word in PATTERNS[1:]:
        c=copy.deepcopy(rows[4]);c.update(id=len(rows),chart='m.'+word+'.a',route_virtual=1,tag='configured-symbol-without-strategies');rows.append(c)
    for c in rows:c['additional_symbol']=''
    for chart,additional in [('EURUSD','EUR'),('m.XAG.a','XAG'),('m.XAG.a',None)]:
        c=copy.deepcopy(rows[4]);c.update(id=len(rows),chart=chart,additional_symbol=additional,route_virtual=1,tag='additional-symbol');rows.append(c)
    return rows
def text(value):
    if value is None:return struct.pack('<i',-1)
    raw=value.encode('utf-16-le');return struct.pack('<i',len(raw)//2)+raw
def encode(rows,bot=3):return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(t.encode([c])[12:]+struct.pack('<i',c['route_virtual'])+text(c['chart'])+text(c['additional_symbol']) for c in rows)
def render():
    code=t.render().replace('#property strict','#property strict\nstring RouteChart,RouteAdditional;uchar RouteVirtual;',1)
    code=code.replace('int OnStart()','#include "../../Include/bot-cua-toi-3/Bot3ConfiguredTickFlow.mqh"\nint OnStart()',1)
    marker='TailObjectError=FileReadInteger(file);';require(code.count(marker)==1,'ROUTE_INPUT_MARKER')
    code=code.replace(marker,marker+'RouteVirtual=(uchar)FileReadInteger(file);int route_chars=FileReadInteger(file);RouteChart="";for(int j=0;j<route_chars;j++)RouteChart+=ShortToString((ushort)FileReadInteger(file,SHORT_VALUE));int extra_chars=FileReadInteger(file);RouteAdditional=extra_chars<0 ? NULL : "";for(int j=0;j<extra_chars;j++)RouteAdditional+=ShortToString((ushort)FileReadInteger(file,SHORT_VALUE));',1)
    code=re.sub(r'\bExecution\.symbol\b','S_Inputs.symbol',code)
    start=code.index('Bot3RunSelectedStrategies(LoopFlags,LoopRetained,');end=code.index(';Bot3FinishDispatchFields(',start);args=code[start+len('Bot3RunSelectedStrategies('):end-1]
    stop=code.index(';int final_error=',end);initialization='S_Inputs.virtual_stops=RouteVirtual;\n'
    for row,ticket in [(0,21),(1,999),(499,1234)]:
        initialization+=f'PrefixState.management.table.rows[{row}][0]={ticket}.;PrefixState.management.table.rows[{row}][1]=2500.;PrefixState.management.table.rows[{row}][2]=100.;\n'
        initialization+=f'PrefixState.management.table.take_rows[{row}][0]={ticket}.;PrefixState.management.table.take_rows[{row}][1]=2700.;\n'
    code=code[:start]+initialization+'if(!Bot3RunConfiguredTickFlow(RouteChart,RouteAdditional,RouteVirtual,TailRowsReady,TailPreviousM5,TailBalanceCalls,'+args+'))return 71'+code[stop:]
    return code.replace('bot3-real-trading-tail','bot3-configured-real-trading')
def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'))
    import unicorn as uc
    saved_hook=uc.Uc.hook_add;registered=[]
    def record(machine,kind,callback,*args,**kwargs):
        handle=saved_hook(machine,kind,callback,*args,**kwargs);registered.append((machine,handle,callback));return handle
    uc.Uc.hook_add=record
    try:o=t.original(bot,casts)
    finally:uc.Uc.hook_add=saved_hook
    phase=None;moved=0
    for machine,handle,callback in registered:
        if machine is not o.m:continue
        if callback.__name__=='init':o.m.hook_del(handle);o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+0x19550,end=o.base+0x19550);moved+=1
        if callback.__name__=='entry':phase=inspect.getclosurevars(callback).nonlocals['phase']
    require(moved==1 and phase is not None,'ROUTE_FRAME_HOOK')
    for i,expected in enumerate(PATTERNS):
        address=o.base+0x5b1ac+0x20*i;n=struct.unpack('<I',o.m.mem_read(address-4,4))[0]
        require(n==len(expected) and bytes(o.m.mem_read(address,2*n)).decode('utf-16-le')==expected,'SYMBOL_LITERAL_CHANGED')
    def redirect(m,address,size,user):
        if o.route_started:return
        require(o.setup_started and phase['value']=='evaluation','LOOP_FIXTURE_NOT_READY');o.route_started=True;m.reg_write(o.x.UC_X86_REG_RIP,o.base+0x19550)
    def before_route(m,address,size,user):
        require(o.route_started,'ROUTE_NOT_STARTED');m.mem_write(o.base+0x1d6e28,struct.pack('<IQ',0,o.string(o.case['chart'])));m.mem_write(o.base+0x1d6fe0,bytes([o.case['route_virtual']]))
        m.mem_write(o.base+0x6d200,struct.pack('<IQ',0,0 if o.case['additional_symbol'] is None else o.string(o.case['additional_symbol'])))
        for row,ticket in [(0,21),(1,999),(499,1234)]:
            m.mem_write(o.base+0x6d680+row*24,struct.pack('<3d',ticket,2500.,100.));m.mem_write(o.base+0x70560+row*16,struct.pack('<2d',ticket,2700.))
        phase['value']='evaluation'
    def loop_start(m,address,size,user):
        require(o.route_started and o.read_text(o.base+0x74958)==o.case['chart'],'ROUTE_WORKING_SYMBOL')
        require(m.reg_read(o.x.UC_X86_REG_RSP)==o.dispatch_sp and m.reg_read(o.x.UC_X86_REG_RSI)==o.case['loop_hour'],'ROUTE_CALLER_CHANGED');o.route_reached_loop=True
    def cleanup(m,address,size,user):
        if not o.route_reached_loop:o.route_cleanup_calls+=1
    def direct(m,address,size,user):raise ValueError('DIRECT_EVALUATOR_OUTSIDE_CONFIGURED_COHORT')
    for off,callback in [(0x20ef0,redirect),(0x19550,before_route),(0x1a68e,loop_start),(0x20bc0,cleanup),(0x19d03,direct)]:o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+off,end=o.base+off)
    run=o.run;o.total_route_cleanup=0
    def joined(c,tape):
        o.route_started=o.route_reached_loop=False;o.route_cleanup_calls=0
        result=run(c,tape);require(o.route_reached_loop and o.route_cleanup_calls==int(c['route_virtual']!=0),'ROUTE_CLEANUP_COUNT');o.total_route_cleanup+=o.route_cleanup_calls;return result
    o.run=joined;return o
def identity(bot=3):
    current=t.identity();src=ROOT/'bot-cua-toi-3/source/MQL5';current['sources_sha256']={f.relative_to(src).as_posix():sha(f) for f in d.pub.closure(SCRIPT,src)};current['helpers_sha256'][Path(__file__).relative_to(ROOT).as_posix()]=sha(Path(__file__));return current
source=t.source.replace('RealTradingTailCheck','ConfiguredRealTradingCheck').replace('real-trading-tail','configured-real-trading')
source=source.replace('native_tail_closed_calls=o.total_closed,','native_tail_closed_calls=o.total_closed,native_route_cleanup_calls=o.total_route_cleanup,')
source=source.replace('dispatcher prefix before 1a68e,','dispatcher prefix before 19550 and unrecognized-symbol direct branch,')
exec(compile(source,__file__,'exec'),d.__dict__);d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,native_symbol_route_executed=True,native_route_cleanup_executed=True,direct_symbol_path_executed=False)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
