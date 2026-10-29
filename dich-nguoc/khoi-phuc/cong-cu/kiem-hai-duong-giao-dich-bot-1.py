"""Compare bot1 configured/direct trade routes continuously through real return.

generate | prepare|mql5(--build)|original|compare RUN. Starts at 11f3f;
initial prepared state supplied, authorization/startup/full EA excluded.
"""
import copy,importlib.util,inspect,re,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
c=module('both1_configured','kiem-luong-giao-dich-da-chon-bot-1.py')
d=c.d;require,sha=c.require,c.sha;SCRIPT=c.SCRIPT.with_name('Bot1TickTradeFlowCheck.mq5')
base_text=c.text;c.text=lambda value:struct.pack('<i',-1) if value is None else base_text(value)
SAVED=['RBX','RBP','RDI','RSI','R12','R13','R14','R15']+['XMM'+str(i) for i in range(6,13)]
def cases(bot=1):
    rows=copy.deepcopy(c.cases()[:3])
    for row in rows:row['fixture_configured']=1
    seed=c.cases()[0]
    for symbol,position in [('EURUSD',0),('XauUsd',0),('',0),(None,0),('EURUSD',1),('EURUSD',2)]:
        row=copy.deepcopy(seed);row.update(id=len(rows),tag='direct-symbol-route',chart=symbol,fixture_configured=0,loop_mask=255,position=position,tail_previous=100,tail_counter=1)
        row['active'].update(PanelShow=1,DaySwitch=0);row.update(position_magic=42,order_magic=42,second_magic=42);rows.append(row)
    return rows
def encode(rows,bot=1):return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(c.encode([row])[12:]+struct.pack('<i',row['fixture_configured']) for row in rows)
def render():
    code=c.render().replace('#property strict','#property strict\n#define _Symbol RouteChart\nint RouteConfigured;',1)
    marker='#include "../../Include/bot-cua-toi-1/Bot1ConfiguredTickFlow.mqh"';require(code.count(marker)==1,'FULL_FLOW_INCLUDE')
    code=code.replace(marker,marker+'\n#define Bot1EvaluateWithDisplay LoopEvaluate\n#include "../../Include/bot-cua-toi-1/Bot1TickTradeFlow.mqh"\n#undef Bot1EvaluateWithDisplay',1)
    marker='RouteChart+=ShortToString((ushort)FileReadInteger(file,SHORT_VALUE));';require(code.count(marker)==1,'DIRECT_CASE_INPUT')
    code=code.replace(marker,marker+'RouteConfigured=FileReadInteger(file);',1)
    code=code.replace('RouteChart="";for(int j=0;j<route_chars;','RouteChart=route_chars<0 ? NULL : "";for(int j=0;j<route_chars;',1)
    position='{ Begin();string value="XAUUSD";End(23,(ulong)property,0,0,0,value);return value; }';require(code.count(position)==1,'POSITION_FIXTURE')
    code=code.replace(position,'{ Begin();string value=RouteConfigured!=0 ? "XAUUSD" : RouteChart;End(23,(ulong)property,0,0,0,value);return value; }',1)
    require(code.count('if(LoopMask!=0)')==2,'INITIAL_FIXTURE_BRANCHES')
    code=code.replace('if(LoopMask!=0)','if(RouteConfigured!=0 && LoopMask!=0)')
    code=code.replace('if(!Bot1RunConfiguredTickFlow(', 'if(Bot1RunTickTradeFlow(',1)
    marker='LoopTotals,LoopAverages))return 71;';require(code.count(marker)==1,'FLOW_ROUTE_CHECK')
    code=code.replace(marker,'LoopTotals,LoopAverages)!=(RouteConfigured!=0))return 71;',1)
    return code.replace('bot1-configured-real-trading','bot1-tick-trade-flow')
def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'))
    import unicorn as uc
    saved_hook=uc.Uc.hook_add;registered=[]
    def record(machine,kind,callback,*args,**kwargs):
        handle=saved_hook(machine,kind,callback,*args,**kwargs);registered.append((machine,handle,callback));return handle
    uc.Uc.hook_add=record
    try:o=c.original(bot,casts)
    finally:uc.Uc.hook_add=saved_hook
    entry_callback=redirect=phase=None;removed=0
    for machine,handle,callback in registered:
        if machine is not o.m or handle not in o.m._callbacks:continue
        if callback.__name__=='entry':entry_callback=callback;phase=inspect.getclosurevars(callback).nonlocals['phase'];o.m.hook_del(handle);removed+=1
        if callback.__name__=='redirect':redirect=callback;o.m.hook_del(handle);removed+=1
        if callback.__name__=='direct':o.m.hook_del(handle);removed+=1
    require(removed==3 and entry_callback and redirect and phase is not None,'DIRECT_HOOKS')
    initialize=o.setup.initialize
    def initial(row):
        if o.case['fixture_configured']:return initialize(row)
        o.setup.index=0;o.setup.phase='idle';o.setup.prep_calls=0;o.setup.error=0
    o.setup.initialize=initial
    string=o.string;o.string=lambda value:0 if value is None else string(value)
    def entry(m,address,size,user):
        if not o.direct_branch:return entry_callback(m,address,size,user)
        require(o.setup_started and phase['value']=='evaluation' and m.reg_read(o.x.UC_X86_REG_RCX)==0,'DIRECT_CALL_ARGUMENT')
        o.loop_evaluations+=1;o.direct_calls+=1;o.case['caller_index']=0;o.saw_new_bar=False;o.display_entered=False;o.entry_decision=0;o.done=False;o.direct_epilogue=False;o.direct_destructors=0
        o.join_sp=m.reg_read(o.x.UC_X86_REG_RSP);o.join_return=struct.unpack('<Q',m.mem_read(o.join_sp,8))[0];require(o.join_return==o.base+0x12012,'DIRECT_RETURN_ADDRESS');o.join_registers={n:m.reg_read(getattr(o.x,'UC_X86_REG_'+n)) for n in SAVED}
    def direct(m,address,size,user):
        require(not o.case['fixture_configured'] and not o.route_reached_loop and o.route_cleanup_calls==0,'UNEXPECTED_DIRECT_ROUTE');o.direct_branch=True
    def epilogue(m,address,size,user):
        if o.direct_branch and o.join_return==o.base+0x12012:o.direct_epilogue=True
    def destructor(m,address,size,user):
        if o.direct_epilogue:o.direct_destructors+=1
    def returned(m,address,size,user):
        require(o.direct_branch and m.reg_read(o.x.UC_X86_REG_RSP)==o.join_sp+8 and o.direct_epilogue and o.direct_destructors==8,'DIRECT_RETURN_FRAME')
        require(all(m.reg_read(getattr(o.x,'UC_X86_REG_'+n))==v for n,v in o.join_registers.items()),'DIRECT_SAVED_REGISTERS');o.join_return=0;o.loop_returns+=1;o.direct_epilogue=False;phase['value']='setup'
    def configured(m,address,size,user):require(o.case['fixture_configured'] and not o.direct_branch,'UNEXPECTED_CONFIGURED_ROUTE')
    o.m.hook_add(o.uc.UC_HOOK_CODE,entry,begin=o.base+0x18aa0,end=o.base+0x18aa0)
    o.m.hook_add(o.uc.UC_HOOK_CODE,redirect,begin=o.base+0x18aa0,end=o.base+0x18aa0)
    for off,callback in [(0x12004,direct),(0x12012,returned),(0x12424,configured),(0x1a63a,epilogue),(0,destructor)]:o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+off,end=o.base+off)
    run=inspect.getclosurevars(o.run).nonlocals['run'];o.total_direct_calls=0
    def joined(row,tape):
        o.route_started=o.route_reached_loop=o.direct_branch=o.direct_epilogue=False;o.route_cleanup_calls=o.direct_calls=0
        result=run(row,tape);require(o.route_reached_loop==bool(row['fixture_configured']) and o.route_cleanup_calls==int(row['fixture_configured'] and row['route_virtual']!=0),'ROUTE_COUNTS')
        require(o.direct_calls==int(not row['fixture_configured']),'DIRECT_CALL_COUNT');o.total_direct_calls+=o.direct_calls;o.total_route_cleanup+=o.route_cleanup_calls;return result
    o.run=joined;return o
def identity(bot=1):
    current=c.identity();src=ROOT/'bot-cua-toi-1/source/MQL5';current['sources_sha256']={p.relative_to(src).as_posix():sha(p) for p in d.pub.closure(SCRIPT,src)};current['helpers_sha256'][Path(__file__).relative_to(ROOT).as_posix()]=sha(Path(__file__));return current
source=c.source.replace('ConfiguredRealTradingCheck','TickTradeFlowCheck').replace('configured-real-trading','tick-trade-flow')
source=source.replace('native_route_cleanup_calls=o.total_route_cleanup','native_route_cleanup_calls=o.total_route_cleanup,native_direct_evaluations=o.total_direct_calls')
source=source.replace('Dispatcher prefix before 11f3f and direct-evaluator symbols,','Dispatcher prefix before 11f3f,')
source,count=re.subn(r',limits=\[[^\n]*?\]', '',source);require(count==1,'SCOPE_LIMITS')
exec(compile(source,__file__,'exec'),d.__dict__);d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,direct_symbol_path_executed=True,initial_prepared_state_supplied=True,
    limits=['Configured routes execute the real strategy preparation, evaluation and history loop. Direct routes skip that preparation/loop and call the evaluator once with index 0, then join the real tail and return. Six direct cases cover EURUSD, mixed-case XauUsd, empty/NULL symbols and matching buy/sell positions. Initial prepared state, caller frame, price history and terminal replies are supplied before the tested region; memory is preserved thereafter. Dispatcher prefix before 11f3f, complete branch/error coverage, initialization, rendered UI and paired complete EAs remain excluded.'])
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
