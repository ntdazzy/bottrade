"""Compare one real bot3 profile/context/preparation/evaluation call per case.

generate | prepare|mql5(--build)|original|compare RUN. Uses one emulator and
the actual dispatcher call/return. Terminal replies are supplied; no live orders.
"""
import copy,hashlib,importlib.util,inspect,json,re,struct,sys,textwrap,types
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
e=module('joined3_observed','kiem-danh-gia-tra-ve-bot-3.py')
s=module('joined3_setup','kiem-nap-chien-luoc-bot-1-3.py')
chain,full,data=s.contract(3);Setup=s.original_class(3,chain,full)
d=e.d;require,sha=e.require,e.sha;BASE_IDENTITY=e.identity;BASE_CASES=d.cases;BASE_ENCODE=d.encode
TEMPLATE=e.SCRIPT;REAL_SETUP=TEMPLATE.with_name('Bot3StrategySetupCheck.mq5');SCRIPT=TEMPLATE.with_name('Bot3SetupEvaluationCheck.mq5')
def cases(bot=3):
    require(bot==3,'BOT3_ONLY');rows=[];seed=BASE_CASES(3)[3]
    for index,position,hl in [(i,0,hl) for i in range(9) for hl in [0,1]]+[(0,1,0),(0,2,0)]:
        c=copy.deepcopy(seed);c.update(id=len(rows),tag='real-setup-evaluation',caller_index=index,position=position,setup_hl=hl)
        row=dict(id=index,index=index,seed=0,randomization=0.,**{name:0. for name in data.DELTA_NAMES})
        c['setup']=row;c['setup_entry_enabled']=index+11;fx=s.fixture(row,9);magic=(fx['base_magic']+[1,5,8,2,9,12,13,14,15][index])&0xffffffff
        if magic>=0x80000000:magic-=0x100000000
        c.update(position_magic=magic,order_magic=magic,second_magic=magic,bid=2600.,ask=2600.25,high=[5000.]*16,low=[500.]*16);rows.append(c)
    for index in [0,2,3,8]:
        c=copy.deepcopy(next(c for c in rows if c['setup']['index']==index and c['setup_hl']==0));c.update(id=len(rows),tag='real-setup-deep-evaluation',setup_entry_enabled=1)
        c['active']['DaySwitch']=0;c['active']['PanelShow']=1;rows.append(c)
    for hl in [0,1]:
        for index in [2,3]:
            c=copy.deepcopy(next(c for c in rows if c['setup']['index']==index and c['setup_hl']==hl));c.update(id=len(rows),tag='randomized-high-low-setting')
            c['setup'].update(randomization=17.25,stop_delta=.125,seed=1);rows.append(c)
    return rows
def encode(rows,bot=3):return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(BASE_ENCODE([c],3)[12:]+data.encode([c['setup']])[12:]+struct.pack('<2i',c['setup_hl'],c['setup_entry_enabled']) for c in rows)
def render():
    code=TEMPLATE.read_text(encoding='utf-8-sig');real=REAL_SETUP.read_text(encoding='utf-8-sig')
    code=code.replace('count*22','count*24')
    prefix=real[real.index('union Bits'):real.index('double ExtraDouble')]
    names=('Bits ValueBits Sample CheckPoint Bid Ask Now Stops Freeze CheckDigits Fault SampleCount OrderHash ATRSymbolHash Calls PrintCalls ATRFrame ATRPeriod TextHash CombinedHash FXServiceHash FXPriceHash FXAccountReads FXPriceReads FXCurrency HashWord SetupAccount SetupClose Event FakeATR FakeCopy FakeTick FakeTime FakeDouble FakeInteger FakeLastError FakePrint FakeOpen').split()
    for name in sorted(names,key=len,reverse=True):prefix=re.sub(r'\b'+name+r'\b','S_'+name,prefix)
    prefix=prefix.replace('ArrayResize(target,S_SampleCount);','ArrayResize(target,S_SampleCount);')
    code=code.replace('#define GetLastError SourceError',prefix+'\n#define GetLastError SourceError',1)
    marker='#include "../../Include/bot-cua-toi-3/Bot3EvaluationWithDisplay.mqh"'
    require(code.count(marker)==1,'EVALUATION_INCLUDE');code=code.replace(marker,marker+'\n#include "../../Include/bot-cua-toi-3/Bot3EvaluationBridge.mqh"',1)
    declarations='''Bot3PreparationInputs S_Inputs;Bot3PreparationState S_Preparation;Bot3ProfileRuntimeState S_Profile;
Bot3StrategyContextInputs S_ContextInputs;Bot3StrategyContextState S_Context;
double S_ExtraDouble(const int id,const int j){return .5+(double)id*.125+(double)j*.25;}
int S_ExtraInt(const int id,const int j){return (id%2==0 ? 1 : -1)*(id+j+1);}
'''
    code=code.replace('Bot3DisplayState Display;int HistorySelected=-1;','Bot3DisplayState Display;int HistorySelected=-1;\n'+declarations,1)
    marker='for(int i=0;i<16;i++) PrefixData[i]=FileReadLong(file);'
    payload='int S_SetupId=FileReadInteger(file),S_SetupIndex=FileReadInteger(file);uint S_SetupSeed=(uint)FileReadInteger(file);Bot3ProfileAdjustments S_Adjustments;'
    payload+=''.join('S_Adjustments.'+n+'=FileReadDouble(file);' for n in ['randomization',*data.DELTA_NAMES])
    payload+='int S_SetupHL=FileReadInteger(file),S_EntryEnabled=FileReadInteger(file);'
    require(code.count(marker)==1,'SETUP_INPUTS');code=code.replace(marker,marker+payload,1)
    fixture=real[real.index('      Sample=2000.0'):real.index('      Bot3SetupStrategy(')]
    objects={'inputs':'S_Inputs','state':'S_Preparation','profile_state':'S_Profile','context_inputs':'S_ContextInputs','context_state':'S_Context','id':'S_SetupId','index':'S_SetupIndex','seed':'S_SetupSeed','ExtraDouble':'S_ExtraDouble','ExtraInt':'S_ExtraInt'}
    objects.update({name:'S_'+name for name in names})
    for old,new in sorted(objects.items(),key=lambda p:len(p[0]),reverse=True):fixture=re.sub(r'\b'+old+r'\b',new,fixture)
    for typ,name in [('Bot3PreparationInputs','S_Inputs'),('Bot3PreparationState','S_Preparation'),('Bot3ProfileRuntimeState','S_Profile'),('Bot3StrategyContextInputs','S_ContextInputs'),('Bot3StrategyContextState','S_Context')]:fixture=fixture.replace(typ+' '+name+';','')
    fixture+='      S_Inputs.native_6d2a3=(uchar)S_EntryEnabled;PanelManual=S_Inputs.native_1d7138;Prefix.management.high_low_eligible=(uchar)S_SetupHL;DoubleCast(casts,PanelManual);DoubleCast(casts,S_Inputs.native_6d408);\n'
    code=code.replace('Print("EVALUATION_CASE:",id);ResetLastError();',fixture+'\n      Print("EVALUATION_CASE:",id);ResetLastError();',1)
    start=code.index('Decision=Bot3EvaluateWithDisplay(');end=code.index(';int final_error=',start)
    old=code[start+len('Decision=Bot3EvaluateWithDisplay('):end-1];args=old.split(',')
    require(args[:3]==['Settings','State','InterestSettings'] and args[-1]=='Display','EVALUATOR_ARGUMENTS')
    # Match Bot3SetupAndEvaluate's preparation + evaluation signature.
    require(args[8:12]==['History','History','History','Execution'],'HISTORY_ARGUMENTS')
    joined=['(uint)S_SetupIndex','(uchar)1','S_Adjustments','S_Inputs','S_ContextInputs','S_Profile','S_Context','S_Preparation','Execution']+args[:11]+args[12:]
    for item in ['SpreadUnit','PendingEnabled','MaximumPending','CallerIndex']:joined.remove(item)
    code=code[:start]+'CallerIndex=(uint)S_SetupIndex;Decision=Bot3SetupAndEvaluate('+','.join(joined)+')'+code[end:]
    code=code.replace('double SpreadUnit,CurrentSpread;','double CurrentSpread;').replace('int PendingEnabled=0,MaximumPending=0,TotalCalls=0;','int TotalCalls=0;')
    for old,new in [('SpreadUnit','S_Preparation.unit'),('PendingEnabled','S_Preparation.native_6d520'),('MaximumPending','S_Preparation.native_6d550')]:code=re.sub(r'\b'+old+r'\b',new,code)
    # Identical complete synthetic bar series on both sides (repeat final bar).
    code=code.replace('shift>=0 && shift<16 ? HighValues[shift] : 0.','shift>=0 ? HighValues[MathMin(shift,15)] : 0.').replace('shift>=0 && shift<16 ? LowValues[shift] : 0.','shift>=0 ? LowValues[MathMin(shift,15)] : 0.')
    return '\n'.join(line.rstrip() for line in code.replace('bot3-observed-return','bot3-setup-evaluation').splitlines())+'\n'
def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'))
    import unicorn as uc
    phase={'value':'evaluation'};saved_hook=uc.Uc.hook_add
    def phase_hook(machine,kind,callback,*args,**kwargs):
        def dispatch(*values):
            if phase['value']=='evaluation':return callback(*values)
        return saved_hook(machine,kind,dispatch,*args,**kwargs)
    uc.Uc.hook_add=phase_hook
    try:o=e.original(3,casts)
    finally:uc.Uc.hook_add=saved_hook
    # Use the original runner underneath its isolated sentinel-return wrapper.
    run=inspect.getclosurevars(o.run).nonlocals['run']
    setup=Setup();setup.m=o.m;setup.x=o.x;setup.uc=o.uc;setup.owner=o
    setup.__class__=type('SharedSetup3',(setup.__class__,),{'cursor':property(lambda self:self.owner.cursor,lambda self,v:setattr(self.owner,'cursor',v))})
    source=textwrap.dedent(inspect.getsource(Setup.run));source=source[:source.index('    p=self.profiles[self.index];preloads=')].replace('def run(self,row):','def initialize(self,row):',1)
    begin=source.index('    self.cursor=0x70001000;');end=source.index('    for n,k,off in full.legacy.fields',begin)
    source=source[:begin]+"    self.allocs=self.frees=0;m,x=self.m,self.x;self.phase='idle'\n"+source[end:]
    env=dict(s.__dict__,chain=chain,full=full,bot=3);exec(compile(source,__file__,'exec'),env);setup.initialize=types.MethodType(env['initialize'],setup)
    prefix=inspect.getsource(Setup.prefix_visit);prefix=textwrap.dedent(prefix).replace("self.stopped=True;self.phase='done';m.emu_stop();return","self.stopped=True;self.phase='done';return")
    exec(compile(prefix,__file__,'exec'),env);setup.prefix_visit=types.MethodType(env['prefix_visit'],setup)
    for address in setup.apis:
        if not any(lo<=address<=hi for lo,hi,_ in o.m.mem_regions()):o.m.mem_map(address&~4095,4096)
        o.m.mem_write(address,b'\xc3')
    def service(m,address,size,user):
        if phase['value']=='setup':setup.call(m,address,size,user)
    for address in setup.apis:o.m.hook_add(o.uc.UC_HOOK_CODE,service,begin=address,end=address)
    def prep_visit(m,address,size,user):
        if phase['value']=='setup':setup.visit(m,address,size,user)
    def prefix_visit(m,address,size,user):
        if phase['value']=='setup':setup.prefix_visit(m,address,size,user)
    def stored(m,access,address,size,value,user):
        require(not address<=o.base+e.STATE<address+size,'CPU_CHANGED_PROTECTED_STATE')
        if phase['value']=='setup':setup.store(m,access,address,size,value,user)
    o.m.hook_add(o.uc.UC_HOOK_CODE,prep_visit,begin=o.base+0xe0c0,end=o.base+0xef3f)
    o.m.hook_add(o.uc.UC_HOOK_CODE,prefix_visit,begin=o.base+0x17f00,end=o.base+0x1fcf9)
    o.m.hook_add(o.uc.UC_HOOK_MEM_WRITE,stored)
    def guarded_entry(m,address,size,user):raise ValueError('AUTHORIZATION_OUTSIDE_JOINED_EVALUATOR')
    for off in [0xc30,0x61a0,0x485e0,0x55bc0]:o.m.hook_add(o.uc.UC_HOOK_CODE,guarded_entry,begin=o.base+off,end=o.base+off)
    for address in setup.nan.sites:
        def nan_call(m,address,size,user):
            if phase['value']=='setup':setup.nan.call(m,address,size,user)
        o.m.hook_add(o.uc.UC_HOOK_CODE,nan_call,begin=address,end=address)
    def entry(m,address,size,user):
        if not o.setup_started:
            o.setup_started=True;o.executed['evaluation']-=1;phase['value']='setup';row=o.case['setup'];setup.initialize(row)
            m.mem_write(o.base+0x1d6fa0,bytes([o.case['setup_hl']]))
            m.mem_write(o.base+0x6d2a3,bytes([o.case['setup_entry_enabled']]))
            # Only caller constant needed before the selected native profile.
            instruction=setup.instructions[o.base+0x1a7d7];require(instruction.mnemonic=='movabs' and instruction.op_str=='r12, '+hex(o.base+0x5c0),'CALLER_PRELOAD_CHANGED')
            m.reg_write(o.x.UC_X86_REG_R12,o.base+0x5c0);m.reg_write(o.x.UC_X86_REG_RSP,0x5001e000)
            m.mem_write(o.base+0x6d220,bytes([1]*9));m.mem_write(o.base+0x1d6e10,bytes(4));setup.phase='profile';setup.written=set();setup.stopped=False;setup.after=o.base+setup.ctx_cfg['stops'][setup.index]+setup.call_size
            m.reg_write(o.x.UC_X86_REG_RIP,o.base+int(setup.profiles[setup.index]['start_rva'],16))
        else:
            require(phase['value']=='setup' and setup.phase=='done' and setup.prep_calls==1 and setup.error==0,'PREPARATION_NOT_COMPLETE')
            require(all(getattr(o,n) for n in ['seeded','friday_seeded','wide_seeded','restore_seeded','limit_seeded','entry_seeded','loop_seeded','active_seeded','prepared']),'EVALUATOR_WOULD_RESEED')
            phase['value']='evaluation';o.executed['evaluation']+=1;o.join_sp=m.reg_read(o.x.UC_X86_REG_RSP);o.join_return=struct.unpack('<Q',m.mem_read(o.join_sp,8))[0];o.join_registers={n:m.reg_read(getattr(o.x,'UC_X86_REG_'+n)) for n in e.SAVED}
            require(o.join_return in [o.base+x for x in [0x1b012,0x1c15c,0x1ca00,0x1b8c6,0x1daf5,0x1d281,0x1ec16,0x1f4ab,0x1e373]],'EVALUATOR_CALLER_CHANGED')
    def returned(m,address,size,user):
        if address!=o.join_return:return
        require(m.reg_read(o.x.UC_X86_REG_RSP)==o.join_sp+8 and all(m.reg_read(getattr(o.x,'UC_X86_REG_'+n))==v for n,v in o.join_registers.items()),'EVALUATOR_CALLER_NOT_RESTORED')
        require(o.destructors==8 and o.returns==1,'EVALUATOR_EPILOGUE_CHANGED');o.join_returned=True;m.emu_stop()
    o.m.hook_add(o.uc.UC_HOOK_CODE,entry,begin=o.base+0x20ef0,end=o.base+0x20ef0)
    o.m.hook_add(o.uc.UC_HOOK_CODE,returned,begin=o.base+0x1a68e,end=o.base+0x1f501)
    def joined(c,tape):
        o.setup_started=o.join_returned=False;o.join_return=0;phase['value']='evaluation'
        result=run(c,tape);require(o.join_returned,'EVALUATOR_NOT_RETURNED');require(bytes(o.m.mem_read(o.base+e.STATE,1))==b'\1','OBSERVED_STATE_CHANGED');o.return_checks.append(dict(case=c['id'],string_cleanups=8,saved_registers=15,stack_restored=True));return result
    o.run=joined;o.setup=setup;return o
def identity(bot=3):
    current=BASE_IDENTITY(3);src=ROOT/'bot-cua-toi-3/source/MQL5'
    current['sources_sha256']={p.relative_to(src).as_posix():sha(p) for p in d.pub.closure(SCRIPT,src)}
    current['helpers_sha256'].update(s.identity(3,chain)['helpers_sha256'])
    for p in [Path(__file__),TEMPLATE,REAL_SETUP]:current['helpers_sha256'][p.relative_to(ROOT).as_posix()]=sha(p)
    return current
source=e.source.replace('ObservedEvaluationReturnCheck','SetupEvaluationCheck').replace('observed-return','setup-evaluation')
source=source.replace("require(tape.pos==len(tape.raw),'TAPE_TRAILING')","o.setup.close();require(tape.pos==len(tape.raw),'TAPE_TRAILING')")
source=source.replace("require(all(o.executed.get(k,0)>0 for k in ['evaluation','buy_manager','sell_manager','modify','close','send','table_cleanup']) and o.display_calls>0 and o.results_cleanup_calls>0,'UNEXECUTED_CHILD')","require(o.executed.get('evaluation',0)==len(rows),'EVALUATION_CALL_COUNT')")
source=source.replace('strategy setup/loop,','multi-strategy loop,')
exec(compile(source,__file__,'exec'),d.__dict__);d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,setup_evaluator_same_memory=True,native_profile_context_preparation_executed=True,no_reseed_after_preparation=True,caller_constant_preloads_supplied=True)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
