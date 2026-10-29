"""Compare contiguous bot3 presence, nine strategies and real history/cache.

generate | prepare|mql5(--build)|original|compare RUN. Native 1a68e..1f501;
terminal replies and caller hour state supplied, no authorization or live orders.
"""
import copy,hashlib,importlib.util,inspect,json,re,struct,sys,types
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
q=module('loop3_join','kiem-chuan-bi-danh-gia-that-bot-3.py')
h=module('loop3_history','kiem-lich-su-chien-luoc-bot-1-3.py')
gate=module('loop3_gates','kiem-vong-chien-luoc-bot-3.py')
d=q.d;require,sha=q.require,q.sha;SCRIPT=q.SCRIPT.with_name('Bot3RealTradingLoopCheck.mq5')
def cases(bot=3):
    rows=[];seed=q.cases()[20]
    for mask,hour,mode,position in [(9,1,0,0),(511,1,0,0),(511,1,1,0),(511,1,2,0),(511,0,0,0),(0,1,0,0),(0,1,0,1)]:
        c=copy.deepcopy(seed);c.update(id=len(rows),tag='continuous-nine-strategy-loop',loop_mask=mask,loop_hour=hour,history_mode=mode,position=position);rows.append(c)
    for mask,series,mode in [(0x55,1,0),(0xaa,2,0),(0x100,3,0),(9,0,3)]:
        c=copy.deepcopy(rows[0]);c.update(id=len(rows),loop_mask=mask,history_series=series,history_mode=mode,tag='history-direction-or-selection-failure');rows.append(c)
    for magic_offset in [2,5,8]:
        c=copy.deepcopy(rows[6]);magic=(q.s.fixture(c['setup'],9)['base_magic']+magic_offset)&0xffffffff
        if magic>=0x80000000:magic-=0x100000000
        c.update(id=len(rows),tag='retained-position-only',position_magic=magic);rows.append(c)
    for c in rows:c['initial_confirmation']=q.chain.context(c['setup'])['entry.confirmation_frame'];c.setdefault('history_series',0)
    return rows
def encode(rows,bot=3):return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(q.encode([c])[12:]+struct.pack('<5i',c['loop_mask'],c['loop_hour'],c['history_mode'],c['initial_confirmation'],c['history_series']) for c in rows)
def render():
    code=q.render()
    code=code.replace('#property strict','#property strict\nint LoopMask,LoopHour,HistoryMode,HistorySeries,LoopCalls,LoopHistoryCalls,InitialConfirmation;bool HistoryActive;\nint LoopClosed[9];double LoopTotals[9],LoopAverages[9];\nuchar LoopFlags[9],LoopRetained[16];\nint MockResize(ulong &values[],const int size,const int reserve=0);',1)
    marker='#include "../../Include/bot-cua-toi-3/Bot3EvaluationBridge.mqh"'
    code=code.replace(marker,'#include "../../Include/bot-cua-toi-3/Bot3StrategyHistory.mqh"\n#include "../../Include/bot-cua-toi-3/Bot3StrategyPresence.mqh"\nBot3StrategyHistoryCache LoopCache;',1)
    # Presence uses the existing evaluator service recorders too.
    marker='S_EntryEnabled=FileReadInteger(file);'
    require(code.count(marker)==1,'LOOP_CASE_INPUT');code=code.replace(marker,marker+'LoopMask=FileReadInteger(file);LoopHour=FileReadInteger(file);HistoryMode=FileReadInteger(file);InitialConfirmation=FileReadInteger(file);HistorySeries=FileReadInteger(file);',1)
    extra='''   Word((ulong)LoopCalls);Word((ulong)LoopHistoryCalls);
   for(int i=0;i<9;i++) Word(LoopFlags[i]);
   for(int i=0;i<16;i++) Word(LoopRetained[i]);
   for(int i=0;i<9;i++) Word((ulong)(long)LoopClosed[i]);
   for(int i=0;i<9;i++) Word(Bits(LoopTotals[i]));
   for(int i=0;i<9;i++) Word(Bits(LoopAverages[i]));
   Word((ulong)(long)LoopCache.count);Word((ulong)(long)LoopCache.total);
   int n=ArraySize(LoopCache.positions);bool reverse=ArrayGetAsSeries(LoopCache.positions);Word((ulong)n);Word((ulong)reverse);
   for(int i=0;i<n;i++) Word(LoopCache.positions[reverse?n-1-i:i]);
   n=ArraySize(LoopCache.magics);reverse=ArrayGetAsSeries(LoopCache.magics);Word((ulong)n);Word((ulong)reverse);
   for(int i=0;i<n;i++) Word((ulong)LoopCache.magics[reverse?n-1-i:i]);
'''
    code=code.replace('   if(RecordFinal) Word((ulong)Decision);',extra+'   if(RecordFinal) Word((ulong)Decision);',1)
    start=code.index('int MockResize(long &values[],const int size,const int reserve)\n{');end=code.index('\nvoid MockPrint',start)
    code=code[:start]+'''int MockResize(long &values[],const int size,const int reserve)
{
 Begin();int reply=ArrayResize(values,size,reserve);uint error=SourceError();int n=ArraySize(values);bool reverse=ArrayGetAsSeries(values);
 if(HistoryActive){Header(55,2,(ulong)(long)size,(ulong)(long)reserve,(ulong)(long)reply,NULL,NULL,NULL,NULL,8+n*8);Word((ulong)reverse);}
 else Header(46,(ulong)(long)size,(ulong)(long)reserve,(ulong)(long)reply,(ulong)n,NULL,NULL,NULL,NULL,n*8);
 for(int i=0;i<n;i++)Word((ulong)values[reverse?n-1-i:i]);FileWriteInteger(TapeFile,(int)error);return reply;
}
int MockResize(ulong &values[],const int size,const int reserve)
{
 Begin();int reply=ArrayResize(values,size,reserve);uint error=SourceError();int n=ArraySize(values);bool reverse=ArrayGetAsSeries(values);
 Header(55,1,(ulong)(long)size,(ulong)(long)reserve,(ulong)(long)reply,NULL,NULL,NULL,NULL,8+n*8);Word((ulong)reverse);
 for(int i=0;i<n;i++)Word(values[reverse?n-1-i:i]);FileWriteInteger(TapeFile,(int)error);return reply;
}
'''+code[end:]
    selection='bool MockHistorySelect(const datetime from,const datetime to)\n{ Begin();End(47,(ulong)from,(ulong)to,1);return true; }'
    require(code.count(selection)==1,'HISTORY_SELECT_MARKER')
    code=code.replace(selection,'bool MockHistorySelect(const datetime from,const datetime to) { Begin();bool ok=!(HistoryActive && HistoryMode==3);End(47,(ulong)(long)from,(ulong)(long)to,(ulong)ok);return ok; }',1)
    code=code.replace('int MockHistoryTotal() { Begin();End(48,2);return 2; }','int MockHistoryTotal() { Begin();int total=HistoryMode==2 && LoopHistoryCalls>1 ? 19 : 18;End(48,(ulong)total);return total; }')
    old='long reply=(long)Execution.magic_base+1;';require(code.count(old)==1,'HISTORY_OWNER_MARKER')
    code=code.replace(old,'''int row=(int)(ticket-101),group=row/2;int owners[]={1,5,8,2,9,12,13,14,15};long reply=0;
 if((int)property==3)reply=group%2;
 else if((int)property==4)reply=row%2;
 else if((int)property==12)reply=800-group;
 else if((int)property==11 && row%2==0)reply=(long)(int)((uint)S_ContextInputs.base_magic+(uint)((HistoryMode!=0 && LoopHistoryCalls>1)?15:owners[group%9]));''',1)
    code=code.replace('(HistorySelected==0 ? 1.25 : -2.5)','(HistorySelected%2==0 ? 0.0 : 10.0+(double)(HistorySelected/2))')
    header=(ROOT/'bot-cua-toi-3/source/MQL5/Include/bot-cua-toi-3/Bot3EvaluationWithDisplay.mqh').read_text();begin=header.index('Bot3EntryLevelDecision Bot3EvaluateWithDisplay(');signature=header[begin:header.index('\n{',begin)];params=re.findall(r'\b(\w+)\s*(?:\[\])?\s*(?=,|\))',signature)
    wrappers=signature.replace('Bot3EvaluateWithDisplay','LoopEvaluate',1)+'\n{CallerIndex=caller_index;LoopCalls++;Decision=Bot3EvaluateWithDisplay('+','.join(params)+');return Decision;}\n'
    wrappers+='''double LoopHistory(const uchar &show,const string &symbol,const int &magic,const uint &index,int &closed[],Bot3StrategyHistoryCache &cache)
{HistoryActive=true;LoopHistoryCalls++;double result=Bot3StrategyClosedProfit(show,symbol,magic,index,closed,cache);HistoryActive=false;return result;}
#define Bot3EvaluateWithDisplay LoopEvaluate
#define Bot3StrategyClosedProfit LoopHistory
#include "../../Include/bot-cua-toi-3/Bot3StrategyDispatcher.mqh"
#undef Bot3EvaluateWithDisplay
#undef Bot3StrategyClosedProfit
'''
    code=code.replace('int OnStart()',wrappers+'\nint OnStart()',1)
    start=code.index('RecordFinal=false;EndErrorOverride=-1;CallerIndex=(uint)S_SetupIndex;Decision=Bot3SetupAndEvaluate(');end=code.index(';int final_error=',start)
    args=code[start+len('RecordFinal=false;EndErrorOverride=-1;CallerIndex=(uint)S_SetupIndex;Decision=Bot3SetupAndEvaluate('):end-1].split(',')
    require(args[:2]==['(uint)S_SetupIndex','(uchar)1'],'LOOP_CALL_SHAPE')
    init='''RecordFinal=false;EndErrorOverride=-1;CallerIndex=(uint)S_SetupIndex;Decision=0;LoopCalls=0;LoopHistoryCalls=0;HistoryActive=false;
 S_Context.magic=Execution.strategy_magic;S_Inputs.entry.confirmation_frame=InitialConfirmation;S_Inputs.native_6d2e4=LoopSettings.maximum_positions;
 Bot3ProjectPreparationToEvaluation(S_Inputs,S_Preparation,S_Context,S_ContextInputs.base_magic,Execution,Restore,LoopSettings,LevelSettings);
 Bot3ProjectEvaluationControls(S_Profile,S_Context,S_Preparation,SpreadSettings,VolumeSettings,VolumeState,Prefix);
 Cached=S_Preparation.calendar;Friday.hour=S_Preparation.native_6d50c;ChangePercent=S_Preparation.native_6d618;CurrentSpread=S_Preparation.spread;CurrentIndex=S_Preparation.strategy_index;
 ZeroMemory(LoopCache);ArrayResize(LoopCache.positions,0);ArrayResize(LoopCache.magics,0);ArraySetAsSeries(LoopCache.positions,(HistorySeries&1)!=0);ArraySetAsSeries(LoopCache.magics,(HistorySeries&2)!=0);LoopCache.total=-1;ArrayInitialize(LoopRetained,255);
 for(int i=0;i<9;i++){LoopFlags[i]=(uchar)((LoopMask>>i)&1);LoopClosed[i]=10+i;LoopTotals[i]=10.25+i;LoopAverages[i]=-300.5-i;}
'''
    code=code[:start]+init+'Bot3RunSelectedStrategies(LoopFlags,LoopRetained,'+','.join(args[2:])+',LoopHour!=0,LoopClosed,LoopCache,LoopTotals,LoopAverages)'+code[end:]
    return code.replace('bot3-setup-evaluation','bot3-real-trading-loop')

source=inspect.getsource(q.original)
source=source.replace("if phase['value']=='evaluation':return callback(*values)","if phase['value']=='evaluation':\n                if callback.__name__=='call' and history_resize(*values):return\n                return callback(*values)")
source=source.replace("setup.phase='profile';setup.written=set();setup.stopped=False;setup.after=o.base+setup.ctx_cfg['stops'][setup.index]+setup.call_size", "setup.phase='idle';setup.written=set();setup.stopped=False;setup.after=0")
source=source.replace("m.reg_write(o.x.UC_X86_REG_RIP,o.base+int(setup.profiles[setup.index]['start_rva'],16))", "initialize_loop(m);m.reg_write(o.x.UC_X86_REG_RIP,o.base+0x1a68e);phase['value']='evaluation'")
source=source.replace("phase['value']='evaluation';o.executed['evaluation']+=1;", "phase['value']='evaluation';o.executed['evaluation']+=1;o.loop_calls+=1;o.case['caller_index']=setup.index;o.in_epilogue=False;o.destructors=o.returns=0;o.saw_new_bar=False;o.display_entered=False;o.entry_decision=0;o.done=False;")
source=source.replace('o.join_returned=True;m.emu_stop()',"o.join_returned=True;o.loop_returns+=1;o.join_return=0;phase['value']='setup'")
source=source.replace("o.setup_started=o.join_returned=False;o.join_return=0;phase['value']='evaluation'", "o.setup_started=o.join_returned=False;o.join_return=o.loop_calls=o.loop_returns=o.loop_history_calls=o.history_return=0;o.loop_finished=False;phase['value']='evaluation'")
source=source.replace("result=run(c,tape);require(o.join_returned,'EVALUATOR_NOT_RETURNED');", "result=run(copy.deepcopy(c),tape);require(o.loop_finished and o.loop_calls==o.loop_returns,'LOOP_NOT_FINISHED');o.total_loop_returns+=o.loop_returns;o.total_history_calls+=o.loop_history_calls;")
source=source.replace("o.return_checks.append(dict(case=c['id'],string_cleanups=8,saved_registers=15,stack_restored=True));", "o.return_checks.append(dict(case=c['id'],strategy_returns=o.loop_returns,each_return_verified=True));")
marker='    def joined(c,tape):\n';require(source.count(marker)==1,'LOOP_EXTENSION_MARKER')
extension='''    o.total_loop_returns=o.total_history_calls=0
    require(hashlib.sha256(bytes(o.m.mem_read(o.base+0x2a1c0,0x2a7ff-0x2a1c0))).hexdigest()==h.CFG[3]['sha'],'HISTORY_BODY_CHANGED')
    require(not any(lo<0x72020000 and hi>=0x72000000 for lo,hi,_ in o.m.mem_regions()),'HISTORY_SCRATCH_OVERLAP')
    o.m.mem_map(0x72000000,0x20000);o.host=h.HostAddition();o.host_additions=0;o.sort_visits=0
    def place_history(index,flag,payload):
        require(index in [1,2] and flag in [0,1] and len(payload)%8==0 and len(payload)<=0x10000,'HISTORY_PAYLOAD')
        off=0x772e0 if index==1 else 0x77320;kind=h.sorting.KEY_TYPE if index==1 else h.sorting.VALUE_TYPE;pointer=0x72000000+(index-1)*0x10000
        o.m.mem_write(o.base+off,struct.pack('<Q',kind|(h.sorting.SERIES if flag else 0))+bytes(44));o.m.mem_write(o.base+off+8,struct.pack('<i',len(payload)//8));o.m.mem_write(o.base+off+28,struct.pack('<Q',pointer))
        if payload:o.m.mem_write(pointer,payload)
    def history_array(off):
        raw=bytes(o.m.mem_read(o.base+off,52));head,n=struct.unpack_from('<Qi',raw);pointer=struct.unpack_from('<Q',raw,28)[0];require(0<=n<=8192,'HISTORY_LENGTH')
        return struct.pack('<2Q',n,int(bool(head&h.sorting.SERIES)))+(bytes(o.m.mem_read(pointer,8*n)) if n else b'')
    state=o.state
    def full_state():
        raw=state()+struct.pack('<2Q',o.loop_calls,o.loop_history_calls)
        raw+=struct.pack('<25Q',*bytes(o.m.mem_read(o.base+0x6d220,9)),*bytes(o.m.mem_read(o.base+0x1d6cf8,16)))
        raw+=struct.pack('<9Q',*(v&h.MASK for v in struct.unpack('<9i',o.m.mem_read(o.base+0x74980,36))))
        raw+=bytes(o.m.mem_read(o.base+0x76fc0,72))+bytes(o.m.mem_read(o.base+0x74b10,72))
        raw+=struct.pack('<2Q',*(v&h.MASK for v in struct.unpack('<2i',o.m.mem_read(o.base+0x77354,8))))
        return raw+history_array(0x772e0)+history_array(0x77320)
    o.state=full_state
    def initialize_loop(m):
        sp=m.reg_read(o.x.UC_X86_REG_RSP);m.mem_write(sp,bytes(0x100));m.reg_write(o.x.UC_X86_REG_RSI,o.case['loop_hour'])
        m.mem_write(o.base+0x6d220,bytes((o.case['loop_mask']>>i)&1 for i in range(9)));m.mem_write(o.base+0x1d6cf8,bytes([255]*16))
        m.mem_write(o.base+0x74980,struct.pack('<9i',*[10+i for i in range(9)]));m.mem_write(o.base+0x76fc0,struct.pack('<9d',*[10.25+i for i in range(9)]));m.mem_write(o.base+0x74b10,struct.pack('<9d',*[-300.5-i for i in range(9)]))
        m.mem_write(o.base+0x77354,struct.pack('<2i',0,-1));place_history(1,o.case['history_series']&1,b'');place_history(2,(o.case['history_series']>>1)&1,b'')
    def selected(m,address,size,user):
        phase['value']='setup';setup.index=gate.PROFILE.index(address-o.base);setup.phase='profile';setup.written=set();setup.prep_calls=0;setup.after=o.base+setup.ctx_cfg['stops'][setup.index]+setup.call_size
    def history_resize(m,address,size,user):
        if o.sdk.get(address)!=46:return False
        off=m.reg_read(o.x.UC_X86_REG_RDX)-o.base
        if off not in [0x772e0,0x77320]:return False
        tape=o.tape;require(tape.block()==o.state(),'HISTORY_RESIZE_STATE');kind,*args=tape.take('i4Q');texts=[tape.text() for _ in range(4)];payload=tape.block();error,=tape.take('I');index=1 if off==0x772e0 else 2
        require(kind==55 and args[:3]==[index,m.reg_read(o.x.UC_X86_REG_R8)&0xffffffff,m.reg_read(o.x.UC_X86_REG_R9)&0xffffffff] and texts==[None]*4 and len(payload)>=8,'HISTORY_RESIZE_ARGS')
        flag,=struct.unpack_from('<Q',payload);place_history(index,flag,bytes(payload[8:]));m.reg_write(o.x.UC_X86_REG_RAX,args[3]);m.mem_write(o.base+0x1d6e10,struct.pack('<I',error));o.api_count+=1;return True
    def history_entry(m,address,size,user):phase['value']='evaluation';o.loop_history_calls+=1;o.history_return=struct.unpack('<Q',m.mem_read(m.reg_read(o.x.UC_X86_REG_RSP),8))[0]
    def history_returned(m,address,size,user):
        if address==o.history_return:o.history_return=0;phase['value']='setup'
    def finished(m,address,size,user):require(o.history_return==0,'HISTORY_ACTIVE_AT_END');o.loop_finished=True;o.done=True;o.terminal=0x1f501;m.emu_stop()
    for off in gate.PROFILE:o.m.hook_add(o.uc.UC_HOOK_CODE,selected,begin=o.base+off,end=o.base+off)
    o.m.hook_add(o.uc.UC_HOOK_CODE,history_entry,begin=o.base+0x2a1c0,end=o.base+0x2a1c0)
    o.m.hook_add(o.uc.UC_HOOK_CODE,history_returned,begin=o.base+0x1a68e,end=o.base+0x1f501)
    o.m.hook_add(o.uc.UC_HOOK_CODE,finished,begin=o.base+0x1f501,end=o.base+0x1f501)
    def sort(m,address,size,user):o.sort_visits+=1
    o.m.hook_add(o.uc.UC_HOOK_CODE,sort,begin=o.base+0x557f0,end=o.base+0x557f0)
    for offset in [0x308,0x311,0x326]:
        address=o.base+0x2a1c0+offset;require(bytes(o.m.mem_read(address,6))==bytes.fromhex('f2410f587500'),'HISTORY_ADD_CHANGED');o.m.hook_add(o.uc.UC_HOOK_CODE,types.MethodType(h.Native.addition,o),begin=address,end=address)
'''
source=source.replace(marker,extension+marker)
env=dict(q.__dict__,h=h,gate=gate);exec(compile(source,__file__,'exec'),env);original=env['original']
def identity(bot=3):
    current=q.identity();src=ROOT/'bot-cua-toi-3/source/MQL5'
    current['sources_sha256']={f.relative_to(src).as_posix():sha(f) for f in d.pub.closure(SCRIPT,src)}
    current['helpers_sha256'].update(h.identity(3)['helpers_sha256'])
    for path in [Path(__file__),Path(gate.__file__)]:current['helpers_sha256'][path.relative_to(ROOT).as_posix()]=sha(path)
    return current
source=q.source.replace('SetupEvaluationCheck','RealTradingLoopCheck').replace('setup-evaluation','real-trading-loop')
source=source.replace("o.setup.close();", "o.host.close();o.setup.close();")
source=source.replace("require(o.executed.get('evaluation',0)==len(rows),'EVALUATION_CALL_COUNT')", "require(o.total_loop_returns==o.executed.get('evaluation',0),'EVALUATION_RETURN_COUNT')")
source=source.replace('verified_snapshot_restores=o.observed_restores,','verified_snapshot_restores=o.observed_restores,native_strategy_returns=o.total_loop_returns,native_history_calls=o.total_history_calls,native_history_sort_calls=o.sort_visits,history_host_additions=o.host_additions,')
source=source.replace('multi-strategy loop,','dispatcher prefix/tail,')
exec(compile(source,__file__,'exec'),d.__dict__);d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,real_multi_strategy_loop=True,real_strategy_history=True,between_strategy_state_preserved=True)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
