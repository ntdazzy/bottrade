"""Continue the real strategy loop through dispatcher rows, balance and return.

prepare|mql5(--build)|original|compare RUN. Tail open/closed panel bodies are
recorders; evaluator panel/history bodies still execute. No live orders.
"""
import copy,hashlib,importlib.util,inspect,json,struct,sys,types
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    s=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
l=module('continuous_tail_loop','kiem-vong-giao-dich-that-bot-1.py')
gen=module('continuous_tail_render','tao-bo-kiem-vong-giao-dich-duoi-that-bot-1.py')
require,sha,d=l.require,l.sha,l.d
BASE_IDENTITY=l.identity;BASE_ENCODE=l.encode
SCRIPT=l.SCRIPT.with_name('Bot1RealTradingTailCheck.mq5')
EXTRA={0x7ff6846f3b50:60,0x7ff6846b7370:61,0x7ff6846ed7c0:62,0x7ff6846edfe0:63,0x7ff6846e3c80:64}
def cases(bot=1):
    rows=[]
    for mask,previous,counter,show,ok,error in [(0,900,0,0,1,0),(255,900,1,0,1,0),(255,100,0,1,1,0),(3,100,1,1,0,4202),(0,100,2147483647,1,1,0)]:
        c=copy.deepcopy(l.cases()[0]);c.update(id=len(rows),tag='continuous-loop-tail',loop_mask=mask,tail_previous=previous,tail_counter=counter,tail_rows=1,tail_times=[900,901],tail_bank=23456.75,tail_ok=ok,tail_error=error)
        c['active']['PanelShow']=show
        rows.append(c)
    for tester,rows_ready in [(0,0),(1,0),(1,255)]:
        c=copy.deepcopy(rows[2]);c.update(id=len(rows),tag='tail-tester-row-base',loop_mask=1,info=1,tail_rows=rows_ready)
        c['active']['PanelTester']=tester;rows.append(c)
    return rows
def encode(rows,bot=1):
    return struct.pack('<3i',d.MAGIC,1,len(rows))+b''.join(BASE_ENCODE([c])[12:]+struct.pack('<qiiqqdii',c['tail_previous'],c['tail_counter'],c['tail_rows'],*c['tail_times'],c['tail_bank'],c['tail_ok'],c['tail_error']) for c in rows)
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
    for lo,hi,digest in [(0x10f60,0x173e4,'f5edd0f5e9033ddddb289a3419406c06292ce22bff197bea6d10acea1756c721'),(0x47740,0x4794b,'1f063e2f13a8e5742dafee2b70de1ad0c6419448ba27c60cc84cb28b33a9ebab')]:
        require(hashlib.sha256(bytes(o.m.mem_read(o.base+lo,hi-lo))).hexdigest()==digest,'TAIL_BODY_CHANGED')
    old_state=o.state
    def state():
        return old_state()+struct.pack('<5Q',o.value(0x68308,'q')&l.h.MASK,o.value(0x68310,'i')&l.h.MASK,o.value(0x67930,'B'),o.tail_times,o.tail_calls)
    o.state=state;o.tail_total=0
    def init(m,address,size,user):
        require(not o.tail_initialized,'TAIL_REINITIALIZED');o.tail_initialized=True
        o.tail_times=o.tail_calls=0;sp=0x5001e000;o.dispatch_sp=sp
        # Supply the caller frame once before any strategy, at a 16-byte
        # aligned position with room for the dispatcher's complete epilogue.
        m.mem_write(sp,bytes(0x140));m.reg_write(o.x.UC_X86_REG_RSP,sp)
        names=['RBX','RBP','RDI','RSI','R12','R13','R14','R15']
        o.saved_dispatch={name:0x12340000+i for i,name in enumerate(names)}
        for i,value in enumerate(o.saved_dispatch.values()):m.mem_write(sp+0xf8+8*i,struct.pack('<Q',value))
        o.saved_xmm=[0x123456780000+i for i in range(3)]
        for i,value in enumerate(o.saved_xmm):m.mem_write(sp+0xc0+16*i,value.to_bytes(16,'little'))
        m.mem_write(sp+0x138,struct.pack('<Q',0x60000000))
        m.reg_write(o.x.UC_X86_REG_R14,0x7ff6846f3b50)
        m.mem_write(o.base+0x68308,struct.pack('<q',o.case['tail_previous']));m.mem_write(o.base+0x68310,struct.pack('<i',o.case['tail_counter']));m.mem_write(o.base+0x67930,bytes([o.case['tail_rows']]))
    def entered(m,address,size,user):
        require(o.history_return==0 and m.reg_read(o.x.UC_X86_REG_RSP)==o.dispatch_sp,'TAIL_ENTRY_FRAME');o.loop_finished=True;phase['value']='tail'
    def read(api):
        tape=o.tape;actual=o.state();expected=tape.block();require(expected==actual,'TAIL_STATE '+str((o.case['id'],api,next((i for i,(a,b) in enumerate(zip(expected,actual)) if a!=b),None),len(expected),len(actual))))
        kind,*args=tape.take('i4Q');texts=[tape.text() for _ in range(4)];payload=tape.block();error,=tape.take('I')
        require(kind==api and (api in [65,66] or payload==b''),'TAIL_API '+str((kind,api)));return args,texts,error,payload
    def finish_call(error):
        o.tail_calls+=1;o.api_count+=1;o.m.mem_write(o.base+0x6a410,struct.pack('<I',error))
    def panel(m,address,size,user):
        if phase['value']!='tail':return
        opened=address==o.base+0xe1b0;args,texts,error,payload=read(65 if opened else 66)
        require(args[:3]==[o.value(0x6a528,'B'),o.value(0x6a530,'B'),o.value(0x6a610,'i')&l.h.MASK] and texts==[o.read_text(o.base+0x67918),o.read_text(o.base+0x6a398) if opened else None,None,None],'TAIL_PANEL_RECORD')
        require(args[3]==(o.value(0x6a748,'i')&l.h.MASK if address==o.base+0xe1b0 else 0),'TAIL_PANEL_MODE')
        fields=[(0x6a320,'Q'),(0x66a80,'Q'),(0x6a750,'Q'),(0x6a758,'Q'),(0x6a768,'i'),(0x6a360,'q'),(0x6a368,'q'),(0x6a370,'q'),(0x6a640,'B'),(0x6a698,'B'),(0x6a6d0,'B'),(0x6a680,'i'),(0x6a6b8,'i'),(0x6a6f0,'i'),(0x6a390,'q'),(0x677f8,'Q')] if opened else [(0x67900,'Q'),(0x67908,'Q')]
        require(payload==struct.pack('<'+'Q'*len(fields),*(o.value(off,kind)&l.h.MASK for off,kind in fields)),'TAIL_PANEL_ARGUMENTS')
        sp=m.reg_read(o.x.UC_X86_REG_RSP);ret=struct.unpack('<Q',m.mem_read(sp,8))[0]
        require(o.base+0x16730<=ret<o.base+0x16da1,'TAIL_PANEL_RETURN')
        if opened:m.mem_write(o.base+0x677f8,struct.pack('<Q',o.value(0x677f8,'Q')^0x55))
        else:
            for off,delta in [(0x67900,0.5),(0x67908,-0.25)]:m.mem_write(o.base+off,struct.pack('<d',struct.unpack('<d',m.mem_read(o.base+off,8))[0]+delta))
        finish_call(error);m.reg_write(o.x.UC_X86_REG_RSP,sp+8);m.reg_write(o.x.UC_X86_REG_RIP,ret)
    def service(m,address,size,user):
        if phase['value']!='tail':return
        if address not in EXTRA:
            require(m.reg_read(o.x.UC_X86_REG_RCX)==0x23e575eae78,'TAIL_INHERITED_CONTEXT')
            return o.call(m,address,size,user)
        api=EXTRA[address];args,texts,error,payload=read(api);x=o.x;reg=lambda name:m.reg_read(getattr(x,'UC_X86_REG_'+name))
        require(reg('RCX')==0x23e575eae78,'TAIL_CONTEXT')
        if api==60:
            require(args[:2]==[reg('R8'),reg('R9')]==[5,1] and texts==[None]*4 and o.read_text(reg('RDX')) is None,'TAIL_TIME_ARGS')
            require(o.tail_times<2 and args[2]==o.case['tail_times'][o.tail_times],'TAIL_TIME_VALUE');o.tail_times+=1;m.reg_write(x.UC_X86_REG_RAX,args[2])
        elif api==61:
            require(args[:2]==[reg('RDX'),struct.unpack('<Q',struct.pack('<d',o.case['tail_bank']))[0]] and args[0]==37,'TAIL_BALANCE_ARGS');m.mem_write(o.base+0x6a448,struct.pack('<Q',args[1]));m.reg_write(x.UC_X86_REG_XMM0,args[1])
        elif api in [62,63]:
            expected=[reg('XMM1')&l.h.MASK,reg('R8')&0xffffffff,0] if api==62 else [reg('RDX'),reg('R8')&0xffffffff,reg('R9')&65535]
            require(args[:3]==expected and texts[1:]==[None]*3,'TAIL_FORMAT_ARGS');m.mem_write(o.base+0x6a43c,struct.pack('<IQ',0,o.string(texts[0])))
        else:
            pointer=struct.unpack('<Q',m.mem_read(reg('RSP')+40,8))[0]
            require(args[:3]==[reg('RDX'),reg('R9'),o.case['tail_ok']] and args[:2]==[0,6] and texts[:2]==[o.read_text(reg('R8')),o.read_text(pointer)] and error==o.case['tail_error'],'TAIL_OBJECT_ARGS');m.reg_write(x.UC_X86_REG_RAX,args[2])
        finish_call(error)
    def before_ret(m,address,size,user):
        require(phase['value']=='tail','TAIL_RETURN_PHASE');o.done=True;o.terminal=0x16da0
    for address in set(o.sdk)|set(EXTRA)|{a for a,api in o.apis.items() if api in [100,101]}:
        if not any(lo<=address<=hi for lo,hi,_ in o.m.mem_regions()):o.m.mem_map(address&~4095,4096)
        o.m.mem_write(address,b'\xc3');o.m.hook_add(o.uc.UC_HOOK_CODE,service,begin=address,end=address)
    for rva,callback in [(0x12424,init),(0x16730,entered),(0xe1b0,panel),(0xffb0,panel),(0x16da0,before_ret)]:o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+rva,end=o.base+rva)
    run=o.run
    def joined(c,tape):
        o.tail_initialized=False;o.tail_times=o.tail_calls=0
        result=run(c,tape);m,x=o.m,o.x
        require(m.reg_read(x.UC_X86_REG_RIP)==0x60000000 and m.reg_read(x.UC_X86_REG_RSP)==o.dispatch_sp+0x140,'TAIL_DID_NOT_RETURN')
        require(all(m.reg_read(getattr(x,'UC_X86_REG_'+n))==v for n,v in o.saved_dispatch.items()),'TAIL_SAVED_REGISTERS')
        require(all(m.reg_read(getattr(x,'UC_X86_REG_XMM'+str(i+6)))==v for i,v in enumerate(o.saved_xmm)),'TAIL_SAVED_XMM')
        o.tail_total+=o.tail_calls;return result
    o.run=joined;return o
def identity(bot=1):
    current=BASE_IDENTITY();src=ROOT/'bot-cua-toi-1/source/MQL5'
    current['sources_sha256']={p.relative_to(src).as_posix():sha(p) for p in d.pub.closure(SCRIPT,src)}
    for p in [Path(__file__),Path(gen.__file__)]:current['helpers_sha256'][p.relative_to(ROOT).as_posix()]=sha(p)
    return current
# Dynamic predecessor functions use their stored source rather than linecache.
text=Path(l.__file__).read_text(encoding='utf-8-sig');start=text.index('source=q.source.replace(');end=text.index('exec(compile(source,__file__',start)
env=dict(l.__dict__);exec(compile(text[start:end],__file__,'exec'),env);source=env['source']
source=source.replace('RealTradingLoopCheck','RealTradingTailCheck').replace('real-trading-loop','real-trading-tail')
source=source.replace('history_host_additions=o.host_additions','history_host_additions=o.host_additions,native_tail_service_calls=o.tail_total')
source=source.replace('dispatcher tail after 16730, ', 'tail open/closed panel bodies, ')
source=source.replace('This cohort uses the pending-order entry fixture, strategy masks, history cache reuse/rebuild, array direction and HistorySelect failure; it does not repeat the single-strategy position/send-failure cohort.', 'This cohort uses the pending-order entry fixture, enabled/disabled strategies, M5 changes, balance-counter overflow, tester/row gates and row-object failure. It does not repeat history-cache rebuild/array-direction/HistorySelect failures or the single-strategy position/send-failure cohort.')
exec(compile(source,__file__,'exec'),d.__dict__)
d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,child_helpers_intercepted=True,evaluator_child_helpers_intercepted=False,dispatcher_tail_executed=True,dispatcher_caller_frame_supplied=True,dispatcher_return_verified=True,tail_panels_recorded=True)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='generate':
        code=gen.render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
