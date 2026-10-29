"""Compare configured symbol routing, real cleanup, strategies and panels.

generate | prepare|mql5(--build)|original|compare RUN.
Starts at 11f3f after authorization/daily loss; only configured symbols here.
"""
import copy,importlib.util,inspect,re,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
p=module('configured_real_panels','kiem-vong-giao-dich-bang-that-bot-1.py')
require,sha,d=p.require,p.sha,p.d
SCRIPT=p.SCRIPT.with_name('Bot1ConfiguredRealTradingCheck.mq5')
def cases(bot=1):
    rows=p.cases()
    for c in rows:c.update(chart='XAUUSD',route_virtual=c['id']%2);c['extra']['TableGuard']=1
    for chart in ['GOLD.a','xag','gc']:
        c=copy.deepcopy(rows[4]);c.update(id=len(rows),chart=chart,tag='configured-symbol-without-strategies',route_virtual=1);rows.append(c)
    for c in rows:c['initial_confirmation']=p.t.l.q.p.chain.context(c['setup'])['entry.confirmation_frame']
    return rows
def text(value):
    raw=value.encode('utf-16-le');return struct.pack('<i',len(raw)//2)+raw
def encode(rows,bot=1):
    return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(p.encode([c])[12:]+struct.pack('<2i',c['route_virtual'],c['initial_confirmation'])+text(c['chart']) for c in rows)
def render():
    code=p.render().replace('#property strict','#property strict\nstring RouteChart;uchar RouteVirtual;int RouteConfirmation;',1)
    # Reuse the already instrumented strategy dispatcher and dispatch tail.
    code=code.replace('int OnStart()','#include "../../Include/bot-cua-toi-1/Bot1ConfiguredTickFlow.mqh"\nint OnStart()',1)
    marker='TailObjectError=FileReadInteger(file);'
    require(code.count(marker)==1,'ROUTE_INPUT_MARKER')
    code=code.replace(marker,marker+'RouteVirtual=(uchar)FileReadInteger(file);RouteConfirmation=FileReadInteger(file);int route_chars=FileReadInteger(file);RouteChart="";for(int j=0;j<route_chars;j++)RouteChart+=ShortToString((ushort)FileReadInteger(file,SHORT_VALUE));',1)
    code=re.sub(r'\bExecution\.symbol\b','S_Inputs.symbol',code)
    begin=code.index('Bot1RunEnabledStrategies(LoopFlags,');end=code.index(';Bot1FinishDispatchFields(',begin)
    args=code[begin+len('Bot1RunEnabledStrategies('):end-1]
    tail_end=code.index(';int final_error=',end)
    initialization='''S_Inputs.virtual_stops=RouteVirtual;
if(LoopMask!=0)
{
 S_Context.magic=Execution.strategy_magic;
 S_Inputs.entry.confirmation_frame=RouteConfirmation;
 Bot1ProjectPreparationToEvaluation(S_Inputs,S_Preparation,S_Context,S_ContextInputs.base_magic,Execution,Restore,LoopSettings,LevelSettings);
 Bot1ProjectEvaluationControls(S_SetupHl!=0,S_Profile,S_Context,S_Preparation,SpreadSettings,VolumeSettings,VolumeState,Prefix);
 Cached=S_Preparation.calendar;Friday.hour=S_Preparation.native_62414;ChangePercent=S_Preparation.native_62528;CurrentSpread=S_Preparation.spread;CurrentIndex=S_Preparation.strategy_index;
}
'''
    for row,ticket in [(0,21),(1,999),(499,1234)]:
        initialization+=f'PrefixState.management.table.rows[{row}][0]={ticket}.;PrefixState.management.table.rows[{row}][1]=2500.;PrefixState.management.table.rows[{row}][2]=100.;\n'
    code=code[:begin]+initialization+'if(!Bot1RunConfiguredTickFlow(RouteChart,RouteVirtual,TailRowsReady,TailPreviousM5,TailBalanceCalls,'+args+'))return 71'+code[tail_end:]
    code=code.replace('S_Inputs.symbol=S_Inputs.symbol;','')
    return code.replace('RealTradingPanelsCheck','ConfiguredRealTradingCheck').replace('bot1-real-trading-panels','bot1-configured-real-trading')
def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'))
    import unicorn as uc
    saved_hook=uc.Uc.hook_add;registered=[]
    def record(machine,kind,callback,*args,**kwargs):
        handle=saved_hook(machine,kind,callback,*args,**kwargs);registered.append((machine,handle,callback));return handle
    uc.Uc.hook_add=record
    try:o=p.original(bot,casts)
    finally:uc.Uc.hook_add=saved_hook
    moved=[];phase=None
    for machine,handle,callback in registered:
        if machine is not o.m:continue
        if callback.__name__ in ['initialize_history','init']:o.m.hook_del(handle);moved.append(callback)
        if callback.__name__=='entered' and 'phase' in inspect.getclosurevars(callback).nonlocals:phase=inspect.getclosurevars(callback).nonlocals['phase']
    require(len(moved)==2 and phase is not None,'ROUTE_INIT_HOOKS')
    for callback in moved:o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+0x11f3f,end=o.base+0x11f3f)
    def redirect(m,address,size,user):
        if o.route_started:return
        require(o.setup_started and phase['value']=='setup','ROUTE_SETUP_NOT_READY');o.route_started=True;m.reg_write(o.x.UC_X86_REG_RIP,o.base+0x11f3f)
    def before_route(m,address,size,user):
        require(o.route_started,'ROUTE_NOT_STARTED');m.mem_write(o.base+0x6a428,struct.pack('<IQ',0,o.string(o.case['chart'])))
        m.mem_write(o.base+0x6a600,bytes([o.case['route_virtual']]))
        # Same three initial rows as MQL5, before symbol routing or cleanup.
        table=0x62590
        for row,ticket in [(0,21),(1,999),(499,1234)]:m.mem_write(o.base+table+row*24,struct.pack('<3d',ticket,2500.,100.))
        phase['value']='evaluation'
    def loop_start(m,address,size,user):
        require(o.route_started and o.read_text(o.base+0x67918)==o.case['chart'],'ROUTE_WORKING_SYMBOL')
        require(m.reg_read(o.x.UC_X86_REG_RSP)==o.dispatch_sp,'ROUTE_STACK_CHANGED');phase['value']='setup';o.route_reached_loop=True
    def cleanup(m,address,size,user):
        if not o.route_reached_loop:o.route_cleanup_calls+=1
    def direct(m,address,size,user):raise ValueError('DIRECT_EVALUATOR_OUTSIDE_CONFIGURED_COHORT')
    for off,callback in [(0x18aa0,redirect),(0x11f3f,before_route),(0x12424,loop_start),(0x18790,cleanup),(0x12004,direct)]:o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+off,end=o.base+off)
    run=o.run;o.total_route_cleanup=0
    def joined(c,tape):
        o.route_started=o.route_reached_loop=False;o.route_cleanup_calls=0
        result=run(c,tape);require(o.route_reached_loop and o.route_cleanup_calls==int(c['route_virtual']!=0),'ROUTE_CLEANUP_COUNT');o.total_route_cleanup+=o.route_cleanup_calls;return result
    o.run=joined;return o
def identity(bot=1):
    current=p.identity();src=ROOT/'bot-cua-toi-1/source/MQL5'
    current['sources_sha256']={f.relative_to(src).as_posix():sha(f) for f in d.pub.closure(SCRIPT,src)}
    current['helpers_sha256'][Path(__file__).relative_to(ROOT).as_posix()]=sha(Path(__file__));return current
source=p.source.replace('RealTradingPanelsCheck','ConfiguredRealTradingCheck').replace('real-trading-panels','configured-real-trading')
source=source.replace('native_tail_closed_calls=o.total_tail_closed','native_tail_closed_calls=o.total_tail_closed,native_route_cleanup_calls=o.total_route_cleanup')
source=source.replace('Symbol routing/cleanup before 12424, ', 'Dispatcher prefix before 11f3f and direct-evaluator symbols, ')
exec(compile(source,__file__,'exec'),d.__dict__)
d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,native_symbol_route_executed=True,native_route_cleanup_executed=True,direct_symbol_path_executed=False)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
