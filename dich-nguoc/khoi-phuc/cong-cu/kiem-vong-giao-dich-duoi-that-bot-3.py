"""Continue bot3's real strategy/history loop through panels, rows and return.

generate | prepare|mql5(--build)|original|compare RUN. Native 1a68e..1fb77;
both status panel bodies run. Caller frame/terminal replies supplied, no live orders.
"""
import copy,hashlib,importlib.util,inspect,re,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
l=module('tail3_real_loop','kiem-vong-giao-dich-that-bot-3.py')
d=l.d;require,sha=l.require,l.sha;SCRIPT=l.SCRIPT.with_name('Bot3RealTradingTailCheck.mq5')
EXTRA={0x7ff6846f3b50:60,0x7ff6846b7370:61,0x7ff6846ed7c0:62,0x7ff6846edfe0:63,0x7ff6846e3c80:64}
def cases(bot=3):
    rows=[]
    for mask,prev,counter,show,tester,info,rows_ready,ok,error in [(0,900,0,0,1,0,1,1,0),(511,900,1,0,1,0,1,1,0),(511,100,0,1,1,0,1,1,0),(9,100,1,1,1,0,1,0,4202),(0,100,2147483647,1,1,0,1,1,0),(1,100,0,1,0,1,0,1,0),(1,100,0,1,1,1,255,1,0)]:
        c=copy.deepcopy(l.cases()[0]);c.update(id=len(rows),tag='continuous-loop-tail',loop_mask=mask,tail_previous=prev,tail_counter=counter,tail_rows=rows_ready,tail_times=[900,901],tail_bank=23456.75,tail_ok=ok,tail_error=error,info=info);c['active'].update(PanelShow=show,PanelTester=tester);rows.append(c)
    for position in [1,2]:
        c=copy.deepcopy(rows[2]);c.update(id=len(rows),tag='tail-existing-position',loop_mask=0,position=position,tail_counter=1);rows.append(c)
    return rows
def encode(rows,bot=3):return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(l.encode([c])[12:]+struct.pack('<qiiqqdii',c['tail_previous'],c['tail_counter'],c['tail_rows'],*c['tail_times'],c['tail_bank'],c['tail_ok'],c['tail_error']) for c in rows)
def render():
    code=l.render().replace('#property strict','#property strict\nlong TailPreviousM5,TailTimes[2];int TailBalanceCalls,TailTimeCalls,TailCalls,TailOpenCalls,TailClosedCalls,TailObjectOk,TailObjectError;uchar TailRowsReady;double TailBank;',1)
    marker='HistorySeries=FileReadInteger(file);';require(code.count(marker)==1,'TAIL_INPUT_MARKER')
    code=code.replace(marker,marker+'TailPreviousM5=FileReadLong(file);TailBalanceCalls=FileReadInteger(file);TailRowsReady=(uchar)FileReadInteger(file);TailTimes[0]=FileReadLong(file);TailTimes[1]=FileReadLong(file);TailBank=FileReadDouble(file);TailObjectOk=FileReadInteger(file);TailObjectError=FileReadInteger(file);',1)
    code=code.replace('HistoryActive=false;\n S_Context.magic','HistoryActive=false;TailTimeCalls=TailCalls=TailOpenCalls=TailClosedCalls=0;\n S_Context.magic',1)
    snapshot='''   Word((ulong)TailPreviousM5);Word((ulong)(long)TailBalanceCalls);Word((ulong)TailRowsReady);
   Word((ulong)TailTimeCalls);Word((ulong)TailCalls);Word((ulong)TailOpenCalls);Word((ulong)TailClosedCalls);
'''
    code=code.replace('   if(RecordFinal) Word((ulong)Decision);',snapshot+'   if(RecordFinal) Word((ulong)Decision);',1)
    prototypes='''datetime TailBar(const string symbol,const ENUM_TIMEFRAMES frame,const int shift);
double TailBalance(const ENUM_ACCOUNT_INFO_DOUBLE property);
string TailDouble(const double value,const int digits);
string TailInteger(const long value,const int width,const ushort fill);
bool TailObject(const long chart,const string name,const ENUM_OBJECT_PROPERTY_STRING property,const string value);
'''
    wrappers=''
    for old,new,count,file in [('Bot3UpdateOpenStatusPanelFields','TailOpen','TailOpenCalls','Bot3OpenStatusPanel.mqh'),('Bot3UpdateClosedStatusPanel','TailClosed','TailClosedCalls','Bot3ClosedStatusPanel.mqh')]:
        source=(ROOT/'bot-cua-toi-3/source/MQL5/Include/bot-cua-toi-3'/file).read_text();start=source.index('void '+old+'(');signature=source[start:source.index('\n{',start)];params=re.findall(r'\b(\w+)\s*(?=,|\))',signature)
        wrappers+=signature.replace(old,new,1)+'\n{'+count+'++;'+old+'('+','.join(params)+');}\n'
    include=prototypes+wrappers+'''#define iTime TailBar
#define AccountInfoDouble TailBalance
#define DoubleToString TailDouble
#define IntegerToString TailInteger
#define ObjectSetString TailObject
#define MQLInfoInteger MockInfo
#define Bot3UpdateOpenStatusPanelFields TailOpen
#define Bot3UpdateClosedStatusPanel TailClosed
#include "../../Include/bot-cua-toi-3/Bot3DispatchTail.mqh"
#undef Bot3UpdateOpenStatusPanelFields
#undef Bot3UpdateClosedStatusPanel
#undef MQLInfoInteger
#undef iTime
#undef AccountInfoDouble
#undef DoubleToString
#undef IntegerToString
#undef ObjectSetString
'''
    marker='#undef IsStopped\n';require(code.count(marker)==1,'TAIL_INCLUDE_MARKER');code=code.replace(marker,marker+include,1)
    start=code.index('Bot3RunSelectedStrategies(LoopFlags,LoopRetained,');end=code.index(';int final_error=',start)
    call=''';Bot3FinishDispatchFields(PanelShow,PanelTester,S_ContextInputs.base_magic,S_Inputs.symbol,VolumeState.effective_balance,
 VolumeSettings.frequency,VolumeState.mode,PanelManual,VolumeSettings.max_total_dd,VolumeSettings.strategy_risk,TailRowsReady,
 LoopTotals,LoopAverages,Volumes,Events,Settings.enabled,Settings.after_minutes,InterestSettings.enabled,InterestSettings.after_minutes,
 CpiSettings.enabled,CpiSettings.after_minutes,Selection,Execution.last_ticket,Display.wins,Display.losses,TailPreviousM5,TailBalanceCalls,PreviousBalance)'''
    code=code[:end]+call+code[end:]
    code+='''
datetime TailBar(const string symbol,const ENUM_TIMEFRAMES frame,const int shift)
{Begin();long value=TailTimes[TailTimeCalls<2?TailTimeCalls:1];TailTimeCalls++;TailCalls++;End(60,(ulong)frame,(ulong)(long)shift,(ulong)value,0,symbol);return (datetime)value;}
double TailBalance(const ENUM_ACCOUNT_INFO_DOUBLE property)
{Begin();TailCalls++;End(61,(ulong)property,Bits(TailBank));return TailBank;}
string TailDouble(const double value,const int digits)
{Begin();string result=DoubleToString(value,digits);TailCalls++;End(62,Bits(value),(ulong)(long)digits,0,0,result);return result;}
string TailInteger(const long value,const int width,const ushort fill)
{Begin();string result=IntegerToString(value,width,fill);TailCalls++;End(63,(ulong)value,(ulong)(long)width,(ulong)fill,0,result);return result;}
bool TailObject(const long chart,const string name,const ENUM_OBJECT_PROPERTY_STRING property,const string value)
{Begin();SetSdkError(TailObjectError);TailCalls++;End(64,(ulong)chart,(ulong)property,(ulong)TailObjectOk,0,name,value);return TailObjectOk!=0;}
'''
    return code.replace('bot3-real-trading-loop','bot3-real-trading-tail')
def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'))
    import unicorn as uc
    saved_hook=uc.Uc.hook_add;registered=[]
    def record(machine,kind,callback,*args,**kwargs):
        handle=saved_hook(machine,kind,callback,*args,**kwargs);registered.append((machine,handle,callback));return handle
    uc.Uc.hook_add=record
    try:o=l.original(bot,casts)
    finally:uc.Uc.hook_add=saved_hook
    removed=0;phase=None
    for machine,handle,callback in registered:
        if machine is not o.m:continue
        if callback.__name__=='finished':o.m.hook_del(handle);removed+=1
        if callback.__name__=='entry':phase=inspect.getclosurevars(callback).nonlocals['phase']
    require(removed==1 and phase is not None,'TAIL_PHASE_HOOKS')
    for lo,hi,digest in [(0x17f00,0x1fcf9,'ad9ba21d686c6f054138072d755e4851473ddc903acc6f1fc3bf7fe0cad1f714'),(0x555e0,0x557eb,'fc59720396c45e0b16c70f75c16368d51fa9e889e1e67b88fa3ce2881c571463')]:require(hashlib.sha256(bytes(o.m.mem_read(o.base+lo,hi-lo))).hexdigest()==digest,'TAIL_BODY_CHANGED')
    state=o.state;o.tail_total=o.total_open=o.total_closed=0
    o.state=lambda:state()+struct.pack('<7Q',o.value(0x75338,'q')&l.h.MASK,o.value(0x75340,'i')&l.h.MASK,o.value(0x74970,'B'),o.tail_times,o.tail_calls,o.tail_open,o.tail_closed)
    saved=['RBX','RBP','RDI','RSI','R12','R13','R14','R15']+['XMM'+str(i) for i in range(6,13)]
    def init(m,address,size,user):
        sp=m.reg_read(o.x.UC_X86_REG_RSP);o.dispatch_sp=sp
        o.dispatch_saved={n:0x12340000+i for i,n in enumerate(saved)}
        for i,n in enumerate(saved[:8]):m.mem_write(sp+0x198+8*i,struct.pack('<Q',o.dispatch_saved[n]))
        for i,n in enumerate(saved[8:]):m.mem_write(sp+0x120+16*i,o.dispatch_saved[n].to_bytes(16,'little'))
        m.mem_write(sp+0x1d8,struct.pack('<Q',0x60000000))
        m.mem_write(o.base+0x75338,struct.pack('<q',o.case['tail_previous']));m.mem_write(o.base+0x75340,struct.pack('<i',o.case['tail_counter']));m.mem_write(o.base+0x74970,bytes([o.case['tail_rows']]))
    def entered(m,address,size,user):require(o.history_return==0 and m.reg_read(o.x.UC_X86_REG_RSP)==o.dispatch_sp,'TAIL_ENTRY_FRAME');o.loop_finished=True;phase['value']='tail'
    def panel(m,address,size,user):
        if phase['value']!='tail':return
        o.panel_sp=m.reg_read(o.x.UC_X86_REG_RSP);o.panel_return=struct.unpack('<Q',m.mem_read(o.panel_sp,8))[0];require(o.base+0x1f501<=o.panel_return<=o.base+0x1fae6,'PANEL_CALLER')
        o.panel_saved={n:m.reg_read(getattr(o.x,'UC_X86_REG_'+n)) for n in saved}
        if address==o.base+0x14fa0:o.tail_open+=1
        else:o.tail_closed+=1
        phase['value']='evaluation'
    def panel_returned(m,address,size,user):
        if address!=o.panel_return:return
        require(m.reg_read(o.x.UC_X86_REG_RSP)==o.panel_sp+8 and all(m.reg_read(getattr(o.x,'UC_X86_REG_'+n))==v for n,v in o.panel_saved.items()),'PANEL_RETURN_STATE');o.panel_return=0;phase['value']='tail'
    def service(m,address,size,user):
        if phase['value']!='tail':return
        x=o.x;reg=lambda n:m.reg_read(getattr(x,'UC_X86_REG_'+n));require(reg('RCX')==0x171514ca538,'TAIL_CONTEXT')
        if address not in EXTRA:return o.call(m,address,size,user)
        api=EXTRA[address];r=o.tape;expected=r.block();actual=o.state();require(expected==actual,'TAIL_STATE '+str((o.case['id'],api,next((i for i,(a,b) in enumerate(zip(expected,actual)) if a!=b),None))))
        kind,*args=r.take('i4Q');texts=[r.text() for _ in range(4)];payload=r.block();error,=r.take('I');require(kind==api and payload==b'','TAIL_API')
        if api==60:
            require(args[:2]==[reg('R8'),reg('R9')]==[5,1] and texts==[None]*4 and o.read_text(reg('RDX')) is None,'TAIL_TIME_ARGS');require(o.tail_times<2 and args[2]==o.case['tail_times'][o.tail_times],'TAIL_TIME_VALUE');o.tail_times+=1;m.reg_write(x.UC_X86_REG_RAX,args[2])
        elif api==61:
            require(args[0]==reg('RDX')==37 and args[1]==struct.unpack('<Q',struct.pack('<d',o.case['tail_bank']))[0],'TAIL_BALANCE_ARGS');m.mem_write(o.base+0x1d6e48,struct.pack('<Q',args[1]));m.reg_write(x.UC_X86_REG_XMM0,args[1])
        elif api in [62,63]:
            want=[reg('XMM1')&l.h.MASK,reg('R8')&0xffffffff,0] if api==62 else [reg('RDX'),reg('R8')&0xffffffff,reg('R9')&65535]
            require(args[:3]==want and texts[1:]==[None]*3,'TAIL_FORMAT_ARGS');m.mem_write(o.base+0x1d6e3c,struct.pack('<IQ',0,o.string(texts[0])))
        else:
            ptr=struct.unpack('<Q',m.mem_read(reg('RSP')+40,8))[0]
            require(args[:3]==[reg('RDX'),reg('R9'),o.case['tail_ok']] and args[:2]==[0,6] and texts[:2]==[o.read_text(reg('R8')),o.read_text(ptr)] and error==o.case['tail_error'],'TAIL_OBJECT_ARGS');m.reg_write(x.UC_X86_REG_RAX,args[2])
        o.tail_calls+=1;o.api_count+=1;m.mem_write(o.base+0x1d6e10,struct.pack('<I',error))
    def final_return(m,address,size,user):require(o.panel_return==0 and phase['value']=='tail','TAIL_RETURN_PHASE');o.done=True;o.terminal=0x1fb77
    for address in set(o.sdk)|set(EXTRA)|{a for a,api in o.apis.items() if api in [100,101]}:
        if not any(lo<=address<=hi for lo,hi,_ in o.m.mem_regions()):o.m.mem_map(address&~4095,4096)
        o.m.mem_write(address,b'\xc3');o.m.hook_add(o.uc.UC_HOOK_CODE,service,begin=address,end=address)
    for off,callback in [(0x1a68e,init),(0x1f501,entered),(0x14fa0,panel),(0x16e80,panel),(0x1fb77,final_return)]:o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+off,end=o.base+off)
    o.m.hook_add(o.uc.UC_HOOK_CODE,panel_returned,begin=o.base+0x1f501,end=o.base+0x1fb77)
    run=o.run
    def joined(c,tape):
        o.tail_times=o.tail_calls=o.tail_open=o.tail_closed=o.panel_return=0
        result=run(c,tape);m,x=o.m,o.x;require(m.reg_read(x.UC_X86_REG_RIP)==0x60000000 and m.reg_read(x.UC_X86_REG_RSP)==o.dispatch_sp+0x1e0,'DISPATCH_RETURN')
        require(all(m.reg_read(getattr(x,'UC_X86_REG_'+n))==v for n,v in o.dispatch_saved.items()),'DISPATCH_SAVED_REGISTERS');o.tail_total+=o.tail_calls;o.total_open+=o.tail_open;o.total_closed+=o.tail_closed;return result
    o.run=joined;return o
def identity(bot=3):
    current=l.identity();src=ROOT/'bot-cua-toi-3/source/MQL5';current['sources_sha256']={f.relative_to(src).as_posix():sha(f) for f in d.pub.closure(SCRIPT,src)};current['helpers_sha256'][Path(__file__).relative_to(ROOT).as_posix()]=sha(Path(__file__));return current
source=l.source.replace('RealTradingLoopCheck','RealTradingTailCheck').replace('real-trading-loop','real-trading-tail')
source=source.replace('history_host_additions=o.host_additions,','history_host_additions=o.host_additions,native_tail_service_calls=o.tail_total,native_tail_open_calls=o.total_open,native_tail_closed_calls=o.total_closed,')
source=source.replace('dispatcher prefix/tail,','dispatcher prefix before 1a68e,')
exec(compile(source,__file__,'exec'),d.__dict__);d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,native_dispatcher_tail_executed=True,native_tail_panels_executed=True,dispatcher_caller_frame_supplied=True,dispatcher_return_verified=True)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
