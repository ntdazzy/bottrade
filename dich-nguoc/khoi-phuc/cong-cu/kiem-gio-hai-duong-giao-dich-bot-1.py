"""Compare the real bot1 H1 gate through both trade routes, panels and return.

generate | prepare|mql5(--build)|original|compare RUN. Native 11ed7..16da0.
Initial state/time replies supplied; startup and earlier dispatcher remain separate.
"""
import copy,hashlib,importlib.util,inspect,json,os,re,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
b=module('hour1_both_routes','kiem-hai-duong-giao-dich-bot-1.py')
d=b.d;require,sha=b.require,b.sha;SCRIPT=b.SCRIPT.with_name('Bot1HourlyTickFlowCheck.mq5')
def cases(bot=1):
    rows=[];base=b.cases()
    for index,previous,first,second,effect in [(1,100,101,102,0),(1,100,100,999,0),(1,100,101,100,1),(0,100,101,100,1),(3,100,101,102,0),(5,0,0,1,0),(6,100,101,100,0),(7,100,101,101,1),(8,100,100,999,0)]:
        row=copy.deepcopy(base[index]);row.update(id=len(rows),tag='hour-before-routing',previous_hour=previous,hour_replies=[first,second],hour_effect=effect,loop_hour=first);rows.append(row)
    return rows
def encode(rows,bot=1):return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(b.encode([row])[12:]+struct.pack('<3qi',row['previous_hour'],*row['hour_replies'],row['hour_effect']) for row in rows)
def render():
    code=b.render().replace('#property strict','#property strict\nlong PreviousHour,HourReplies[2];int HourCalls,HourEffect;\ndatetime HourBar(const string symbol,const ENUM_TIMEFRAMES frame,const int shift);\n#define iTime HourBar\n#include "../../Include/bot-cua-toi-1/Bot1StrategyHour.mqh"\n#undef iTime',1)
    marker='#include "../../Include/bot-cua-toi-1/Bot1TickTradeFlow.mqh"';require(code.count(marker)==1,'HOURLY_INCLUDE')
    code=code.replace(marker,marker+'\n#define iTime HourBar\n#include "../../Include/bot-cua-toi-1/Bot1HourlyTickFlow.mqh"\n#undef iTime',1)
    marker='RouteConfigured=FileReadInteger(file);';require(code.count(marker)==1,'HOUR_INPUT')
    code=code.replace(marker,marker+'PreviousHour=FileReadLong(file);HourReplies[0]=FileReadLong(file);HourReplies[1]=FileReadLong(file);HourEffect=FileReadInteger(file);HourCalls=0;',1)
    code=code.replace('if(Bot1RunTickTradeFlow(', 'if(Bot1RunHourlyTickTradeFlow(',1)
    marker='Display,LoopHour!=0,LoopClosed';require(code.count(marker)==1,'HOUR_CALL_ARGUMENT')
    code=code.replace(marker,'Display,PreviousHour,LoopClosed',1)
    code=code.replace('   if(RecordFinal) Word((ulong)Decision);','   Word((ulong)PreviousHour);Word((ulong)HourCalls);\n   if(RecordFinal) Word((ulong)Decision);',1)
    code+='''
datetime HourBar(const string symbol,const ENUM_TIMEFRAMES frame,const int shift)
{
   Begin();long value=HourReplies[HourCalls<2?HourCalls:1];HourCalls++;
   End(70,(ulong)frame,(ulong)(long)shift,(ulong)value,0,symbol);
   if(HourEffect!=0 && HourCalls==1) S_Inputs.symbol="hour-mutated-symbol";
   return (datetime)value;
}
'''
    return code.replace('bot1-tick-trade-flow','bot1-hourly-tick-flow')
def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'))
    import unicorn as uc
    saved_hook=uc.Uc.hook_add;registered=[]
    def record(machine,kind,callback,*args,**kwargs):
        handle=saved_hook(machine,kind,callback,*args,**kwargs);registered.append((machine,handle,callback));return handle
    uc.Uc.hook_add=record
    try:o=b.original(bot,casts)
    finally:uc.Uc.hook_add=saved_hook
    phase=None;redirect=None;moved=0
    for machine,handle,callback in registered:
        if machine is not o.m or handle not in o.m._callbacks:continue
        if callback.__name__ in ['initialize_history','init','before_route']:
            o.m.hook_del(handle);o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+0x11ed7,end=o.base+0x11ed7);moved+=1
        if callback.__name__=='redirect':redirect=callback;o.m.hook_del(handle)
        if callback.__name__=='entry' and 'phase' in inspect.getclosurevars(callback).nonlocals:phase=inspect.getclosurevars(callback).nonlocals['phase']
    require(moved==3 and redirect is not None and phase is not None,'HOUR_HOOKS')
    require(hashlib.sha256(bytes(o.m.mem_read(o.base+0x11ed7,0x11f3f-0x11ed7))).hexdigest()=='769021e18d144e134564d119355735105b4605f47be1dc167aa391621b334c12','HOUR_BODY_CHANGED')
    state=o.state;o.state=lambda:state()+struct.pack('<2Q',o.value(0x69f78,'Q'),o.hour_calls);o.total_hour_calls=0
    def start(m,address,size,user):
        initial=not o.route_started;redirect(m,address,size,user)
        if initial:m.reg_write(o.x.UC_X86_REG_RIP,o.base+0x11ed7)
    def entered(m,address,size,user):
        phase['value']='hour';m.mem_write(o.base+0x69f78,struct.pack('<q',o.case['previous_hour']))
    def hour_service(m,address,size,user):
        if phase['value']!='hour':return
        x=o.x;r=o.tape;expected=r.block();actual=o.state();require(expected==actual,'HOUR_STATE '+str((o.case['id'],next((i for i,(a,b) in enumerate(zip(expected,actual)) if a!=b),None))))
        kind,*args=r.take('i4Q');texts=[r.text() for _ in range(4)];payload=r.block();error,=r.take('I')
        require(kind==70 and payload==b'' and m.reg_read(x.UC_X86_REG_RCX)==0x23e575eae78 and m.reg_read(x.UC_X86_REG_RDX)==o.base+0x67918,'HOUR_CONTEXT')
        require(args[:2]==[m.reg_read(x.UC_X86_REG_R8),m.reg_read(x.UC_X86_REG_R9)]==[0x4001,1] and texts==[o.read_text(o.base+0x67918),None,None,None],'HOUR_ARGUMENTS')
        require(o.hour_calls<2 and args[2]==(o.case['hour_replies'][o.hour_calls]&((1<<64)-1)),'HOUR_REPLY');o.hour_calls+=1
        if o.case['hour_effect'] and o.hour_calls==1:m.mem_write(o.base+0x67918,struct.pack('<IQ',0,o.string('hour-mutated-symbol')))
        m.reg_write(x.UC_X86_REG_RAX,args[2]);m.mem_write(o.base+0x6a410,struct.pack('<I',error));o.api_count+=1
    def completed(m,address,size,user):
        changed=o.case['previous_hour']!=o.case['hour_replies'][0]
        require(o.hour_calls==(2 if changed else 1),'HOUR_CALL_COUNT')
        require(m.reg_read(o.x.UC_X86_REG_RDI)==o.case['previous_hour'] and m.reg_read(o.x.UC_X86_REG_RSI)==o.case['hour_replies'][0],'HOUR_CALLER_STATE')
        phase['value']='evaluation'
    o.m.hook_add(o.uc.UC_HOOK_CODE,start,begin=o.base+0x18aa0,end=o.base+0x18aa0)
    o.m.hook_add(o.uc.UC_HOOK_CODE,entered,begin=o.base+0x11ed7,end=o.base+0x11ed7)
    o.m.hook_add(o.uc.UC_HOOK_CODE,hour_service,begin=0x7ff6846f3b50,end=0x7ff6846f3b50)
    o.m.hook_add(o.uc.UC_HOOK_CODE,completed,begin=o.base+0x11f3f,end=o.base+0x11f3f)
    run=o.run
    def joined(row,tape):
        o.hour_calls=0;result=run(row,tape);o.total_hour_calls+=o.hour_calls;return result
    o.run=joined;return o
def identity(bot=1):
    current=b.identity();src=ROOT/'bot-cua-toi-1/source/MQL5';current['sources_sha256']={p.relative_to(src).as_posix():sha(p) for p in d.pub.closure(SCRIPT,src)};current['helpers_sha256'][Path(__file__).relative_to(ROOT).as_posix()]=sha(Path(__file__));return current
source=b.source.replace('TickTradeFlowCheck','HourlyTickFlowCheck').replace('tick-trade-flow','hourly-tick-flow')
source=source.replace('native_direct_evaluations=o.total_direct_calls','native_direct_evaluations=o.total_direct_calls,native_hour_reads=o.total_hour_calls')
source=source.replace('dispatcher prefix before 11f3f,','dispatcher prefix before 11ed7,')
exec(compile(source,__file__,'exec'),d.__dict__);d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,real_hour_gate_executed=True,hour_reply_and_symbol_mutation_supplied=True,limits=['Real H1 gate before both trade routes, real strategy loop on configured symbols, panels and natural return. Nine cases compare equal/changed first reads, a second read returning the previous value, working-symbol changes between reads, empty/NULL symbols and buy/sell positions. Initial prepared state, caller frame, time/price data and terminal replies are supplied; memory is preserved after the tested entry. Dispatcher prefix before 11ed7, initialization, complete branch/error coverage, rendered UI and paired complete EAs remain excluded.'])
def reuse_mql5(run,reference):
    require(run!=reference and all(re.fullmatch('[a-z0-9-]{1,48}',v) for v in [run,reference]),'BAD_REUSE_RUN')
    home=ROOT/'bot-cua-toi-1';base=home/'bang-chung/kiem-quan-ly-vi-the';folder=base/run;old=base/reference;current=identity()
    read=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
    baseline=read(folder/'baseline.json');prior=read(old/'mql5-run.json');require(all(baseline[k]==v for k,v in current.items()),'REUSE_TARGET_CHANGED')
    require(prior['sources_sha256']==current['sources_sha256'],'REUSE_SOURCE_CHANGED')
    require((folder/'cases.bin').read_bytes()==(old/'cases.bin').read_bytes()==encode(cases()),'REUSE_CASES_CHANGED')
    receipt=home/'bang-chung/bien-dich'/prior['build']/'bien-nhan.json';build=read(receipt)
    require(sha(receipt)==prior['build_receipt_sha256'] and build['errors']==build['warnings']==0,'REUSE_BUILD_CHANGED')
    require(build['target']==SCRIPT.relative_to(home/'source/MQL5').as_posix() and all(build['sources_sha256'][n]==v for n,v in current['sources_sha256'].items()),'REUSE_BUILD_SOURCE_CHANGED')
    require(sha(receipt.parent/Path(build['target']).with_suffix('.ex5').name)==build['binary_sha256'],'REUSE_BINARY_CHANGED')
    for name,key in [('mql5-results.bin','result_sha256'),('sdk-tape.bin','sdk_tape_sha256'),('cast-values.bin','casts_sha256')]:require(sha(old/name)==prior[key],'REUSE_OUTPUT_CHANGED')
    require((old/'script-status.bin').read_bytes()==struct.pack('<2i',0,len(cases())),'REUSE_SCRIPT_FAILED')
    for name in ['mql5-results.bin','sdk-tape.bin','cast-values.bin','script-status.bin']:os.link(old/name,folder/name)
    report=dict(current,cases=len(cases()),build=prior['build'],build_receipt_sha256=prior['build_receipt_sha256'],result_sha256=prior['result_sha256'],sdk_tape_sha256=prior['sdk_tape_sha256'],casts_sha256=prior['casts_sha256'],mql5_reused_from=reference,reference_run_sha256=sha(old/'mql5-run.json'),**d.SCOPE)
    with (folder/'mql5-run.json').open('x',encoding='utf-8') as stream:json.dump(report,stream,indent=2)
    print(json.dumps(dict(cases=len(cases()),mql5_reused_from=reference)))
if __name__=='__main__':
    if len(sys.argv)==4 and sys.argv[1]=='reuse-mql5':reuse_mql5(sys.argv[2],sys.argv[3])
    elif len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
