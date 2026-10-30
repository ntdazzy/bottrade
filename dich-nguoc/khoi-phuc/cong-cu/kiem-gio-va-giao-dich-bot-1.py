"""Compare bot1 time selection through daily-loss, trading, panels and return.

generate | prepare|mql5(--build)|original|compare RUN. Native1128e..16da0.
Both trace channels share one native machine and heap; no reseed at the join.
"""
import copy,importlib.util,inspect,json,os,re,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
day=module('timed_trade_daily','kiem-lo-ngay-toan-luong-bot-1.py')
ctrl=module('timed_trade_clock','kiem-chon-gio-bot-1.py')
d=day.d;require,sha=day.require,day.sha;SCRIPT=day.SCRIPT.with_name('Bot1TimedTickFlowCheck.mq5')

def cases(bot=1):
    rows=copy.deepcopy(day.cases())
    for now,flags in [(ctrl.stamp(2026,7,15),(0,0,0)),(ctrl.stamp(2026,3,20),(1,1,1))]:
        row=copy.deepcopy(rows[0]);row.update(id=len(rows),current=now,server=now,utc_reference=now+3600,tag='clock-season-before-trading',clock_flags=flags);rows.append(row)
    for row in rows:
        index=row['id'];auto=int(index not in [0,4,5,8,11]);flags=row.get('clock_flags',(0,0,1) if index in [6,7,10] else (1,1,1));detected=999 if index in [7,10] else -1
        if index==10:row['info']=1
        first,again=(-1,200) if index==2 else (-1,-1) if index in [3,12] else (404,200) if index==9 else (200,200)
        row['clock']=dict(id=index,body=('<input name="serverTimeStamp" value="'+str(row['utc_reference'])+'" />').encode().hex(),now=[row['current']]*3,http=first,again=again,error=65537 if first==-1 else 0,mode=0,hours=(0,0),initial=65553 if index%2 else 0,
            state=[auto,-1,-1,*flags,-77,detected,row['utc_reference']],tester=row['info'],gmt=row['utc_reference'])
    return rows
def encode(rows,bot=1):return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(day.encode([r])[12:]+ctrl.encode([r['clock']])[12:] for r in rows)

NAMES=['MAGIC','SourceFile','FixtureFile','ResultFile','CaseId','HttpCode','HttpError','DateMode','Hour0','Hour1','InitialError','NowValues','NowIndex','TimeStructCalls','ApiCount','Fault','Body','BodyLength','TesterReply','AgainCode','HttpIndex','GmtReply','WriteText','BeginApi','EndApi','EndDateApi','MockWebRequest','MockCharArrayToString','MockStringToInteger','MockTimeCurrent','MockTimeToStruct','MockPrint','MockMessageBox','ControllerParse','ControllerGMT','ControllerInfo','ControllerSleep','ControllerMod','ControllerConcat','ControllerBits','ControllerWord','WriteClockState']
def clock_names(code):
    import re
    for name in NAMES:code=re.sub(r'\b'+name+r'\b','Clock_'+name,code)
    return code
def render():
    code=day.render();clock_code=clock_names(ctrl.render());prefix=clock_code[:clock_code.index('int OnStart()')].replace('#property strict','').replace('input string CheckRun="";','')
    code=code.replace('#property strict','#property strict\n'+prefix,1)
    marker='DailyExpectedBlocked=FileReadInteger(file);DailyActive=false;';require(code.count(marker)==1,'CLOCK_INPUT_JOIN')
    start=clock_code.index('      Clock_CaseId=FileReadInteger(');end=clock_code.index('      ResetLastError();if(Clock_InitialError',start)
    code=code.replace(marker,marker+'Clock_SourceFile=file;\n'+clock_code[start:end]+'if(Clock_CaseId!=id)return 72;',1)
    marker='FileWriteInteger(tapes,count);';require(code.count(marker)==1,'CLOCK_FILES')
    opening='''
   Clock_FixtureFile=FileOpen(folder+"clock-api-fixtures.bin",FILE_WRITE|FILE_BIN);Clock_ResultFile=FileOpen(folder+"clock-mql5-results.bin",FILE_WRITE|FILE_BIN);
   if(Clock_FixtureFile==INVALID_HANDLE || Clock_ResultFile==INVALID_HANDLE)return 73;
   FileWriteInteger(Clock_FixtureFile,Clock_MAGIC);FileWriteInteger(Clock_FixtureFile,1);FileWriteInteger(Clock_FixtureFile,count);
   FileWriteInteger(Clock_ResultFile,Clock_MAGIC);FileWriteInteger(Clock_ResultFile,1);FileWriteInteger(Clock_ResultFile,count);
'''
    code=code.replace(marker,marker+opening,1)
    marker='   if(RecordFinal) Word((ulong)Decision);';require(code.count(marker)==1,'CLOCK_FINAL_STATE')
    code=code.replace(marker,'   Clock_WriteClockState(TapeFile);Word((ulong)Clock_ApiCount);Word((ulong)Clock_HttpIndex);\n'+marker,1)
    wrapper='''void JoinedClockUpdate(const Bot1BrokerTimeInputs &inputs,Bot1BrokerTimeState &state)
{
   Bot1UpdateBrokerTime(inputs,state);int error=GetLastError();
   FileWriteInteger(Clock_ResultFile,Clock_CaseId);FileWriteInteger(Clock_ResultFile,0);FileWriteInteger(Clock_ResultFile,error);FileWriteInteger(Clock_ResultFile,Clock_ApiCount);Clock_WriteClockState(Clock_ResultFile);
}
#define Bot1UpdateBrokerTime JoinedClockUpdate
#include "../../Include/bot-cua-toi-1/Bot1TimedTickFlow.mqh"
#undef Bot1UpdateBrokerTime
'''
    code=code.replace('int OnStart()',wrapper+'\nint OnStart()',1)
    code=code.replace('if(Bot1RunDailyTickTradeFlow(','SyntheticError=-1;ResetLastError();if(Clock_InitialError>=65536)SetUserError((ushort)(Clock_InitialError-65536));\nif(Bot1RunTimedTickTradeFlow(ClockInputs,ClockState,',1)
    marker='FileClose(tapes);';require(code.count(marker)==1,'CLOCK_CLOSE_FILES');code=code.replace(marker,marker+'FileClose(Clock_FixtureFile);FileClose(Clock_ResultFile);',1)
    return code.replace('bot1-daily-tick-flow','bot1-timed-tick-flow')

def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'))
    import unicorn as uc
    saved=uc.Uc.hook_add;registered=[]
    def record(machine,kind,callback,*args,**kwargs):
        handle=saved(machine,kind,callback,*args,**kwargs);registered.append((machine,handle,callback));return handle
    uc.Uc.hook_add=record
    try:o=day.original(bot,casts)
    finally:uc.Uc.hook_add=saved
    moved=0;phase=None;redirect=None
    for machine,handle,callback in registered:
        if machine is not o.m or handle not in o.m._callbacks:continue
        if callback.__name__ in ['initialize_history','init','before_route'] or callback.__name__=='entered' and 'daily' in callback.__code__.co_consts:
            if callback.__name__=='entered':phase=inspect.getclosurevars(callback).nonlocals['phase']
            o.m.hook_del(handle);o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+0x1128e,end=o.base+0x1128e);moved+=1
        if callback.__name__=='redirect':redirect=callback;o.m.hook_del(handle)
    require(moved==4 and phase is not None and redirect is not None,'CLOCK_JOIN_HOOKS')
    c=ctrl.Native([]);c.owner=o;c.m=o.m;c.uc=o.uc;c.x=o.x;c.base=o.base
    c.__class__=type('SharedClock',(c.__class__,),{'cursor':property(lambda self:self.owner.cursor,lambda self,value:setattr(self.owner,'cursor',value))})
    o.clock_proxy=c;o.clock_rows=[];o.total_clock_calls=o.total_clock_http=0
    state=o.state;o.state=lambda:state()+c.state()+struct.pack('<2Q',c.position,c.http_count)
    def start(m,address,size,user):
        initial=not o.route_started;redirect(m,address,size,user)
        if initial:m.reg_write(o.x.UC_X86_REG_RIP,o.base+0x1128e)
    def entered(m,address,size,user):
        require(not o.clock_entered,'CLOCK_REENTERED');o.clock_entered=True
        require(o.value(0x68320,'q')==c.row['state'][-1],'UTC_ALIAS_INPUT')
        for (off,kind),value in zip(ctrl.FIELDS[:-1],c.row['state'][:-1]):m.mem_write(o.base+off,struct.pack('<'+kind,value))
        m.mem_write(o.base+c.pin['error'],struct.pack('<I',c.row['initial']));m.mem_write(o.base+c.pin['string'],bytes(12));phase['value']='clock'
    def service(m,address,size,user):
        if phase['value']=='clock':c.call(m,address,size,user)
    def visit(m,address,size,user):
        if phase['value']=='clock' and address!=o.base+0x11bd6:c.visit(m,address,size,user)
    def completed(m,address,size,user):
        require(phase['value']=='clock' and m.reg_read(o.x.UC_X86_REG_RSP)==o.dispatch_sp and c.position==len(c.events),'CLOCK_BOUNDARY')
        scratch=c.value(c.base+c.pin['string']+4)-12;require(c.owned==({scratch} if scratch in c.owned else set()) and not c.arrays and c.array_frees==2*c.http_count,'CLOCK_LIFETIME')
        o.clock_rows.append(struct.pack('<4i',o.case['id'],0,c.value(c.base+c.pin['error'],'I'),c.position)+c.state());o.total_clock_calls+=c.position;o.total_clock_http+=c.http_count;o.clock_finished=True;phase['value']='daily'
    for address in c.apis:
        if not any(lo<=address<=hi for lo,hi,_ in o.m.mem_regions()):o.m.mem_map(address&~4095,4096)
        o.m.mem_write(address,b'\xc3');o.m.hook_add(o.uc.UC_HOOK_CODE,service,begin=address,end=address)
    o.m.hook_add(o.uc.UC_HOOK_CODE,visit)
    for off,callback in [(0x18aa0,start),(0x1128e,entered),(0x11bd6,completed)]:o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+off,end=o.base+off)
    run=o.run
    def joined(row,tape):
        c.row=copy.deepcopy(row['clock']);c.events=o.clock_records[row['id']];c.position=c.now_index=c.date_index=c.array_frees=c.http_count=0;c.first_http=c.row['http'];c.owned=set();c.arrays=set();o.clock_entered=o.clock_finished=False
        result=run(row,tape);require(o.clock_entered and o.clock_finished,'CLOCK_JOIN_INCOMPLETE');return result
    o.run=joined;return o

def identity(bot=1):
    current=day.identity();src=ROOT/'bot-cua-toi-1/source/MQL5';current['sources_sha256']={p.relative_to(src).as_posix():sha(p) for p in d.pub.closure(SCRIPT,src)}
    current['helpers_sha256'].update(ctrl.identity()['helpers_sha256']);current['helpers_sha256'][Path(__file__).relative_to(ROOT).as_posix()]=sha(Path(__file__));return current
source=day.source.replace('DailyTickFlowCheck','TimedTickFlowCheck').replace('daily-tick-flow','timed-tick-flow')
source=source.replace("'script-status.bin','cast-values.bin'","'script-status.bin','cast-values.bin','clock-api-fixtures.bin','clock-mql5-results.bin'")
source=source.replace('o.cast_calls=o.queue_clears=0;','o.clock_records=ctrl.fixtures(folder/\'clock-api-fixtures.bin\',len(rows));o.cast_calls=o.queue_clears=0;')
source=source.replace("save(folder/'original-run.json',", "require(len(o.clock_rows)==len(rows),'CLOCK_BOUNDARY_COUNT')\n        with (folder/'clock-original-results.bin').open('xb') as stream:stream.write(struct.pack('<3i',ctrl.MAGIC,1,len(rows))+b''.join(o.clock_rows))\n        save(folder/'original-run.json',")
source=source.replace("build=a.build,", "clock_fixtures_sha256=sha(folder/'clock-api-fixtures.bin'),clock_result_sha256=sha(folder/'clock-mql5-results.bin'),build=a.build,")
source=source.replace('sdk_calls=calls,','clock_fixtures_sha256=sha(folder/\'clock-api-fixtures.bin\'),clock_result_sha256=sha(folder/\'clock-original-results.bin\'),clock_sdk_calls=o.total_clock_calls,native_clock_http_calls=o.total_clock_http,sdk_calls=calls,')
source=source.replace("for n in ['original','mql5']:","for n in ['original','mql5']:\n        check=json.loads((folder/(n+'-run.json')).read_text());require(check['clock_fixtures_sha256']==sha(folder/'clock-api-fixtures.bin') and check['clock_result_sha256']==sha(folder/('clock-'+n+'-results.bin')),'CLOCK_OUTPUT_CHANGED')")
source=source.replace("require(left==right,'RESULTS_DIFFER')","require(left==right,'RESULTS_DIFFER');require(ctrl.results(folder/'clock-original-results.bin',len(rows))==ctrl.results(folder/'clock-mql5-results.bin',len(rows)),'CLOCK_RESULTS_DIFFER')")
exec(compile(source,__file__,'exec'),d.__dict__);d.ctrl=ctrl;d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,native_clock_controller_executed=True,native_clock_children_executed=True,clock_and_trading_same_memory=True,limits=['Native1128e..16da0: clock controller with real DST/HTTP-offset bodies, daily-loss, H1, both trade routes, panels and natural return in one memory/heap. UTC reference is shared with news filters. Initial prepared state/frame and SDK/HTTP replies are supplied. Earlier account/authorization prefix, startup, exhaustive branch/error coverage, real HTTP/UI and paired full EAs remain excluded.'])
def reuse_mql5(run,reference):
    require(run!=reference and all(re.fullmatch('[a-z0-9-]{1,48}',v) for v in [run,reference]),'BAD_REUSE_RUN')
    home=ROOT/'bot-cua-toi-1';folder=home/'bang-chung/kiem-quan-ly-vi-the'/run;old=folder.parent/reference;current=identity();read=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
    baseline=read(folder/'baseline.json');prior=read(old/'mql5-run.json');require(all(baseline[k]==v for k,v in current.items()),'REUSE_TARGET_CHANGED')
    require(prior['sources_sha256']==current['sources_sha256'] and (folder/'cases.bin').read_bytes()==(old/'cases.bin').read_bytes()==encode(cases()),'REUSE_SOURCE_OR_CASES_CHANGED')
    receipt=home/'bang-chung/bien-dich'/prior['build']/'bien-nhan.json';build=read(receipt)
    require(sha(receipt)==prior['build_receipt_sha256'] and build['errors']==build['warnings']==0 and build['target']==SCRIPT.relative_to(home/'source/MQL5').as_posix(),'REUSE_BUILD_CHANGED')
    require(all(build['sources_sha256'][n]==v for n,v in current['sources_sha256'].items()) and sha(receipt.parent/Path(build['target']).with_suffix('.ex5').name)==build['binary_sha256'],'REUSE_BUILD_BYTES_CHANGED')
    outputs={'mql5-results.bin':'result_sha256','sdk-tape.bin':'sdk_tape_sha256','cast-values.bin':'casts_sha256','clock-api-fixtures.bin':'clock_fixtures_sha256','clock-mql5-results.bin':'clock_result_sha256'}
    require(all(sha(old/n)==prior[k] for n,k in outputs.items()) and (old/'script-status.bin').read_bytes()==struct.pack('<2i',0,len(cases())),'REUSE_OUTPUT_CHANGED')
    ctrl.results(old/'clock-mql5-results.bin',len(cases()))
    for name in [*outputs,'script-status.bin']:os.link(old/name,folder/name)
    with (folder/'mql5-run.json').open('x',encoding='utf-8') as stream:json.dump(dict(current,cases=len(cases()),build=prior['build'],build_receipt_sha256=sha(receipt),**{k:prior[k] for k in outputs.values()},mql5_reused_from=reference,reference_run_sha256=sha(old/'mql5-run.json'),**d.SCOPE),stream,indent=2)
    print(json.dumps(dict(cases=len(cases()),reused=reference)))
if __name__=='__main__':
    if len(sys.argv)==4 and sys.argv[1]=='reuse-mql5':reuse_mql5(sys.argv[2],sys.argv[3])
    elif len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
