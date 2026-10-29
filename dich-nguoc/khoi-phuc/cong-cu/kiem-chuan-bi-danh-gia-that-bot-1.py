"""Compare real bot1 profile/context/preparation -> evaluator and native caller return.

generate | prepare|mql5(--build)|original|compare RUN. Terminal replies are supplied;
all business bodies execute in the same emulator without reseeding after preparation.
Each case has one strategy; the multi-strategy history loop and full EA remain separate.
"""
import ast,copy,hashlib,importlib.util,inspect,json,mmap,re,shutil,struct,subprocess,sys,types
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    s=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
e=module('joined_observed_eval','kiem-danh-gia-trang-thai-goc-bot-1.py')
p=module('joined_real_setup','kiem-vong-chuan-bi-that-bot-1.py')
require=e.require;d=e.d;sha=e.sha;BASE_ENCODE=d.encode
SCRIPT=ROOT/'bot-cua-toi-1/source/MQL5/Scripts/bot-cua-toi-1/Bot1SetupEvaluationCheck.mq5'

def stream_sha(path):
    digest=hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda:source.read(8*1024*1024),b''):digest.update(block)
    return digest.hexdigest()

def copy_stream(source,target):
    with source.open('rb') as reader,target.open('xb') as writer:shutil.copyfileobj(reader,writer,8*1024*1024)

def compress_folder(path):
    result=subprocess.run(['compact.exe','/C','/I','/Q',str(path)],capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW)
    require(result.returncode==0,'OUTPUT_COMPRESSION_FAILED')

class MappedTape(d.Reader):
    def __init__(self,path):
        with path.open('rb') as source:self.mapping=mmap.mmap(source.fileno(),0,access=mmap.ACCESS_READ)
        super().__init__(self.mapping)
    def block(self):
        size,=self.take('i');require(0<=size<=len(self.raw)-self.pos,'TAPE_BLOCK_OUTSIDE_FILE')
        start=self.pos;self.pos+=size;return self.raw[start:self.pos]
    def close(self):self.raw.release();self.mapping.close()

sha=stream_sha


GEN_SOURCE=ROOT/'bot-cua-toi-1/source/MQL5/Scripts/bot-cua-toi-1'
TEMPLATE=GEN_SOURCE/'Bot1ObservedEvaluationCheck.mq5'
REAL_SETUP=GEN_SOURCE/'Bot1RealSetupLoopCheck.mq5'
def setup_prefix(real):
    start=real.index('union Bits')
    end=real.index('#define GetLastError',start)
    block=real[start:end]
    names=('Bits ValueBits Sample CheckPoint Bid Ask Now Stops Freeze CheckDigits Fault SampleCount '
           'OrderHash ATRSymbolHash Calls PrintCalls ATRFrame ATRPeriod TextHash CombinedHash FXServiceHash FXPriceHash '
           'FXAccountReads FXPriceReads FXCurrency HashWord SetupAccount SetupClose Event FakeATR FakeCopy FakeTick '
           'FakeTime FakeDouble FakeInteger FakeLastError FakePrint').split()
    import re
    finish=real.index('#undef SymbolInfoInteger',end)
    finish=real.index('\n',finish)+1
    block=block+real[end:finish]
    for name in sorted(names,key=len,reverse=True):
        block=re.sub(r'\b'+name+r'\b','S_'+name,block)
    return block

def setup_fixture(real):
    start=real.index('      Sample=2000.0+id*.5;')
    end=real.index('      int mask=',start)
    block=real[start:end]
    import re
    for old,new in [('LoopInputs','S_Inputs'),('LoopProfile','S_Profile'),('LoopPreparation','S_Preparation'),('LoopContext','S_Context'),('context_inputs','S_ContextInputs'),('id','S_SetupId'),('index','S_SetupIndex'),('seed','S_SetupSeed'),('Sample','S_Sample'),('CheckPoint','S_CheckPoint'),('CheckDigits','S_CheckDigits'),('Bid','S_Bid'),('Ask','S_Ask'),('Now','S_Now'),('Stops','S_Stops'),('Freeze','S_Freeze'),('SampleCount','S_SampleCount'),('Calls','S_Calls'),('PrintCalls','S_PrintCalls'),('OrderHash','S_OrderHash'),('ATRFrame','S_ATRFrame'),('ATRPeriod','S_ATRPeriod'),('ATRSymbolHash','S_ATRSymbolHash'),('FXCurrency','S_FXCurrency'),('FXAccountReads','S_FXAccountReads'),('FXPriceReads','S_FXPriceReads'),('CombinedHash','S_CombinedHash'),('FXServiceHash','S_FXServiceHash'),('FXPriceHash','S_FXPriceHash')]:
        block=re.sub(r'\b'+old+r'\b',new,block)
    block=block.replace('Bot1StrategyContextInputs S_ContextInputs;ZeroMemory(S_ContextInputs);','ZeroMemory(S_ContextInputs);')
    block=block.replace('Bot1ProfileAdjustments adjustments;','')
    block=block.replace('ZeroMemory(S_Preparation);ArrayInitialize(S_Calls,0);S_PrintCalls=0;S_OrderHash=', 'ZeroMemory(S_Preparation);S_OrderHash=')
    block=re.sub(r'\bExtraDouble\b','S_ExtraDouble',block)
    block=re.sub(r'\bExtraInt\b','S_ExtraInt',block)
    return block

def render():
    code=TEMPLATE.read_text(encoding='utf-8-sig')
    code=code.replace('#property strict','#property strict\ndouble BrokerFunds,BrokerFree,BrokerRequired;int BrokerCalcOk,BrokerError;',1)
    code=code.replace('FileWriteInteger(casts,magic);FileWriteInteger(casts,version);FileWriteInteger(casts,count*22);',
                      'FileWriteInteger(casts,magic);FileWriteInteger(casts,version);FileWriteInteger(casts,count*24);')
    real=REAL_SETUP.read_text(encoding='utf-8-sig')
    marker='#define GetLastError SourceError'
    code=code.replace(marker,setup_prefix(real)+'\n'+marker,1)
    marker='#include "../../Include/bot-cua-toi-1/Bot1EvaluationWithDisplay.mqh"'
    bridge='#include "../../Include/bot-cua-toi-1/Bot1EvaluationBridge.mqh"'
    code=code.replace(marker,marker+'\n'+bridge,1)
    # Add setup payload immediately after the verified 16-word PrefixData read.
    needle='for(int i=0;i<16;i++) PrefixData[i]=FileReadLong(file);'
    payload=('int S_SetupId=FileReadInteger(file),S_SetupIndex=FileReadInteger(file),S_SetupHl=FileReadInteger(file);'
             'uint S_SetupSeed=(uint)FileReadInteger(file);'
             'Bot1ProfileAdjustments S_Adjustments;S_Adjustments.randomization=FileReadDouble(file);'
             'S_Adjustments.price_delta=FileReadDouble(file);S_Adjustments.stop_delta=FileReadDouble(file);'
             'S_Adjustments.target_delta=FileReadDouble(file);S_Adjustments.trail_delta=FileReadDouble(file);'
             'BrokerFunds=FileReadDouble(file);BrokerFree=FileReadDouble(file);BrokerRequired=FileReadDouble(file);BrokerCalcOk=FileReadInteger(file);BrokerError=FileReadInteger(file);')
    if needle not in code: raise RuntimeError('PREFIX_PAYLOAD_ANCHOR_NOT_FOUND')
    code=code.replace(needle,needle+payload,1)
    # Setup objects are persistent across the single setup/evaluation call.
    needle='Bot1DisplayState Display;int HistorySelected=-1;'
    decl=('Bot1PreparationInputs S_Inputs;Bot1StrategyContextInputs S_ContextInputs;'
          'Bot1ProfileRuntimeState S_Profile;Bot1StrategyContextState S_Context;'
          'Bot1PreparationState S_Preparation;')
    extra=real[real.index('double ExtraDouble'):real.index('int OnStart')]
    import re
    for old,new in [('ExtraDouble','S_ExtraDouble'),('ExtraInt','S_ExtraInt'),('id','S_SetupId')]:
        extra=re.sub(r'\b'+old+r'\b',new,extra)
    code=code.replace(needle,needle+'\n'+decl+'\n'+extra,1)
    # Initialize the setup contract from the same deterministic fixture shape
    # used by the verified real setup loop.
    needle='ResetLastError();\n      RecordFinal=false;'
    fixture=setup_fixture(real)
    fixture += 'S_Inputs.native_62268=1;S_Inputs.omit_real_sl_tp=(uchar)(S_SetupId%2);S_Inputs.virtual_stops=(uchar)(S_SetupId%2);'
    fixture += ('      PanelMode=(int)S_Inputs.native_6a748;PanelTradeRisk=S_Inputs.native_6a750;PanelBalanceStep=(int)S_Inputs.native_6a768;'
                'SignedCast(casts,PanelBalanceStep);DoubleCast(casts,PanelTradeRisk);')
    if needle not in code: raise RuntimeError('EVALUATION_ANCHOR_NOT_FOUND')
    code=code.replace(needle,fixture+needle,1)
    old='Decision=Bot1EvaluateWithDisplay(Settings,State,InterestSettings,InterestState,CpiSettings,CpiState,Events,Cached,History,History,History,Execution,Selection,Friday,FridayClosed,SpreadSettings,SpreadUnit,CurrentSpread,Queue,Restore,PendingEnabled,MaximumPending,LevelSettings,CallerIndex,CurrentIndex,BarTimes,CachedUpper,CachedLower,LoopSettings,LoopState,VolumeSettings,VolumeState,false,VolumePeak,VolumeTime,VolumeLastCheck,VolumeLastDeal,VolumeSuffix,Volumes,PanelShow,PanelTester,PanelMode,PanelTradeRisk,PanelBalanceStep,DaySwitch,ChangePercent,PreviousBalance,Prefix,PrefixState,Display);'
    new=('CallerIndex=(uint)S_SetupIndex;'
         'Decision=Bot1SetupAndEvaluate((uint)S_SetupIndex,(S_SetupHl!=0),S_Adjustments,S_Inputs,S_ContextInputs,S_Profile,S_Context,S_Preparation,Execution,'
         'Settings,State,InterestSettings,InterestState,CpiSettings,CpiState,Events,Cached,History,History,History,Selection,Friday,FridayClosed,'
         'SpreadSettings,CurrentSpread,Queue,Restore,LevelSettings,CurrentIndex,BarTimes,CachedUpper,CachedLower,'
         'LoopSettings,LoopState,VolumeSettings,VolumeState,false,VolumePeak,VolumeTime,VolumeLastCheck,VolumeLastDeal,VolumeSuffix,Volumes,PanelShow,PanelTester,'
         'PanelMode,PanelTradeRisk,PanelBalanceStep,DaySwitch,ChangePercent,PreviousBalance,Prefix,PrefixState,Display);')
    if old not in code: raise RuntimeError('EVALUATOR_CALL_NOT_FOUND')
    code=code.replace(old,new,1)
    code=code.replace('double SpreadUnit,CurrentSpread;','double CurrentSpread;')
    code=code.replace('int PendingEnabled=0,MaximumPending=0,TotalCalls=0;','int TotalCalls=0;')
    import re
    code=re.sub(r'\bSpreadUnit\b','S_Preparation.unit',code)
    code=re.sub(r'\bPendingEnabled\b','S_Preparation.native_62428',code)
    code=re.sub(r'\bMaximumPending\b','S_Preparation.native_62458',code)
    code=code.replace('string folder="bot1-observed-evaluation\\\\"+CheckRun+"\\\\";', 'string folder="bot1-setup-evaluation\\\\"+CheckRun+"\\\\";',1)
    code=code.replace('shift>=0 && shift<16 ? HighValues[shift] : 0.', 'shift>=0 ? HighValues[MathMin(shift,15)] : 0.')
    code=code.replace('shift>=0 && shift<16 ? LowValues[shift] : 0.', 'shift>=0 ? LowValues[MathMin(shift,15)] : 0.')
    code=code.replace('(property==SYMBOL_BID ? 100. : 101.)', '(property==SYMBOL_BID ? Number((ulong)WideData[8]) : Number((ulong)WideData[7]))')
    code=code.replace('property==ACCOUNT_EQUITY ? 11000. : 10000.', 'property==ACCOUNT_MARGIN_FREE ? BrokerFree : BrokerFunds')
    code=code.replace('Begin();margin=100.;uint error=SourceError();Header(42,(ulong)type,Bits(volume),Bits(price),1,', 'Begin();margin=BrokerRequired;SetSdkError(BrokerError);uint error=SourceError();Header(42,(ulong)type,Bits(volume),Bits(price),(ulong)BrokerCalcOk,')
    code=code.replace('Word(Bits(margin));FileWriteInteger(TapeFile,(int)error);return true;', 'Word(Bits(margin));FileWriteInteger(TapeFile,(int)error);return BrokerCalcOk!=0;')
    return '\n'.join(line.rstrip() for line in code.splitlines())+'\n'

def cases(bot=1):
    rows=[];seed=e.cases(1)[3]
    for index in range(8):
        for position in [0,1,2]:
            c=copy.deepcopy(seed);c.update(id=len(rows),caller_index=index,position=position)
            c['setup']=copy.deepcopy(p.data.cases()[48+index]);c['setup'].update(id=c['id'],index=index)
            fx=p.setup.fixture(c['setup'],8);magic=(fx['base_magic']+index+1)&0xffffffff
            if magic>=0x80000000:magic-=0x100000000
            c.update(position_magic=magic,order_magic=magic,second_magic=magic,bid=2600.,ask=2600.25,high=[5000.]*16,low=[500.]*16)
            rows.append(c)
    c=copy.deepcopy(rows[0]);c.update(id=len(rows),tag='no-entry-prices',high=[2600.25]*16,low=[2600.]*16);rows.append(c)
    for name,accepted,errors in [('retry-entry-market-closed',[0,1,1],[132,0,0]),('rejected-entry-stops',[0,0,0],[130,130,130])]:
        c=copy.deepcopy(rows[0]);c.update(id=len(rows),tag=name,accepted=0,accepted_replies=accepted,error_replies=errors);rows.append(c)
    for c in rows:c.update(funds=1000000.,free=1000000.,required=100.,calc_ok=1,margin_error=0)
    for name,changes in [('low-entry-equity',dict(funds=1.)),('low-entry-free-margin',dict(free=1.)),('margin-calculation-fails',dict(calc_ok=0,margin_error=4501)),('insufficient-entry-margin',dict(required=1000001.,margin_error=4501))]:
        c=copy.deepcopy(rows[0]);c.update(id=len(rows),tag=name,**changes);rows.append(c)
    return rows
def encode(rows,bot=1):
    return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(BASE_ENCODE([c],1)[12:]+p.data.encode([c['setup']])[12:]+struct.pack('<3d2i',c['funds'],c['free'],c['required'],c['calc_ok'],c['margin_error']) for c in rows)

def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'))
    import unicorn as uc
    phase={'value':'evaluation'}
    saved_hook=uc.Uc.hook_add
    def mixed_print(m,address,size,user):
        if o.sdk.get(address)!=10 or m.reg_read(o.x.UC_X86_REG_RDX)!=2:return False
        count=m.reg_read(o.x.UC_X86_REG_R8);sp=m.reg_read(o.x.UC_X86_REG_RSP)
        tags=[m.reg_read(o.x.UC_X86_REG_R9)&0xffffffff]+[struct.unpack('<I',m.mem_read(sp+32+16*i,4))[0] for i in range(1,count)]
        if tags not in [[0x590008]*3+[0x520004],[0x590008]*3+[0x580007]+[0x590008]*3+[0x520004]]:return False
        r=o.tape;require(r.block()==o.state(),'MARGIN_PRINT_STATE');kind,*args=r.take('i4Q');texts=[r.text() for _ in range(4)];payload=r.block();error,=r.take('I')
        if count==4:require(kind==53 and not payload,'MARGIN_CALC_PRINT');expected=texts[:3]+[args[0]&0xffffffff]
        else:
            more=d.Reader(payload);expected=texts[:3]+[args[0],texts[3],more.text(),more.text(),args[1]&0xffffffff]
            require(kind==54 and more.pos==len(more.raw),'MARGIN_FUNDS_PRINT')
        actual=[]
        for i,tag in enumerate(tags):
            value=struct.unpack('<Q',m.mem_read(sp+40+16*i,8))[0]
            actual.append(o.read_text(value) if tag==0x590008 else value&0xffffffff if tag==0x520004 else value)
        require(actual==expected,'MARGIN_PRINT_ARGUMENTS '+str((o.case['id'],actual,expected)))
        m.mem_write(o.base+o.nfp['error'],struct.pack('<I',error));o.api_count+=1;return True
    def phase_hook(machine,kind,callback,*args,**kwargs):
        def dispatch(*values):
            if phase['value']=='evaluation':
                if callback.__name__=='call' and mixed_print(*values):return
                result=callback(*values)
                if callback.__name__=='call' and o.sdk.get(values[1]) in [21,30]:sent(*values)
                return result
        return saved_hook(machine,kind,dispatch,*args,**kwargs)
    factory=inspect.getsource(e.BASE_ORIGINAL)
    stop='self.entry_decision=2 if self.saw_new_bar else 1 if self.display_entered else 0;self.terminal=rva;self.done=True;m.emu_stop();return'
    require(factory.count(stop)==1,'DISPLAY_STOP_PATTERN')
    factory=factory.replace(stop,stop.replace('m.emu_stop();',''))
    exec(compile(factory,__file__,'exec'),d.__dict__);e.BASE_ORIGINAL=d.original
    uc.Uc.hook_add=phase_hook
    try:o=e.original(1,casts)
    finally:uc.Uc.hook_add=saved_hook
    setup=p.Native();setup.m=o.m;setup.x=o.x;setup.uc=o.uc
    # Both stages allocate strings from the same already-mapped heap.
    setup.owner=o
    setup.__class__=type('SharedSetup',(setup.__class__,),{'cursor':property(lambda self:self.owner.cursor,lambda self,value:setattr(self.owner,'cursor',value))})
    source=p.initialize
    begin=source.index('    self.cursor=0x70001000;');end=source.index('    for n,k,off in full.legacy.fields',begin)
    source=source[:begin]+"    m,x=self.m,self.x;self.phase='idle';self.allocs=self.frees=0\n"+source[end:]
    env=dict(p.env);exec(compile(source,__file__,'exec'),env)
    setup.initialize=types.MethodType(env['initialize'],setup)
    def setup_service(m,address,size,user):
        if phase['value']=='setup':setup.call(m,address,size,user)
    for address in setup.apis:
        if not any(lo<=address<=hi for lo,hi,_ in o.m.mem_regions()):o.m.mem_map(address&~4095,4096)
        o.m.mem_write(address,b'\xc3')
        o.m.hook_add(o.uc.UC_HOOK_CODE,setup_service,begin=address,end=address)
    def setup_visit(m,address,size,user):
        if phase['value']=='setup':setup.visit(m,address,size,user)
    def setup_prefix(m,address,size,user):
        if phase['value']=='setup':setup.prefix_visit(m,address,size,user)
    def setup_write(m,access,address,size,value,user):
        if phase['value']=='setup':setup.store(m,access,address,size,value,user)
    o.m.hook_add(o.uc.UC_HOOK_CODE,setup_visit,begin=o.base+0x7500,end=o.base+0x831d)
    o.m.hook_add(o.uc.UC_HOOK_CODE,setup_prefix,begin=o.base+0x10f60,end=o.base+0x173e4)
    o.m.hook_add(o.uc.UC_HOOK_MEM_WRITE,setup_write)
    def protected_entry(m,address,size,user):raise ValueError('AUTHORIZATION_OUTSIDE_SETUP_EVALUATOR')
    def protected_write(m,access,address,size,value,user):
        require(not any(address<=o.base+off<address+size for off in e.PROTECTED),'CPU_CHANGED_PROTECTED_STATE')
    for off in [0xc30,0x5880,0x3d6c0,0x4d260]:o.m.hook_add(o.uc.UC_HOOK_CODE,protected_entry,begin=o.base+off,end=o.base+off)
    o.m.hook_add(o.uc.UC_HOOK_MEM_WRITE,protected_write)
    request_fields={f['name']:f for f in json.loads(d.base.LAYOUT.read_text())['layouts']['request']['fields']}
    o.send_actions=[];o.send_counts={}
    def sent(m,address,size,user):
        if phase['value']!='evaluation':return
        request=m.reg_read(o.x.UC_X86_REG_RDX);require(request==o.base+o.nfp['request'],'OBSERVED_SEND_REQUEST')
        values={name:struct.unpack('<'+request_fields[name]['kind'],m.mem_read(request+request_fields[name]['offset'],struct.calcsize('<'+request_fields[name]['kind'])))[0] for name in ['action','type']}
        accepted=bool(m.reg_read(o.x.UC_X86_REG_RAX)&255);count=o.send_counts.get(o.case['id'],0)
        require(accepted==bool(o.case['accepted_replies'][min(count,2)]),'SEND_REPLY_OBSERVER_ORDER')
        o.send_counts[o.case['id']]=count+1
        o.send_actions.append(dict(case=o.case['id'],accepted=accepted,**values))
    saved=['RBX','RBP','RDI','RSI','R12','R13','R14','R15']+['XMM'+str(i) for i in range(6,13)]
    def entry(m,address,size,user):
        if not o.setup_started:
            o.setup_started=True;o.executed['evaluation']-=1;phase['value']='setup';row=o.case['setup'];setup.initialize(row);setup.row=dict(row,effect_call=0)
            for off,value in [(0x62268,1),(0x6a5e0,row['id']%2),(0x6a600,row['id']%2)]:m.mem_write(o.base+off,bytes([value]))
            for i in range(8):m.mem_write(o.base+0x6a580+8*i,bytes([int(i==row['index'])]))
            m.mem_write(o.base+0x6a410,bytes(4))
            m.reg_write(o.x.UC_X86_REG_RBP,o.base+0x5c0);m.reg_write(o.x.UC_X86_REG_RSI,0)
            m.reg_write(o.x.UC_X86_REG_RIP,o.base+0x12424)
        elif phase['value']=='setup':
            require(setup.phase=='after-prepare' and setup.prep_calls==1,'SETUP_NOT_COMPLETE')
            require(all(getattr(o,n) for n in ['seeded','friday_seeded','wide_seeded','restore_seeded','limit_seeded','entry_seeded','loop_seeded','active_seeded','prepared']),'EVALUATOR_FIXTURE_WOULD_RESET_PREPARATION')
            phase['value']='evaluation';o.executed['evaluation']+=1
            o.join_sp=m.reg_read(o.x.UC_X86_REG_RSP);o.join_return=struct.unpack('<Q',m.mem_read(o.join_sp,8))[0]
            require(o.join_return in [o.base+x for x in [0x12f51,0x13868,0x14089,0x1478d,0x14eae,0x157ba,0x15e9a,0x166dc]],'BAD_EVALUATOR_CALLER')
            o.join_registers={n:m.reg_read(getattr(o.x,'UC_X86_REG_'+n)) for n in saved}
    def returned(m,address,size,user):
        if address!=getattr(o,'join_return',0):return
        require(m.reg_read(o.x.UC_X86_REG_RSP)==o.join_sp+8,'EVALUATOR_STACK_CHANGED')
        require(all(m.reg_read(getattr(o.x,'UC_X86_REG_'+n))==v for n,v in o.join_registers.items()),'EVALUATOR_REGISTER_CHANGED')
        o.join_returned=True;m.emu_stop()
    o.m.hook_add(o.uc.UC_HOOK_CODE,entry,begin=o.base+0x18aa0,end=o.base+0x18aa0)
    o.m.hook_add(o.uc.UC_HOOK_CODE,returned,begin=o.base+0x12424,end=o.base+0x16730)
    run=o.run
    def joined(c,tape):
        o.setup_started=False;o.join_returned=False;o.join_return=0;phase['value']='evaluation'
        result=run(c,tape)
        require(o.join_returned,'EVALUATOR_DID_NOT_RETURN_TO_DISPATCHER')
        return result
    o.run=joined;o.setup=setup;return o

def identity(bot=1):
    current=e.identity(1);src=ROOT/'bot-cua-toi-1/source/MQL5'
    current['sources_sha256']={f.relative_to(src).as_posix():sha(f) for f in d.pub.closure(SCRIPT,src)}
    current['helpers_sha256'].update(p.identity()['helpers_sha256'])
    for file in [Path(__file__),TEMPLATE,REAL_SETUP]:current['helpers_sha256'][file.relative_to(ROOT).as_posix()]=sha(file)
    return current

runner=(ROOT/'cong-cu/kiem-danh-gia-co-thong-ke-bot-1-3.py').read_text(encoding='utf-8-sig')
node=next(n for n in ast.parse(runner).body if isinstance(n,ast.FunctionDef) and n.name=='main')
source=ast.get_source_segment(runner,node).replace("p.add_argument('bot',type=int,choices=[1,3]);","p.set_defaults(bot=1);")
source=source.replace('EvaluationWithDisplayCheck','SetupEvaluationCheck').replace('evaluation-display','setup-evaluation')
source=source.replace("folder.mkdir(parents=True,exist_ok=False);", "folder.mkdir(parents=True,exist_ok=False);compress_folder(folder);")
source=source.replace("files.mkdir(parents=True,exist_ok=False);shutil.copyfile(folder/'cases.bin',files/'cases.bin')", "files.mkdir(parents=True,exist_ok=False);compress_folder(files);copy_stream(folder/'cases.bin',files/'cases.bin')")
source=source.replace("with (folder/n).open('xb') as f:f.write((files/n).read_bytes())", "copy_stream(files/n,folder/n)")
source=source.replace("tape=Reader((folder/'sdk-tape.bin').read_bytes())", "tape=MappedTape(folder/'sdk-tape.bin')")
source=source.replace("require(tape.pos==len(tape.raw),'TAPE_TRAILING')", "require(tape.pos==len(tape.raw),'TAPE_TRAILING');o.tape.raw.release();tape.close()")
source=source.replace("require(all(o.executed.get(k,0)>0 for k in ['evaluation','buy_manager','sell_manager','modify','close','send','table_cleanup']) and o.display_calls>0 and o.results_cleanup_calls>0,'UNEXECUTED_CHILD')","require(o.join_returned,'JOIN_NOT_RETURNED')")
source=source.replace('sdk_calls=calls,parent_instructions=', 'sdk_calls=calls,native_send_actions=o.send_actions,verified_snapshot_restores=o.observed_restores,native_preparation_calls=len(rows),native_caller_returns=len(rows),parent_instructions=')
source=source.replace("require(o.join_returned,'JOIN_NOT_RETURNED')", "require(o.join_returned,'JOIN_NOT_RETURNED');require(all(any(s['action']==5 and s['type']==kind for s in o.send_actions) for kind in [4,5]),'NEW_ENTRY_DIRECTION_NOT_EXECUTED')")
source=source.replace('Native entry through management and all following active branches. Terminal replies and initial configuration supplied. Closed-history display and hourly cleanup included; initialization/lifecycle, all branch/error coverage, rendered UI and complete paired EA run remain excluded.', 'Real profile, context, preparation and evaluator on the same memory; native return restores caller stack/registers. Synthetic price histories repeat their last supplied bar beyond index 15. Entry/no-entry, existing buy/sell positions and supplied send failures are included. Preparation service traces have separate component evidence. Multi-strategy history loop, all branch/error coverage, initialization, rendered UI and paired complete EAs remain excluded.')
exec(compile(source,__file__,'exec'),d.__dict__)
d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.sha=stream_sha;d.MappedTape=MappedTape;d.copy_stream=copy_stream;d.compress_folder=compress_folder
d.SCOPE=dict(d.SCOPE,setup_evaluator_same_memory=True,native_profile_context_preparation_executed=True,
 native_evaluator_returned_to_caller=True,no_reseed_after_preparation=True,full_history_loop=False,full_ea=False)
for key in ['native_evaluator_entry_to_entry_loop_continuous','native_closed_history_executed','native_hourly_results_cleanup_executed','final_display_excluded']:d.SCOPE.pop(key,None)
if __name__=='__main__':
    try:
        if len(sys.argv)>1 and sys.argv[1]=='generate':
            code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
            if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
            print(SCRIPT)
        else:d.main()
    except Exception as error:
        print(json.dumps(dict(error=type(error).__name__,detail=str(error))));raise SystemExit(1)
