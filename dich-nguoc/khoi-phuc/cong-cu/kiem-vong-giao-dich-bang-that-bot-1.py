"""Run the real strategy loop, dispatch tail and both status-panel bodies.

generate | prepare|mql5(--build)|original|compare RUN.
Terminal replies are supplied; chart rendering and the full EA remain separate.
"""
import copy,hashlib,importlib.util,inspect,re,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
t=module('real_panel_tail','kiem-vong-giao-dich-duoi-that-bot-1.py')
require,sha,d=t.require,t.sha,t.d
SCRIPT=t.SCRIPT.with_name('Bot1RealTradingPanelsCheck.mq5')
encode=t.encode
def cases(bot=1):
    rows=t.cases()
    for position in [1,2]:
        c=copy.deepcopy(rows[2]);c.update(id=len(rows),tag='real-tail-panel-open-position',loop_mask=1,position=position);rows.append(c)
    return rows
def render():
    code=t.gen.render()
    code=code.replace('#property strict','#property strict\nint TailOpenBodies,TailClosedBodies;',1)
    code=code.replace('TailTimeCalls=0;TailCalls=0;','TailTimeCalls=0;TailCalls=0;TailOpenBodies=0;TailClosedBodies=0;',1)
    code=code.replace('   if(RecordFinal) Word((ulong)Decision);','   Word((ulong)TailOpenBodies);Word((ulong)TailClosedBodies);\n   if(RecordFinal) Word((ulong)Decision);',1)
    for name,target,counter in [('TailOpen','Bot1UpdateOpenStatusPanelFields','TailOpenBodies'),('TailClosed','Bot1UpdateClosedStatusPanel','TailClosedBodies')]:
        start=code.rindex('void '+name+'(');brace=code.index('\n{',start);end=code.index('\n}',brace)+2
        signature=code[start:brace];params=re.findall(r'\b(\w+)\s*(?=,|\))',signature)
        require(params[0]=='show' and params[-1] in ['last_ticket','losses'],'PANEL_WRAPPER_SIGNATURE')
        code=code[:brace]+'\n{ '+counter+'++;'+target+'('+','.join(params)+'); }'+code[end:]
    return code.replace('RealTradingTailCheck','RealTradingPanelsCheck').replace('bot1-real-trading-tail','bot1-real-trading-panels')
def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'))
    import unicorn as uc
    saved_hook=uc.Uc.hook_add;registered=[]
    def record(machine,kind,callback,*args,**kwargs):
        handle=saved_hook(machine,kind,callback,*args,**kwargs);registered.append((machine,handle,callback));return handle
    uc.Uc.hook_add=record
    try:o=t.original(bot,casts)
    finally:uc.Uc.hook_add=saved_hook
    removed=0;phase=None
    for machine,handle,callback in registered:
        if machine is not o.m:continue
        if callback.__name__=='panel':o.m.hook_del(handle);removed+=1
        if callback.__name__=='entered':phase=inspect.getclosurevars(callback).nonlocals['phase']
    require(removed==2 and phase is not None,'REAL_PANEL_HOOKS')
    for lo,hi,digest in [(0xe1b0,0xffac,'d07dad1697521b171f73ab53d282d9271f6361b95dcab4ef7de0a18dc9587a7e'),(0xffb0,0x10f5f,'a983ce70a15371803f27f8a20cbc91deb5febd64f3e8ec84d9497270969cb623')]:
        require(hashlib.sha256(bytes(o.m.mem_read(o.base+lo,hi-lo))).hexdigest()==digest,'PANEL_BODY_CHANGED')
    state=o.state
    o.state=lambda:state()+struct.pack('<2Q',o.tail_open_calls,o.tail_closed_calls)
    saved=['RBX','RBP','RDI','RSI','R12','R13','R14','R15']+['XMM'+str(i) for i in range(6,16)]
    def entered(m,address,size,user):
        if phase['value']!='tail':return
        require(o.tail_panel_return==0,'PANEL_REENTERED');sp=m.reg_read(o.x.UC_X86_REG_RSP)
        ret=struct.unpack('<Q',m.mem_read(sp,8))[0];require(o.base+0x16730<=ret<=o.base+0x16d36,'PANEL_CALLER_OUTSIDE_TAIL')
        o.tail_panel_return=ret;o.tail_panel_sp=sp;o.tail_panel_registers={n:m.reg_read(getattr(o.x,'UC_X86_REG_'+n)) for n in saved}
        if address==o.base+0xe1b0:o.tail_open_calls+=1
        else:o.tail_closed_calls+=1
        phase['value']='evaluation'
    def returned(m,address,size,user):
        if address!=o.tail_panel_return:return
        require(m.reg_read(o.x.UC_X86_REG_RSP)==o.tail_panel_sp+8,'PANEL_STACK_CHANGED')
        require(all(m.reg_read(getattr(o.x,'UC_X86_REG_'+n))==v for n,v in o.tail_panel_registers.items()),'PANEL_SAVED_REGISTER_CHANGED')
        o.tail_panel_return=0;phase['value']='tail'
    for off in [0xe1b0,0xffb0]:o.m.hook_add(o.uc.UC_HOOK_CODE,entered,begin=o.base+off,end=o.base+off)
    o.m.hook_add(o.uc.UC_HOOK_CODE,returned,begin=o.base+0x16730,end=o.base+0x16da0)
    run=o.run;o.total_tail_open=o.total_tail_closed=0
    def joined(c,tape):
        o.tail_open_calls=o.tail_closed_calls=o.tail_panel_return=0
        result=run(c,tape);require(o.tail_panel_return==0,'PANEL_NOT_RETURNED');o.total_tail_open+=o.tail_open_calls;o.total_tail_closed+=o.tail_closed_calls;return result
    o.run=joined;return o
def identity(bot=1):
    current=t.identity();src=ROOT/'bot-cua-toi-1/source/MQL5'
    current['sources_sha256']={p.relative_to(src).as_posix():sha(p) for p in d.pub.closure(SCRIPT,src)}
    current['helpers_sha256'][Path(__file__).relative_to(ROOT).as_posix()]=sha(Path(__file__));return current
source=t.source.replace('RealTradingTailCheck','RealTradingPanelsCheck').replace('real-trading-tail','real-trading-panels')
source=source.replace('native_tail_service_calls=o.tail_total','native_tail_service_calls=o.tail_total,native_tail_open_calls=o.total_tail_open,native_tail_closed_calls=o.total_tail_closed')
source=source.replace('tail open/closed panel bodies, ', '')
exec(compile(source,__file__,'exec'),d.__dict__)
d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,child_helpers_intercepted=False,tail_panels_recorded=False,native_tail_panel_bodies_executed=True,rendered_chart_verified=False)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
