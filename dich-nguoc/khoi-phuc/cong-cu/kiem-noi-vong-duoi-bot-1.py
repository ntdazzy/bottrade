"""Compare configured tick routing, all eight live gates and the real tail.

generate; prepare RUN; mql5 RUN --build BUILD; original RUN; compare RUN.
This checks shared-state wiring, including stale preparation/execution copies.
Strategy bodies are recorders; virtual cleanup is disabled in this cohort.
"""
import ast,copy,importlib.util,inspect,re,struct,textwrap
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    s=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
t=module('configured_tail_parent','kiem-duoi-dieu-phoi-bot-1.py')
gate=module('configured_tail_gate','kiem-vong-chien-luoc-bot-1.py')
b=t.b;require,sha=t.require,t.sha
SCRIPT=t.SCRIPT.with_name('Bot1ConfiguredTickFlowCheck.mq5')
HEADER=ROOT/'bot-cua-toi-1/source/MQL5/Include/bot-cua-toi-1/Bot1ConfiguredTickFlow.mqh'
BASE_CASES=t.cases;BASE_RENDER=t.render;BASE_IDENTITY=t.identity

def cases():
    rows=copy.deepcopy(BASE_CASES())
    for c in rows:
        c['chart']=c['values']['TradeSymbol'];c['route']=1;c['strategy_mask']=0
    for symbol in ['xauusd.a','GOLD.a','gold.a','Gold.a','XAU.a','xau.a','XAG.a','xag.a','GC.a','gc.a','EURUSD','XauUsd','']:
        c=copy.deepcopy(rows[0]);c.update(id=len(rows),tag='continuous-symbol-route',chart=symbol,route=int(symbol not in ['EURUSD','XauUsd','']),strategy_mask=0);rows.append(c)
    for mask in range(256):
        c=copy.deepcopy(rows[0]);c.update(id=len(rows),tag='all-strategy-masks',chart=c['values']['TradeSymbol'],route=1,strategy_mask=mask)
        if mask in [1,0x55,0xaa,0xff]:c['values'].update(Show=1,Tester=1,BalanceCalls=1)
        rows.append(c)
    return rows

def encode(rows):
    raw=bytearray(struct.pack('<3i',b.MAGIC,1,len(rows)))
    for c in rows:raw+=t.encode([c])[12:]+struct.pack('<I',c['strategy_mask'])+b.boot.text(c['chart'])
    return bytes(raw)

def parameters():
    code=HEADER.read_text(encoding='utf-8-sig');start=code.index('bool Bot1RunConfiguredTickFlow(')
    signature=code[start:code.index('\n{',start)];out=[]
    for item in signature[signature.index('(')+1:signature.rindex(')')].split(','):
        match=re.fullmatch(r'\s*(?:const\s+)?(\w+)\s*&?\s*(\w+)(\[\])?\s*',item);require(match is not None,'FLOW_PARAMETER '+item);out.append(match.groups())
    return out

def render():
    code=BASE_RENDER()
    code=code.replace('#property strict','#property strict\n#include "../../Include/bot-cua-toi-1/Bot1TickSymbolRouting.mqh"\n#include "../../Include/bot-cua-toi-1/Bot1StrategyCycle.mqh"\n#include "../../Include/bot-cua-toi-1/Bot1StrategySelection.mqh"',1)
    bindings=dict(chart_symbol='chart',virtual_flag='zero_flag',rows_ready='P.rows_ready',previous_m5='PreviousM5',balance_calls='BalanceCalls',
      use_hl='false',events='Events',cached_calendar='Calendar',selection='Selection',current_index='Index',bar_times='BarTimes',
      panel_show='Show',panel_tester='Tester',panel_mode='P.mode',panel_trade_risk='P.trade_risk',panel_balance_step='P.balance_step',
      previous_balance='CachedBalance',hour_changed='false')
    declarations=[]
    for typ,name,array in parameters():
        if name in bindings:continue
        bindings[name]='Join_'+name
        declarations.append(typ+' '+bindings[name]+('[300]' if array and 'history' in name else '[8]' if array else '')+';')
    # The old fixture fields now load directly into the actual shared objects.
    replacements={'TradeSymbol':'Join_inputs.symbol','Seed':'Join_context_inputs.base_magic','Balance':'Join_volume_state.effective_balance',
      'LastTicket':'Join_execution.last_ticket','Wins':'Join_display.wins','Losses':'Join_display.losses',
      'Windows.nfp_enabled':'Join_nfp_settings.enabled','Windows.nfp_after':'Join_nfp_settings.after_minutes',
      'Windows.interest_enabled':'Join_interest_settings.enabled','Windows.interest_after':'Join_interest_settings.after_minutes',
      'Windows.cpi_enabled':'Join_cpi_settings.enabled','Windows.cpi_after':'Join_cpi_settings.after_minutes',
      'P.strategy_risk':'Join_volume_settings.strategy_risk','P.closed':'Join_strategy_totals','P.per_trade':'Join_strategy_average','P.lots':'Join_volumes'}
    code=code.replace('double StartLots,Balance,Wins,Losses;','double StartLots;').replace('int LastHour,Magic,Seed;','int LastHour,Magic;')
    code=code.replace('string TradeComment,TradeSymbol;ulong LastTicket;','string TradeComment;')
    for old,new in replacements.items():code=re.sub(r'\b'+re.escape(old)+r'\b',new,code)
    marker='Bot1PanelCreationState P;'
    code=code.replace(marker,'\n'.join(declarations)+'\n'+marker,1)
    marker='LogicalError=0;ArrayInitialize(Counts,0);'
    require(code.count(marker)==1,'CASE_START_MARKER')
    code=code.replace(marker,'LogicalError=0;int strategy_mask=FileReadInteger(file);string chart=ReadText(file);uchar zero_flag=0;ZeroMemory(Join_settings);\n'
      'Join_inputs.symbol="stale working symbol";Join_execution.symbol="stale execution symbol";Join_execution.magic_base=-123456;\n'
      'Join_volume_state.mode=-77;Join_volume_settings.manual_risk=-88.5;Join_volume_state.balance_step=-99;\nArrayInitialize(Counts,0);')
    start=code.index('Bot1FinishDispatch(Show,Tester,');end=code.index('Result=0;',start)+len('Result=0;')
    call='Result=(int)Bot1RunConfiguredTickFlow('+','.join(bindings[name] for _,name,_ in parameters())+');'
    code=code[:start]+call+'Result=(Result?1:0)+2*ProbeCalls;'+code[end:]
    code=code.replace('Counts[28]','Counts[29]')
    cycle=(ROOT/'bot-cua-toi-1/source/MQL5/Include/bot-cua-toi-1/Bot1StrategyCycle.mqh').read_text(encoding='utf-8-sig')
    begin=cycle.index('Bot1EntryLevelDecision Bot1SetupEvaluateAndUpdateStatistics(')
    signature=cycle[begin:cycle.index('\n{',begin)].replace('Bot1SetupEvaluateAndUpdateStatistics','FlowStrategyProbe',1)
    probe=signature+'\n{\n   Begin();End(28,index,0,0,NULL);ProbeCalls++;\n   strategy_totals[index]=100.0+(double)index;strategy_average[index]=(double)index+0.125;volumes[index]=(double)index+0.015;\n   volume_state.effective_balance=1000.0+(double)index;previous_balance=2000.0+(double)index;display.wins=(double)index+0.5;display.losses=(double)index+0.25;execution.last_ticket=(ulong)(900+index);current_index=index;\n   inputs.symbol=\"XAUUSD.stage\"+IntegerToString((long)index,0,32);return BOT1_LEVEL_STOP;\n}\n'
    mask_set=''.join(f'Join_settings.run_strategy_{c}=((strategy_mask & {1<<i})!=0);' for i,c in enumerate('abcdefgh'))
    injection='''bool FlowRouteSymbol(const string &chart,string &working)
{bool result=Bot1PrepareTickSymbol(chart,working);LogicalError=GetLastError();return result;}
int ProbeCalls;
PROBE
#define Bot1SetupEvaluateAndUpdateStatistics FlowStrategyProbe
#define Bot1PrepareTickSymbol FlowRouteSymbol
#include "../../Include/bot-cua-toi-1/Bot1ConfiguredTickFlow.mqh"
#undef Bot1PrepareTickSymbol
#undef Bot1SetupEvaluateAndUpdateStatistics
int OnStart()'''.replace('PROBE',probe)
    code=code.replace('int OnStart()',injection,1)
    code=code.replace('ArrayInitialize(Counts,0);Selected=-1;', 'ArrayInitialize(Counts,0);Selected=-1;ProbeCalls=0;'+mask_set)
    return code.replace('bot1-dispatch-tail','bot1-configured-tail')

def generate():
    code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
    if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
    print(SCRIPT)

class Native(t.Native):
    def __init__(self):
        super().__init__()
        self.m.hook_add(self.uc.UC_HOOK_CODE,self.direct,begin=self.base+0x12004,end=self.base+0x12004)
        self.m.hook_add(self.uc.UC_HOOK_CODE,self.configured,begin=self.base+0x12409,end=self.base+0x12409)
        for off in gate.PROFILE:self.m.hook_add(self.uc.UC_HOOK_CODE,self.strategy,begin=self.base+off,end=self.base+off)
    def direct(self,m,address,size,user):self.route=0;m.emu_stop()
    def configured(self,m,address,size,user):self.route=1
    def strategy(self,m,address,size,user):
        index=gate.PROFILE.index(address-self.base);mask=self.case['strategy_mask']
        require(mask&(1<<index),'UNEXPECTED_STRATEGY_CALL')
        r=self.tape;expected=r.block();actual=self.state();require(expected==actual,'STATE_BEFORE_STRATEGY '+str((self.case['id'],index)))
        kind,*args=r.take('i3Q');value=r.text();error,=r.take('I')
        require(kind==28 and args==[index,0,0] and value is None and error==struct.unpack('<I',m.mem_read(self.base+0x6a410,4))[0],'STRATEGY_TAPE')
        self.strategy_calls.append(index)
        m.mem_write(self.base+0x69f80+8*index,struct.pack('<d',100.0+index));m.mem_write(self.base+0x67ad0+8*index,struct.pack('<d',index+0.125));m.mem_write(self.base+0x66a80+8*index,struct.pack('<d',index+0.015))
        m.mem_write(self.base+0x6a320,struct.pack('<d',1000.0+index));m.mem_write(self.base+0x67480,struct.pack('<d',2000.0+index));m.mem_write(self.base+0x67900,struct.pack('<d',index+0.5));m.mem_write(self.base+0x67908,struct.pack('<d',index+0.25))
        m.mem_write(self.base+0x677f8,struct.pack('<Q',900+index));m.mem_write(self.base+0x678f4,struct.pack('<I',index));self.put_text(0x67918,'XAUUSD.stage'+str(index))
        m.reg_write(self.x.UC_X86_REG_RIP,self.base+gate.NEXT[index])

source=textwrap.dedent(inspect.getsource(t.BASE_NATIVE.run))
source=source.replace('list(range(1,9))+[20,21,22]','list(range(1,9))+[20,21,22,23,24,25,26,27,28]').replace('sp+0xe8','sp+0x138').replace('self.base+0x4e77','self.base+0x11f3f')
begin=source.index("    for n,v in [('RSP',sp)");end=source.index('\n',begin)
source=source[:begin]+"    for n,v in [('RSP',sp),('R14',0x7ff6846f3b50),('RBP',self.base+0x5c0)]:m.reg_write(getattr(x,'UC_X86_REG_'+n),v)"+source[end:]
marker="m.reg_write(x.UC_X86_REG_EFLAGS,0x202);"
require(source.count(marker)==1,'NATIVE_START_MARKER')
source=source.replace(marker,"self.route=-1;self.strategy_calls=[]\n    self.put_text(0x6a428,c['chart']);self.put_text(0x67918,'stale working symbol')\n    m.mem_write(self.base+0x6a600,b'\\0')\n    for i in range(8):m.mem_write(self.base+0x6a580+8*i,bytes([(c['strategy_mask']>>i)&1]))\n    "+marker)
source=source.replace("m.reg_read(x.UC_X86_REG_RIP)==0x60000000 and self.tape.pos==len(tape)","self.route==c['route'] and m.reg_read(x.UC_X86_REG_RIP)==(0x60000000 if self.route else self.base+0x12004) and self.tape.pos==len(tape)")
source=source.replace("struct.pack('<Q',m.reg_read(x.UC_X86_REG_RAX))","struct.pack('<Q',self.route+2*len(self.strategy_calls))")
exec(compile(source,__file__,'exec'),b.__dict__);Native.run=b.run

def identity():
    current=BASE_IDENTITY();src=ROOT/'bot-cua-toi-1/source/MQL5'
    current['sources_sha256']={p.relative_to(src).as_posix():sha(p) for p in b.pub.closure(SCRIPT,src)}
    for path in [Path(__file__),Path(t.__file__),Path(gate.__file__),HEADER]:current['helpers_sha256'][path.relative_to(ROOT).as_posix()]=sha(path)
    return current

runner=(ROOT/'cong-cu/kiem-duoi-khoi-dong-bot-1.py').read_text(encoding='utf-8-sig')
for name in ['execute','main']:
    node=next(node for node in ast.parse(runner).body if isinstance(node,ast.FunctionDef) and node.name==name)
    source=ast.get_source_segment(runner,node).replace('Bot1StartupTailCheck','Bot1ConfiguredTickFlowCheck').replace('bot1-startup-tail','bot1-configured-tail').replace('startup-tail-','configured-tail-')
    source=source.replace('Tail only. Initial temporary strings empty and allocation successful. Three panel children recorded with supplied changes; their bodies have separate evidence. Not full initialization or EA.', 'Routing, native strategy gates and tail run continuously. Strategy bodies are recorders with supplied state changes; virtual cleanup is disabled. Open/closed panel bodies recorded; row setter and formatting run. Initial temporary strings empty, time register and successful allocation supplied. Not a full dispatcher or EA.')
    source=source.replace('raw=bytearray(head);calls=0','raw=bytearray(head);calls=0;strategy_calls=0')
    source=source.replace('raw+=struct.pack(\'<2i\',c[\'id\'],len(v))+v;calls+=o.calls','raw+=struct.pack(\'<2i\',c[\'id\'],len(v))+v;calls+=o.calls;strategy_calls+=len(o.strategy_calls)')
    source=source.replace('sdk_calls=calls,**SCOPE','sdk_calls=calls,strategy_recorder_calls=strategy_calls,**SCOPE')
    exec(compile(source,__file__,'exec'),b.__dict__)
b.cases=cases;b.encode=encode;b.render=render;b.generate=generate;b.Native=Native;b.identity=identity
b.SCOPE=dict(b.SCOPE,native_routing_to_tail_continuous=True,all_strategy_masks=True,strategy_calls_replaced_by_recorder=True,virtual_cleanup_disabled=True,stale_execution_and_preparation_copies=True)
if __name__=='__main__':b.main()
