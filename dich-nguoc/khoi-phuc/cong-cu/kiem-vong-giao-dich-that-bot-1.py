"""Compare the real bot1 strategy loop, evaluation and shared history cache.

generate | prepare|mql5(--build)|original|compare RUN. Starts at native 12424,
stops at 16730 before the dispatcher tail. Terminal replies remain supplied.
"""
import copy,hashlib,importlib.util,inspect,json,os,re,struct,sys,types
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    s=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
q=module('real_loop_evaluation','kiem-chuan-bi-danh-gia-that-bot-1.py')
h=module('real_loop_history','kiem-lich-su-chien-luoc-bot-1-3.py')
require,sha=q.require,q.sha;d=q.d
BASE_RENDER=q.render;BASE_ENCODE=q.encode;BASE_IDENTITY=q.identity
SCRIPT=q.SCRIPT.with_name('Bot1RealTradingLoopCheck.mq5')

def cases(bot=1):
    rows=[];seed=q.cases(1)[0]
    for mask,hour,mode,series in [(3,1,0,0),(255,1,0,0),(255,1,1,0),(255,1,2,0),
                                  (85,1,0,1),(170,1,0,2),(128,1,0,3),(255,0,0,0),
                                  (0,1,0,0),(255,1,3,0)]:
        c=copy.deepcopy(seed);c.update(id=len(rows),tag='continuous-trading-loop',loop_mask=mask,loop_hour=hour,history_mode=mode,series=series);rows.append(c)
    return rows
def encode(rows,bot=1):
    return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(BASE_ENCODE([c],1)[12:]+struct.pack('<4i',c['loop_mask'],c['loop_hour'],c['history_mode'],c['series']) for c in rows)

def signature(name,file):
    code=(ROOT/'bot-cua-toi-1/source/MQL5/Include/bot-cua-toi-1'/file).read_text(encoding='utf-8-sig')
    start=code.index('Bot1EntryLevelDecision '+name+'(');end=code.index('\n{',start)
    return code[start:end]

def render():
    code=BASE_RENDER()
    code=code.replace('bool MockHistorySelect(const datetime from,const datetime to)\n{ Begin();End(47,(ulong)from,(ulong)to,1);return true; }','bool MockHistorySelect(const datetime from,const datetime to)\n{ Begin();bool reply=!(HistoryActive && HistoryMode==3);End(47,(ulong)from,(ulong)to,(ulong)reply);return reply; }',1)
    # Without an enabled strategy, retain the existing evaluator fixture.
    # Preparation-only copies are not projected or seeded on either side.
    start=code.index('      S_Sample=2000.0+S_SetupId*.5;')
    marker='SignedCast(casts,PanelBalanceStep);DoubleCast(casts,PanelTradeRisk);'
    end=code.index(marker,start)+len(marker)
    code=code[:start]+'      if(LoopMask!=0) {\n'+code[start:end]+'\n} else {'+marker+'}\n'+code[end:]
    declarations='''int LoopMask,LoopHour,HistoryMode,LoopSeries,LoopCalls,LoopHistoryCalls;bool HistoryActive;
int LoopClosed[8];double LoopTotals[8],LoopAverages[8];
int MockResize(ulong &values[],const int size,const int reserve=0);
'''
    code=code.replace('#property strict','#property strict\n'+declarations,1)
    code=code.replace('#include "../../Include/bot-cua-toi-1/Bot1EvaluationBridge.mqh"','')
    marker='#include "../../Include/bot-cua-toi-1/Bot1EvaluationWithDisplay.mqh"'
    code=code.replace(marker,marker+'\n#include "../../Include/bot-cua-toi-1/Bot1StrategyHistory.mqh"\n#include "../../Include/bot-cua-toi-1/Bot1StrategySelection.mqh"\nBot1StrategyHistoryCache LoopCache;Bot1StrategySelectionInput LoopFlags;',1)
    marker='BrokerError=FileReadInteger(file);'
    require(code.count(marker)==1,'LOOP_INPUT_MARKER')
    code=code.replace(marker,marker+'LoopMask=FileReadInteger(file);LoopHour=FileReadInteger(file);HistoryMode=FileReadInteger(file);LoopSeries=FileReadInteger(file);')
    marker='   if(RecordFinal) Word((ulong)Decision);'
    require(code.count(marker)==1,'SNAPSHOT_END_MARKER')
    extra='''   Word((ulong)LoopCalls);Word((ulong)LoopHistoryCalls);
   for(int i=0;i<8;i++)Word((ulong)(long)LoopClosed[i]);
   for(int i=0;i<8;i++)Word(Bits(LoopTotals[i]));
   for(int i=0;i<8;i++)Word(Bits(LoopAverages[i]));
   Word((ulong)(long)LoopCache.count);Word((ulong)(long)LoopCache.total);
   int n=ArraySize(LoopCache.positions);bool reverse=ArrayGetAsSeries(LoopCache.positions);Word((ulong)n);Word((ulong)reverse);
   for(int i=0;i<n;i++)Word(LoopCache.positions[reverse ? n-1-i : i]);
   n=ArraySize(LoopCache.magics);reverse=ArrayGetAsSeries(LoopCache.magics);Word((ulong)n);Word((ulong)reverse);
   for(int i=0;i<n;i++)Word((ulong)LoopCache.magics[reverse ? n-1-i : i]);
'''
    code=code.replace(marker,extra+marker,1)
    # History arrays and open-ticket arrays share the terminal resize API,
    # but retain different descriptors and payloads on the native side.
    start=code.index('int MockResize(long &values[],const int size,const int reserve)\n{');end=code.index('\nvoid MockPrint',start)
    code=code[:start]+'''int MockResize(long &values[],const int size,const int reserve)
{
   Begin();int reply=ArrayResize(values,size,reserve);uint error=SourceError();int n=ArraySize(values);bool reverse=ArrayGetAsSeries(values);
   if(HistoryActive){Header(55,2,(ulong)(long)size,(ulong)(long)reserve,(ulong)(long)reply,NULL,NULL,NULL,NULL,8+n*8);Word((ulong)reverse);}
   else Header(46,(ulong)(long)size,(ulong)(long)reserve,(ulong)(long)reply,(ulong)n,NULL,NULL,NULL,NULL,n*8);
   for(int i=0;i<n;i++)Word((ulong)values[reverse ? n-1-i : i]);FileWriteInteger(TapeFile,(int)error);return reply;
}
int MockResize(ulong &values[],const int size,const int reserve)
{
   Begin();int reply=ArrayResize(values,size,reserve);uint error=SourceError();int n=ArraySize(values);bool reverse=ArrayGetAsSeries(values);
   Header(55,1,(ulong)(long)size,(ulong)(long)reserve,(ulong)(long)reply,NULL,NULL,NULL,NULL,8+n*8);Word((ulong)reverse);
   for(int i=0;i<n;i++)Word(values[reverse ? n-1-i : i]);FileWriteInteger(TapeFile,(int)error);return reply;
}
'''+code[end:]
    code=code.replace('int MockHistoryTotal() { Begin();End(48,2);return 2; }','int MockHistoryTotal() { Begin();int total=HistoryMode==2 && LoopHistoryCalls>1 ? 17 : 16;End(48,(ulong)total);return total; }')
    old='long reply=(long)Execution.magic_base+1;'
    new='''int row=(int)(ticket-101),group=row/2;long reply=0;
   if((int)property==3)reply=group%2;
   else if((int)property==4)reply=row%2;
   else if((int)property==12)reply=800-group;
   else if((int)property==11 && row%2==0)reply=(long)(int)((uint)S_ContextInputs.base_magic+(uint)((HistoryMode!=0 && LoopHistoryCalls>1) ? 8 : group+1));'''
    require(code.count(old)==1,'HISTORY_INTEGER_MARKER');code=code.replace(old,new,1)
    code=code.replace('(HistorySelected==0 ? 1.25 : -2.5)', '(HistorySelected%2==0 ? 0.0 : 10.0+(double)(HistorySelected/2))')
    sig=signature('Bot1EvaluateWithDisplay','Bot1EvaluationWithDisplay.mqh')
    params=re.findall(r'\b(\w+)\s*(?:\[\])?\s*(?=,|\))',sig)
    require(params[0]=='nfp_settings' and params[-1]=='display','EVALUATOR_PARAMETERS')
    wrappers=sig.replace('Bot1EvaluateWithDisplay','LoopEvaluate',1)+'\n{CallerIndex=caller_index;LoopCalls++;Decision=Bot1EvaluateWithDisplay('+','.join(params)+');return Decision;}\n'
    wrappers+='''double LoopHistory(const uchar &show_tester,const string &symbol,const int &magic,const uint &current,int &closed[],Bot1StrategyHistoryCache &cache)
{HistoryActive=true;LoopHistoryCalls++;double result=Bot1StrategyClosedProfit(show_tester,symbol,magic,current,closed,cache);HistoryActive=false;return result;}
#define Bot1EvaluateWithDisplay LoopEvaluate
#define Bot1StrategyClosedProfit LoopHistory
#include "../../Include/bot-cua-toi-1/Bot1StrategyDispatcher.mqh"
#undef Bot1StrategyClosedProfit
#undef Bot1EvaluateWithDisplay
'''
    code=code.replace('int OnStart()',wrappers+'\nint OnStart()',1)
    marker='RecordFinal=false;EndErrorOverride=-1;CallerIndex=(uint)S_SetupIndex;Decision=Bot1SetupAndEvaluate('
    require(code.count(marker)==1,'MAIN_CALL_MARKER');start=code.index(marker);end=code.index(';int final_error=',start)
    oldcall=code[start+len(marker):end]
    args=oldcall[:oldcall.rfind(')')].split(',')
    require(args[:2]==['(uint)S_SetupIndex','(S_SetupHl!=0)'] and args[-1]=='Display','SETUP_ARGUMENTS')
    init='''RecordFinal=false;EndErrorOverride=-1;CallerIndex=(uint)S_SetupIndex;Decision=0;LoopCalls=0;LoopHistoryCalls=0;HistoryActive=false;
      ZeroMemory(LoopFlags);ZeroMemory(LoopCache);ArrayResize(LoopCache.positions,0);ArrayResize(LoopCache.magics,0);ArraySetAsSeries(LoopCache.positions,(LoopSeries&1)!=0);ArraySetAsSeries(LoopCache.magics,(LoopSeries&2)!=0);LoopCache.total=-1;
      for(int i=0;i<8;i++){LoopClosed[i]=10+i;LoopTotals[i]=10.25+i;LoopAverages[i]=-300.5-i;}
'''+''.join('LoopFlags.run_strategy_'+letter+'=(LoopMask&'+str(1<<i)+')!=0;' for i,letter in enumerate('abcdefgh'))
    call='Bot1RunEnabledStrategies(LoopFlags,'+','.join(args[1:])+',LoopHour!=0,LoopClosed,LoopCache,LoopTotals,LoopAverages)'
    code=code[:start]+init+call+code[end:]
    return '\n'.join(line.rstrip() for line in code.replace('bot1-setup-evaluation','bot1-real-trading-loop').splitlines())+'\n'

# Extend the verified single-call engine at its existing phase boundaries.
source=inspect.getsource(q.original)
source=source.replace("o.sdk.get(values[1]) in [21,30]", "o.sdk.get(values[1]) in [21,30]")
source=source.replace("if callback.__name__=='call' and mixed_print(*values):return", "if callback.__name__=='call' and history_resize(*values):return\n                if callback.__name__=='call' and mixed_print(*values):return")
source=source.replace("bytes([int(i==row['index'])])", "bytes([(o.case['loop_mask']>>i)&1])")
source=source.replace("row=o.case['setup'];setup.initialize(row);setup.row=dict(row,effect_call=0)", "row=o.case['setup']\n            if o.case['loop_mask']!=0:setup.initialize(row)\n            setup.row=dict(row,effect_call=0)")
source=source.replace("m.reg_write(o.x.UC_X86_REG_RSI,0)","m.reg_write(o.x.UC_X86_REG_RSI,o.case['loop_hour'])")
source=source.replace("phase['value']='evaluation';o.executed['evaluation']+=1", "phase['value']='evaluation';o.executed['evaluation']+=1;o.loop_evaluations+=1;o.case['caller_index']=setup.index\n            o.saw_new_bar=False;o.display_entered=False;o.entry_decision=0;o.done=False")
source=source.replace('o.join_returned=True;m.emu_stop()', "o.join_returned=True;o.loop_returns+=1;o.join_return=0;phase['value']='setup'")
source=source.replace("o.setup_started=False;o.join_returned=False;o.join_return=0;phase['value']='evaluation'", "o.setup_started=False;o.join_returned=False;o.join_return=0;o.loop_finished=False;o.loop_evaluations=0;o.loop_returns=0;o.loop_history_calls=0;o.history_return=0;phase['value']='evaluation'")
source=source.replace('result=run(c,tape)', 'result=run(copy.deepcopy(c),tape)')
source=source.replace("require(o.join_returned,'EVALUATOR_DID_NOT_RETURN_TO_DISPATCHER')", "require(o.loop_finished and o.loop_evaluations==o.loop_returns,'LOOP_DID_NOT_FINISH');o.total_history_calls+=o.loop_history_calls;o.total_loop_returns+=o.loop_returns")
marker='    run=o.run\n'
require(source.count(marker)==1,'NATIVE_JOIN_MARKER')
extension='''    o.total_history_calls=0;o.total_loop_returns=0
    require(hashlib.sha256(bytes(o.m.mem_read(o.base+0x1efa0,0x1f5df-0x1efa0))).hexdigest()=='0633072a80dec3ef6ecaa0abc0d2e6856d40ed66426c3418c165d13839cad07a','HISTORY_BODY_CHANGED')
    require(not any(lo<0x72020000 and hi>=0x72000000 for lo,hi,_ in o.m.mem_regions()),'HISTORY_SCRATCH_OVERLAP')
    o.m.mem_map(0x72000000,0x20000);o.host=h.HostAddition();o.host_additions=0;o.sort_visits=0
    def place_history(index,flag,payload):
        require(index in [1,2] and flag in [0,1] and len(payload)%8==0 and len(payload)<=0x10000,'HISTORY_ARRAY_PAYLOAD')
        off=0x6a2a0 if index==1 else 0x6a2e0;kind=h.sorting.KEY_TYPE if index==1 else h.sorting.VALUE_TYPE;pointer=0x72000000+(index-1)*0x10000
        o.m.mem_write(o.base+off,struct.pack('<Q',kind|(h.sorting.SERIES if flag else 0))+bytes(44));o.m.mem_write(o.base+off+8,struct.pack('<i',len(payload)//8));o.m.mem_write(o.base+off+28,struct.pack('<Q',pointer))
        if payload:o.m.mem_write(pointer,payload)
    def history_array(off):
        data=bytes(o.m.mem_read(o.base+off,52));head,n=struct.unpack_from('<Qi',data);pointer=struct.unpack_from('<Q',data,28)[0]
        require(0<=n<=8192,'HISTORY_ARRAY_LENGTH')
        return struct.pack('<2Q',n,int(bool(head&h.sorting.SERIES)))+(bytes(o.m.mem_read(pointer,8*n)) if n else b'')
    state=o.state
    def full_state():
        raw=state()+struct.pack('<2Q',o.loop_evaluations,o.loop_history_calls)
        raw+=struct.pack('<8Q',*(v&h.MASK for v in struct.unpack('<8i',o.m.mem_read(o.base+0x67940,32))))
        raw+=bytes(o.m.mem_read(o.base+0x69f80,64))+bytes(o.m.mem_read(o.base+0x67ad0,64))
        raw+=struct.pack('<2Q',*(v&h.MASK for v in struct.unpack('<2i',o.m.mem_read(o.base+0x6a314,8))))
        return raw+history_array(0x6a2a0)+history_array(0x6a2e0)
    o.state=full_state
    def history_resize(m,address,size,user):
        if o.sdk.get(address)!=46:return False
        off=m.reg_read(o.x.UC_X86_REG_RDX)-o.base
        if off not in [0x6a2a0,0x6a2e0]:return False
        r=o.tape;require(r.block()==o.state(),'HISTORY_RESIZE_STATE');kind,*args=r.take('i4Q');texts=[r.text() for _ in range(4)];payload=r.block();error,=r.take('I')
        index=1 if off==0x6a2a0 else 2
        require(kind==55 and args[:3]==[index,m.reg_read(o.x.UC_X86_REG_R8)&0xffffffff,m.reg_read(o.x.UC_X86_REG_R9)&0xffffffff] and texts==[None]*4 and len(payload)>=8,'HISTORY_RESIZE_ARGUMENTS')
        flag,=struct.unpack_from('<Q',payload);place_history(index,flag,bytes(payload[8:]));m.reg_write(o.x.UC_X86_REG_RAX,args[3]);m.mem_write(o.base+o.nfp['error'],struct.pack('<I',error));o.api_count+=1;return True
    def initialize_history(m,address,size,user):
        if phase['value']!='setup' or getattr(o,'history_initialized',False):return
        o.history_initialized=True
        m.mem_write(o.base+0x67940,struct.pack('<8i',*[10+i for i in range(8)]));m.mem_write(o.base+0x69f80,struct.pack('<8d',*[10.25+i for i in range(8)]));m.mem_write(o.base+0x67ad0,struct.pack('<8d',*[-300.5-i for i in range(8)]))
        m.mem_write(o.base+0x6a314,struct.pack('<2i',0,-1));place_history(1,o.case['series']&1,b'');place_history(2,(o.case['series']>>1)&1,b'')
    def history_entry(m,address,size,user):
        phase['value']='evaluation';o.loop_history_calls+=1;o.history_return=struct.unpack('<Q',m.mem_read(m.reg_read(o.x.UC_X86_REG_RSP),8))[0]
    def history_returned(m,address,size,user):
        if address==o.history_return:o.history_return=0;phase['value']='setup'
    def finished(m,address,size,user):
        require(o.history_return==0,'HISTORY_STILL_ACTIVE');o.loop_finished=True;o.done=True;o.terminal=0x16730;m.emu_stop()
    def sort_entry(m,address,size,user):o.sort_visits+=1
    o.m.hook_add(o.uc.UC_HOOK_CODE,initialize_history,begin=o.base+0x12424,end=o.base+0x12424)
    o.m.hook_add(o.uc.UC_HOOK_CODE,history_entry,begin=o.base+0x1efa0,end=o.base+0x1efa0)
    o.m.hook_add(o.uc.UC_HOOK_CODE,history_returned,begin=o.base+0x12424,end=o.base+0x16730)
    o.m.hook_add(o.uc.UC_HOOK_CODE,finished,begin=o.base+0x16730,end=o.base+0x16730)
    o.m.hook_add(o.uc.UC_HOOK_CODE,sort_entry,begin=o.base+h.sorting.FN[1],end=o.base+h.sorting.FN[1])
    for offset in [0x308,0x311,0x326]:
        address=o.base+0x1efa0+offset;require(bytes(o.m.mem_read(address,6))==bytes.fromhex('f2410f587500'),'HISTORY_ADD_CHANGED')
        o.m.hook_add(o.uc.UC_HOOK_CODE,types.MethodType(h.Native.addition,o),begin=address,end=address)
'''
source=source.replace(marker,extension+marker)
source=source.replace("o.setup_started=False;o.join_returned=False;", "o.history_initialized=False;o.setup_started=False;o.join_returned=False;")
env=dict(q.__dict__,h=h,hashlib=hashlib)
exec(compile(source,__file__,'exec'),env);original=env['original']

def identity(bot=1):
    current=BASE_IDENTITY(1);src=ROOT/'bot-cua-toi-1/source/MQL5'
    current['sources_sha256']={f.relative_to(src).as_posix():sha(f) for f in d.pub.closure(SCRIPT,src)}
    current['helpers_sha256'].update(h.identity(1)['helpers_sha256']);current['helpers_sha256'][Path(__file__).relative_to(ROOT).as_posix()]=sha(Path(__file__))
    return current

def reuse_mql5(run,reference):
    require(all(re.fullmatch('[a-z0-9-]{1,48}',v) for v in [run,reference]) and run!=reference,'BAD_REUSE_RUN')
    base=ROOT/'bot-cua-toi-1/bang-chung/kiem-quan-ly-vi-the';folder=(base/run).resolve();old=(base/reference).resolve()
    require(folder.is_relative_to(base.resolve()) and old.is_relative_to(base.resolve()),'REUSE_OUTSIDE_EVIDENCE')
    current=identity();baseline=json.loads((folder/'baseline.json').read_text());prior=json.loads((old/'mql5-run.json').read_text())
    require(all(baseline[k]==v for k,v in current.items()),'REUSE_TARGET_CHANGED')
    require(prior['sources_sha256']==current['sources_sha256'],'REUSE_SOURCE_CHANGED')
    require((folder/'cases.bin').read_bytes()==(old/'cases.bin').read_bytes()==encode(cases()),'REUSE_CASES_CHANGED')
    receipt=ROOT/'bot-cua-toi-1/bang-chung/bien-dich'/prior['build']/'bien-nhan.json';build=json.loads(receipt.read_text(encoding='utf-8-sig'))
    require(sha(receipt)==prior['build_receipt_sha256'] and build['errors']==build['warnings']==0,'REUSE_BUILD_CHANGED')
    require(build['target']==SCRIPT.relative_to(ROOT/'bot-cua-toi-1/source/MQL5').as_posix() and all(build['sources_sha256'][n]==v for n,v in current['sources_sha256'].items()),'REUSE_BUILD_SOURCE_CHANGED')
    require(sha(receipt.parent/Path(build['target']).with_suffix('.ex5').name)==build['binary_sha256'],'REUSE_BINARY_CHANGED')
    for file,key in [('mql5-results.bin','result_sha256'),('sdk-tape.bin','sdk_tape_sha256'),('cast-values.bin','casts_sha256')]:require(sha(old/file)==prior[key],'REUSE_OUTPUT_CHANGED '+file)
    require((old/'script-status.bin').read_bytes()==struct.pack('<2i',0,len(cases())),'REUSE_SCRIPT_FAILED')
    for name in ['mql5-results.bin','sdk-tape.bin','cast-values.bin','script-status.bin']:os.link(old/name,folder/name)
    report=dict(current,cases=len(cases()),build=prior['build'],build_receipt_sha256=sha(receipt),result_sha256=prior['result_sha256'],sdk_tape_sha256=prior['sdk_tape_sha256'],casts_sha256=prior['casts_sha256'],mql5_reused_from=reference,reference_run_sha256=sha(old/'mql5-run.json'),**d.SCOPE)
    with (folder/'mql5-run.json').open('x',encoding='utf-8') as file:json.dump(report,file,indent=2)
    print(json.dumps(dict(cases=len(cases()),mql5_reused_from=reference)))

source=q.source.replace('SetupEvaluationCheck','RealTradingLoopCheck').replace('setup-evaluation','real-trading-loop')
require(source.startswith('def main()'),'MAIN_SOURCE_CHANGED')
source=source.replace("require(o.join_returned,'JOIN_NOT_RETURNED')", "require(o.loop_finished,'JOIN_NOT_FINISHED')")
source=source.replace('native_preparation_calls=len(rows),native_caller_returns=len(rows)', 'native_preparation_calls=o.executed.get(\'evaluation\',0),native_caller_returns=o.total_loop_returns,native_strategy_history_calls=o.total_history_calls,history_sort_entries=o.sort_visits,history_host_additions=o.host_additions')
source=source.replace("require(tape.pos==len(tape.raw),'TAPE_TRAILING');", "o.host.close();require(tape.pos==len(tape.raw),'TAPE_TRAILING');")
source=source.replace('Entry/no-entry, existing buy/sell positions and supplied send failures are included.', 'This cohort uses the pending-order entry fixture, strategy masks, history cache reuse/rebuild, array direction and HistorySelect failure; it does not repeat the single-strategy position/send-failure cohort.')
source=source.replace('Multi-strategy history loop, all branch/error coverage, initialization, rendered UI and paired complete EAs remain excluded.', 'The shared strategy-history loop is included. Symbol routing/cleanup before 12424, dispatcher tail after 16730, all branch/error coverage, initialization, rendered UI and paired complete EAs remain excluded.')
exec(compile(source,__file__,'exec'),d.__dict__)
d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,full_history_loop=True,between_strategy_state_preserved=True,history_additions_on_host_cpu=True)
if __name__=='__main__':
    try:
        if len(sys.argv)==4 and sys.argv[1]=='reuse-mql5':reuse_mql5(sys.argv[2],sys.argv[3])
        elif len(sys.argv)>1 and sys.argv[1]=='generate':
            code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
            if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
            print(SCRIPT)
        else:d.main()
    except Exception as error:print(__import__('json').dumps(dict(error=type(error).__name__,detail=str(error))));raise SystemExit(1)
