"""Compare bot3 evaluation through native cleanup/return with observed state.

generate | prepare|mql5(--build)|original|compare RUN.
Authorization helpers are guarded; the captured 744b0 byte remains unchanged.
This checks the business evaluator, not authorization, a strategy loop or EA.
"""
import hashlib,importlib.util,inspect,json,mmap,shutil,struct,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];BASE=0x17156250000;STATE=0x744b0
CAPTURE=ROOT/'bot-cua-toi-3/bang-chung/captures/luot-20261023-r1'
RUN=ROOT/'bot-cua-toi-3/bang-chung/luot-20261023-r1'
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
d=module('bot3_return_display','kiem-danh-gia-co-thong-ke-bot-1-3.py');require=d.require
TEMPLATE=ROOT/'bot-cua-toi-3/source/MQL5/Scripts/bot-cua-toi-3/Bot3EvaluationWithDisplayCheck.mq5'
SCRIPT=TEMPLATE.with_name('Bot3ObservedEvaluationReturnCheck.mq5')
def sha(path):
    digest=hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda:stream.read(8*1024*1024),b''):digest.update(block)
    return digest.hexdigest()
def provenance():
    read=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
    cap=read(CAPTURE/'capture.json');record=read(RUN/'capture-run.json');engine=read(RUN/'engine-observed.json');jobs=read(RUN/'jobs.json');result=read(RUN/'ket-qua-chay.jsonl')
    require(cap['pid']==record['tester_pid']==engine['pid'],'CAPTURE_PROCESS_LINK')
    require(record['source_sha256']==result['expert_sha256']=='ee063d3d87490afe24e2f4ce85f6b05659320e297b102efd70207f71ca2feb83','CAPTURE_EX5_LINK')
    require(sha(Path(record['source']))==record['source_sha256'],'ORIGINAL_EX5_CHANGED')
    require(record['tester_sha256']==engine['engine_sha256']==result['tester_sha256'] and record['engine_base']==engine['engine_base'],'CAPTURE_ENGINE_LINK')
    require(jobs==[record['job']]==[result['job']] and result['demo_confirmed'] and result['login_confirmed'],'CAPTURE_JOB_LINK')
    inputs=[CAPTURE/'capture.json']+[RUN/n for n in ['capture-run.json','engine-observed.json','jobs.json','ket-qua-chay.jsonl']]
    observed=None
    for region in cap['regions']:
        if region.get('kind')!='mutable_program_data':continue
        path=CAPTURE/region['file'];raw=path.read_bytes();require(sha(path)==region['sha256'],'CAPTURE_DATA_CHANGED');inputs.append(path)
        offset=BASE+STATE-region['base']
        if 0<=offset<len(raw):observed=raw[offset]
    require(observed==1,'OBSERVED_BYTE_CHANGED')
    code=CAPTURE/'0000017156250000.bin';raw=code.read_bytes();inputs.append(code)
    require(sha(code)=='7464a1dcb3a66d1438d510f365a08fbcdfa4aaa00f03afb49259225bc7d5cfbb','CAPTURE_CODE_CHANGED')
    require(raw[0xca8:0xcab]==bytes.fromhex('c60600') and raw[0xce1:0xce4]==bytes.fromhex('c60601') and raw[0x2291f]==0xc3,'STATE_AND_RETURN_BYTES')
    require(hashlib.sha256(raw[0x20ef0:0x2a1bc]).hexdigest()=='6bead161fa97b6568b546e8c86a4ff03fdda55d6fb226a52b58dd14ec050d920','EVALUATOR_BODY_CHANGED')
    return dict(snapshot='luot-20261023-r1',code_base=hex(BASE),states={hex(STATE):observed},original_report_created=result['report_created'],original_test_exit=result['exit_code'],authorization_execution_proven=False,account_identity_included=False,evidence_sha256={p.relative_to(ROOT).as_posix():sha(p) for p in inputs})
OBSERVED=provenance();BASE_IDENTITY=d.identity;BASE_ORIGINAL=d.original
source=inspect.getsource(BASE_ORIGINAL)
stop='self.entry_decision=2 if self.saw_new_bar else 1 if self.display_entered else 0;self.terminal=rva;self.done=True;m.emu_stop();return'
require(source.count(stop)==1,'RETURN_STOP_PATTERN');source=source.replace(stop,stop.replace('m.emu_stop();',''))
TRANSFORM_SHA=hashlib.sha256(source.encode()).hexdigest();exec(compile(source,__file__,'exec'),d.__dict__);NATIVE=d.original
SAVED=['RBX','RBP','RDI','RSI','R12','R13','R14','R15']+['XMM'+str(i) for i in range(6,13)]
def original(bot,casts):
    require(bot==3,'BOT3_ONLY');o=NATIVE(bot,casts);require(o.base==BASE,'CAPTURE_BASE_CHANGED')
    write=o.m.mem_write;restores={r['base']:raw for r,raw in o.regions if r.get('kind')=='mutable_program_data'};point=BASE+STATE;o.observed_restores=0;o.return_checks=[]
    def guarded_write(address,data):
        if address<=point<address+len(data):
            require(address in restores and bytes(data)==restores[address],'PROTECTED_STATE_WRITE');o.observed_restores+=1
        return write(address,data)
    o.m.mem_write=guarded_write
    def protected_entry(m,address,size,user):raise ValueError('AUTHORIZATION_OUTSIDE_EVALUATOR')
    def protected_cpu(m,access,address,size,value,user):require(not address<=point<address+size,'CPU_CHANGED_PROTECTED_STATE')
    for off in [0xc30,0x61a0,0x485e0,0x55bc0]:o.m.hook_add(o.uc.UC_HOOK_CODE,protected_entry,begin=BASE+off,end=BASE+off)
    o.m.hook_add(o.uc.UC_HOOK_MEM_WRITE,protected_cpu)
    def entry(m,address,size,user):
        o.caller_sp=m.reg_read(o.x.UC_X86_REG_RSP);o.caller_registers={n:m.reg_read(getattr(o.x,'UC_X86_REG_'+n)) for n in SAVED};o.in_epilogue=False;o.destructors=o.returns=0;o.return_target=None
    def epilogue(m,address,size,user):o.in_epilogue=True
    def destructor(m,address,size,user):
        if o.in_epilogue:o.destructors+=1
    def returned(m,address,size,user):o.returns+=1;o.return_target=struct.unpack('<Q',m.mem_read(m.reg_read(o.x.UC_X86_REG_RSP),8))[0]
    for off,callback in [(0x20ef0,entry),(0x22875,epilogue),(0,destructor),(0x2291f,returned)]:o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=BASE+off,end=BASE+off)
    run=o.run
    def checked(c,tape):
        require(bytes(o.m.mem_read(point,1))==b'\1','INITIAL_PROTECTED_STATE');result=run(c,tape);m,x=o.m,o.x
        require(o.in_epilogue and o.destructors==8 and o.returns==1,'EPILOGUE_NOT_EXECUTED')
        require(o.return_target==m.reg_read(x.UC_X86_REG_RIP)==0x60000000 and m.reg_read(x.UC_X86_REG_RSP)==o.caller_sp+8,'CALLER_RETURN_CHANGED')
        require(all(m.reg_read(getattr(x,'UC_X86_REG_'+n))==v for n,v in o.caller_registers.items()),'SAVED_REGISTER_CHANGED')
        require(bytes(m.mem_read(point,1))==b'\1','PROTECTED_STATE_CHANGED');o.return_checks.append(dict(case=c['id'],string_cleanups=8,saved_registers=len(SAVED),stack_restored=True));return result
    o.run=checked;return o
def render():return TEMPLATE.read_text(encoding='utf-8-sig').replace('bot3-evaluation-display','bot3-observed-return')
def identity(bot):
    require(bot==3,'BOT3_ONLY');current=BASE_IDENTITY(bot);src=ROOT/'bot-cua-toi-3/source/MQL5'
    current['sources_sha256']={p.relative_to(src).as_posix():sha(p) for p in d.pub.closure(SCRIPT,src)}
    for p in [Path(__file__),TEMPLATE,Path(d.pub.__file__)]:current['helpers_sha256'][p.relative_to(ROOT).as_posix()]=sha(p)
    current['observed_state_provenance']=provenance();current['native_return_transform_sha256']=TRANSFORM_SHA;return current
class MappedTape(d.Reader):
    def __init__(self,path):
        with path.open('rb') as stream:self.mapping=mmap.mmap(stream.fileno(),0,access=mmap.ACCESS_READ)
        super().__init__(self.mapping)
def copy_stream(source,target):
    with source.open('rb') as reader,target.open('xb') as writer:shutil.copyfileobj(reader,writer,8*1024*1024)
def compress_folder(path):
    require(subprocess.run(['compact.exe','/C','/I','/Q',str(path)],capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW).returncode==0,'OUTPUT_COMPRESSION_FAILED')
source=inspect.getsource(d.main).replace("p.add_argument('bot',type=int,choices=[1,3]);","p.set_defaults(bot=3);")
source=source.replace('EvaluationWithDisplayCheck','ObservedEvaluationReturnCheck').replace('evaluation-display','observed-return')
source=source.replace("folder.mkdir(parents=True,exist_ok=False);","folder.mkdir(parents=True,exist_ok=False);compress_folder(folder);").replace("files.mkdir(parents=True,exist_ok=False);","files.mkdir(parents=True,exist_ok=False);compress_folder(files);")
source=source.replace("tape=Reader((folder/'sdk-tape.bin').read_bytes())","tape=MappedTape(folder/'sdk-tape.bin')")
source=source.replace("with (folder/n).open('xb') as f:f.write((files/n).read_bytes())","copy_stream(files/n,folder/n)")
source=source.replace('sdk_calls=calls,parent_instructions=', 'sdk_calls=calls,verified_snapshot_restores=o.observed_restores,native_return_checks=o.return_checks,parent_instructions=')
source=source.replace('Closed-history display and hourly cleanup included;', 'Closed-history display, hourly cleanup and native return (8 string cleanups, 15 saved registers) included; strategy setup/loop,')
d.MappedTape=MappedTape;d.copy_stream=copy_stream;d.compress_folder=compress_folder;d.sha=sha
exec(compile(source,__file__,'exec'),d.__dict__);d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,authorization_executed=False,authorization_entry_guarded=True,observed_permission_state_unchanged=True,permission_reply_supplied=False,protected_state_writes_guarded=True,native_evaluator_returned_to_caller=True)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
