"""Compare bot3 daily-loss guard through H1, both routes and real return.

generate | prepare|mql5(--build)|original|compare RUN. Native 19084..1fb77;
initial frame/state and terminal replies supplied, earlier prefix/full EA excluded.
"""
import copy,hashlib,importlib.util,inspect,json,os,re,struct,sys,textwrap,types
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
h=module('daily_join_hour','kiem-gio-hai-duong-giao-dich-bot-3.py')
daily=module('daily_join_guard','kiem-lo-ngay-bot-1-3.py')
d=h.d;require,sha=h.require,h.sha;SCRIPT=h.SCRIPT.with_name('Bot3DailyTickFlowCheck.mq5')
TEMPLATE=SCRIPT.with_name('Bot3DailyLossCheck.mq5')

def cases(bot=3):
    base=h.b.cases();rows=[]
    def add(index,expected=False,**changes):
        row=copy.deepcopy(base[index]);row.update(id=len(rows),tag='daily-loss-through-return',daily_expected_blocked=expected,previous_hour=100,hour_replies=[101,102],hour_effect=0,loop_hour=101)
        row['daily']=dict(percent=daily.bits(10.),peak=daily.bits(100.),bars=10,blocked=0,Bars=[10],Equity=[daily.bits(99.)],Balance=[daily.bits(100.)],Times=[200],select=1,total=0,deals=[],effects=[])
        row['daily'].update(changes);rows.append(row);return row
    add(1,percent=daily.bits(0.));add(3,percent=daily.bits(0.))
    add(1,True,percent=daily.bits(0.),blocked=1)
    add(1,bars=9,blocked=1,percent=daily.bits(0.),Bars=[10,12])
    for index in [8,9]:
        row=add(index,True,Equity=[daily.bits(50.)]);magic=(row['seed']+1+(1<<31))%(1<<32)-(1<<31)
        row.update(position_magic=magic,order_magic=magic,second_magic=magic,orders=1,first_type=4,second_type=5)
    add(1,Equity=[daily.bits(100.)])
    add(1,Equity=[daily.bits(90.)])
    add(1,True,Equity=[daily.bits(89.)])
    add(1,True,total=1,deals=[daily.deal(profit=-20.,commission=0.,swap=0.)])
    add(3,select=0)
    add(0,bars=9,blocked=255,percent=daily.bits(0.),Bars=[10,12])
    add(0,True,blocked=255,percent=daily.bits(0.))
    return rows

def encode(rows,bot=3):
    return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(h.encode([row])[12:]+daily.encode([row])[len(daily.friday.encode([row])):]+struct.pack('<i',row['daily_expected_blocked']) for row in rows)

def render():
    code=h.render();template=TEMPLATE.read_text(encoding='utf-8-sig')
    declarations=template[template.index('double Percent;'):template.index('bool Mutated=')]
    helpers=template[template.index('int ReplyInt('):template.index('void Begin()')]
    first=template.index('int MockBars(',template.index('void Snapshot()'))
    mocks=template[first:template.index('bool MockStopped()',first)]
    for name in ['Bars','AccountInfoDouble','HistorySelect','HistoryDealsTotal','HistoryDealGetTicket','HistoryDealGetInteger','HistoryDealGetDouble','ITime']:
        mocks=mocks.replace('Mock'+name,'Daily'+name)
    mocks=re.sub(r'End\((3[2-9]),',lambda m:'End('+str(int(m[1])+48)+',',mocks)
    prototypes='\n'.join(line+';' for line in mocks.splitlines() if re.match(r'^(int|double|bool|ulong|long|datetime) Daily',line))
    require(prototypes.count(';')==8,'DAILY_MOCKS')
    code=code.replace('#property strict','#property strict\n'+prototypes,1)
    bindings={'Bars':'DailyBars','AccountInfoDouble':'DailyAccountInfoDouble','HistorySelect':'DailyHistorySelect','HistoryDealsTotal':'DailyHistoryDealsTotal','HistoryDealGetTicket':'DailyHistoryDealGetTicket','HistoryDealGetInteger':'DailyHistoryDealGetInteger','HistoryDealGetDouble':'DailyHistoryDealGetDouble','iTime':'DailyITime'}
    include='\n'.join('#undef '+name+'\n#define '+name+' '+target for name,target in bindings.items())
    include+='\n#include "../../Include/bot-cua-toi-3/Bot3DailyLossGuard.mqh"\n'+declarations+'bool DailyActive;int DailyExpectedBlocked;\n'
    marker='#include "../../Include/bot-cua-toi-3/Bot3StrategyPresence.mqh"';require(code.count(marker)==1,'DAILY_INCLUDE');code=code.replace(marker,marker+'\n'+include,1)
    code=code.replace('RouteConfigured!=0 ? "XAUUSD" : RouteChart','RouteConfigured!=0 || DailyActive ? "XAUUSD" : RouteChart',1)
    marker='HourCalls=0;';require(code.count(marker)==1,'DAILY_INPUT')
    read=template[template.index('      NumberBits percent_bits;'):template.index('      ZeroMemory(Friday);')]
    code=code.replace(marker,marker+'\n'+read+'DailyExpectedBlocked=FileReadInteger(file);DailyActive=false;',1)
    marker='   if(RecordFinal) Word((ulong)Decision);';require(code.count(marker)==1,'DAILY_STATE')
    code=code.replace(marker,'   Word(Bits(Percent));Word((ulong)(long)Daily.bars);Word(Daily.blocked);Word(Bits(Daily.peak));\n'+marker,1)
    marker='int OnStart()';require(code.count(marker)==1,'DAILY_FLOW_INCLUDE')
    wrapper='''bool DailyGuard(const double &percent,Bot3DailyLossState &state,Bot3NfpExecution &execution)
{ DailyActive=true;bool blocked=Bot3ProcessDailyLoss(percent,state,execution);DailyActive=false;return blocked; }
#define Bot3ProcessDailyLoss DailyGuard
#include "../../Include/bot-cua-toi-3/Bot3DailyTickFlow.mqh"
#undef Bot3ProcessDailyLoss
'''
    code=code.replace(marker,wrapper+'\n'+marker,1)
    code=code.replace('if(Bot3RunHourlyTickTradeFlow(','if(Bot3RunDailyTickTradeFlow(Percent,Daily,',1)
    marker=')!=(RouteConfigured!=0))return 71;';require(code.count(marker)==1,'DAILY_ROUTE_RESULT')
    code=code.replace(marker,')!=(DailyExpectedBlocked!=0 ? -1 : (RouteConfigured!=0 ? 1 : 0)))return 71;',1)
    return code.replace('bot3-hourly-tick-flow','bot3-daily-tick-flow')+'\n'+helpers+mocks

def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'))
    import unicorn as uc
    from capstone import Cs,CS_ARCH_X86,CS_MODE_64
    saved_hook=uc.Uc.hook_add;registered=[]
    def record(machine,kind,callback,*args,**kwargs):
        handle=saved_hook(machine,kind,callback,*args,**kwargs);registered.append((machine,handle,callback));return handle
    uc.Uc.hook_add=record
    try:o=h.original(bot,casts)
    finally:uc.Uc.hook_add=saved_hook
    moved=0;start=None;phase=None;removed_hour=0
    for machine,handle,callback in registered:
        if machine is not o.m or handle not in o.m._callbacks:continue
        if callback.__name__ in ['init','before_route']:
            o.m.hook_del(handle);o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+0x19084,end=o.base+0x19084);moved+=1
        if callback.__name__=='start':start=callback;o.m.hook_del(handle)
        if callback.__name__=='entered' and 'hour' in callback.__code__.co_consts:
            phase=inspect.getclosurevars(callback).nonlocals['phase'];o.m.hook_del(handle);removed_hour+=1
    require(moved==2 and removed_hour==1 and start and phase is not None,'DAILY_JOIN_HOOKS')
    o.daily=daily.CFG[3];o.daily_host=daily.HostArithmetic();o.daily_arithmetic={};o.daily_arithmetic_count=0
    md=Cs(CS_ARCH_X86,CS_MODE_64)
    for rva,op,left,right in o.daily['arithmetic']:
        ins=next(md.disasm(bytes(o.m.mem_read(o.base+rva,15)),o.base+rva))
        require(ins.mnemonic==op+'sd' and ins.op_str==left.lower()+', '+(right.lower() if right.startswith('XMM') else 'qword ptr ['+right.lower()+']'),'DAILY_ARITHMETIC_CHANGED')
        o.daily_arithmetic[o.base+rva]=(op,left,right,ins.size)
    source=textwrap.dedent(inspect.getsource(daily.Original.arithmetic_step)).replace('self.arithmetic_count','self.daily_arithmetic_count').replace('self.arithmetic[','self.daily_arithmetic[').replace('self.host','self.daily_host')
    env=dict(daily.__dict__);exec(source,env);arithmetic=types.MethodType(env['arithmetic_step'],o)
    for address in o.daily_arithmetic:o.m.hook_add(o.uc.UC_HOOK_CODE,arithmetic,begin=address,end=address)
    daily_api={0x7ff683f20000+off:api for api,off in {32:0x7d2a30,33:0x797370,34:0x7d84f0,35:0x7d8810,36:0x7d8860,37:0x7d8940,38:0x7d3b50,39:0x7d88b0}.items()}
    source=textwrap.dedent(inspect.getsource(daily.Original.call));lo=source.index('    if api not in range');hi=source.index('    rd=self.tape',lo);source=source[:lo]+source[hi:]
    source=source.replace('self.sdk.get(address)','daily_api[address]').replace('kind==api','kind==api+48')
    for old,new in [('self.sequence','self.daily_sequence'),('self.effect','self.daily_effect'),('self.selected_deal','self.daily_selected')]:source=source.replace(old,new)
    env=dict(daily.__dict__,daily_api=daily_api);exec(source,env);daily_call=types.MethodType(env['call'],o)
    for method in ['sequence','effect']:
        source=textwrap.dedent(inspect.getsource(getattr(daily.Original,method))).replace('self.reads','self.daily_reads').replace('self.api_reads','self.daily_api_reads')
        exec(source,env);setattr(o,'daily_'+method,types.MethodType(env[method],o))
    state=o.state;o.state=lambda:state()+struct.pack('<4Q',o.value(0x1d7158,'Q'),o.value(0x75324,'i')&daily.MASK,o.value(0x75320,'B'),o.value(0x75348,'Q'))
    def redirect(m,address,size,user):
        initial=not o.route_started;start(m,address,size,user)
        if initial:m.reg_write(o.x.UC_X86_REG_RIP,o.base+0x19084)
    def entered(m,address,size,user):
        phase['value']='daily';row=o.case['daily']
        for name,kind in [('percent','Q'),('bars','i'),('blocked','B'),('peak','Q')]:m.mem_write(o.base+o.daily[name],struct.pack('<'+kind,row[name]))
        m.mem_write(o.base+0x76fb0,struct.pack('<q',o.case['previous_hour']))
        for name,value in [('RBX',0x7ff6846f3b50),('R14',0x7ff6846b7370),('R15',o.base+0x1d6e48)]:m.reg_write(getattr(o.x,'UC_X86_REG_'+name),value)
    def service(m,address,size,user):
        if phase['value']=='daily':
            if address in daily_api:daily_call(m,address,size,user)
            else:o.call(m,address,size,user)
    def hour_entered(m,address,size,user):
        require(phase['value']=='daily' and o.value(0x75320,'B')==0,'DAILY_CONTINUE');phase['value']='hour'
    def early_return(m,address,size,user):
        if phase['value']=='daily':
            require(o.value(0x75320,'B')!=0,'DAILY_EARLY_RETURN');o.daily_blocked=True;o.loop_finished=True;phase['value']='tail'
    def close_entered(m,address,size,user):
        require(phase['value']=='daily','DAILY_CLOSE_PHASE');o.daily_close_calls+=1;o.daily_close_return=o.base+0x19a1c;phase['value']='evaluation'
    def close_returned(m,address,size,user):
        if address==o.daily_close_return:
            require(m.reg_read(o.x.UC_X86_REG_RSP)==o.dispatch_sp,'DAILY_CLOSE_FRAME');o.daily_close_return=0;phase['value']='daily'
    for address in set(daily_api)|{address for address,api in o.sdk.items() if api==10}:
        if not any(lo<=address<=hi for lo,hi,_ in o.m.mem_regions()):o.m.mem_map(address&~4095,4096)
        o.m.mem_write(address,b'\xc3');o.m.hook_add(o.uc.UC_HOOK_CODE,service,begin=address,end=address)
    for off,callback in [(0x20ef0,redirect),(0x19084,entered),(0x194ef,hour_entered),(0x1fb27,early_return),(0x1938c,close_entered)]:o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+off,end=o.base+off)
    o.m.hook_add(o.uc.UC_HOOK_CODE,close_returned,begin=o.base+0x19a1c,end=o.base+0x19a1c)
    route_run=inspect.getclosurevars(o.run).nonlocals['run'];run=inspect.getclosurevars(route_run).nonlocals['run']
    o.total_daily_blocked=o.total_daily_closes=0
    def joined(row,tape):
        o.hour_calls=0;o.route_started=o.route_reached_loop=o.direct_branch=o.direct_epilogue=False;o.route_cleanup_calls=o.direct_calls=0
        o.daily_reads={};o.daily_api_reads={};o.daily_selected=-1;o.daily_blocked=False;o.daily_close_calls=o.daily_close_return=0
        result=run(row,tape);require(o.daily_blocked==row['daily_expected_blocked'] and o.daily_close_return==0,'DAILY_OUTCOME')
        allowed=not o.daily_blocked;require(o.route_reached_loop==bool(allowed and row['fixture_configured']) and o.route_cleanup_calls==int(allowed and row['fixture_configured'] and row['route_virtual']!=0),'DAILY_ROUTE_COUNTS')
        require(o.direct_calls==int(allowed and not row['fixture_configured']) and (allowed or (o.hour_calls==0 and o.tail_open==0 and o.tail_closed==0)),'DAILY_SKIPPED_WORK')
        o.total_hour_calls+=o.hour_calls;o.total_direct_calls+=o.direct_calls;o.total_route_cleanup+=o.route_cleanup_calls;o.total_daily_blocked+=int(o.daily_blocked);o.total_daily_closes+=o.daily_close_calls;return result
    o.run=joined;return o

def identity(bot=3):
    current=h.identity();src=ROOT/'bot-cua-toi-3/source/MQL5';current['sources_sha256']={p.relative_to(src).as_posix():sha(p) for p in d.pub.closure(SCRIPT,src)}
    for p in [Path(__file__),Path(daily.__file__),TEMPLATE]:current['helpers_sha256'][p.relative_to(ROOT).as_posix()]=sha(p)
    return current
source=h.source.replace('HourlyTickFlowCheck','DailyTickFlowCheck').replace('hourly-tick-flow','daily-tick-flow')
source=source.replace('o.host.close();','o.daily_host.close();o.host.close();')
source=source.replace('native_hour_reads=o.total_hour_calls','native_hour_reads=o.total_hour_calls,native_daily_blocked=o.total_daily_blocked,native_daily_close_calls=o.total_daily_closes')
source,count=re.subn(r',limits=\[[^\n]*?\]', '',source);require(count==1,'SCOPE_LIMITS')
exec(compile(source,__file__,'exec'),d.__dict__);d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,native_daily_loss_executed=True,sse_arithmetic_on_host_cpu=True,limits=['Real daily-loss section starts at 19084 with call arguments/frame and initial state supplied. Both blocked early returns and continued H1/trade routes execute native bodies through the natural dispatcher return. Account/history/time replies are supplied; no broker orders. Earlier account/time/authorization prefix, startup, exhaustive branch/error coverage, rendered UI and paired full EAs remain excluded.'])
exec(compile(inspect.getsource(h.reuse_mql5),__file__,'exec'),globals())
if __name__=='__main__':
    if len(sys.argv)==4 and sys.argv[1]=='reuse-mql5':reuse_mql5(sys.argv[2],sys.argv[3])
    elif len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
