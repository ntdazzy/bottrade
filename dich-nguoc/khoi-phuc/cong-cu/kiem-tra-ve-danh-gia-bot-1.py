"""Run the observed bot1 evaluator through its real epilogue and caller return.

Usage: REFERENCE_RUN NEW_RUN. Reuses hash-verified MQL results and SDK replies
from kiem-danh-gia-trang-thai-goc-bot-1.py; never changes its existing evidence.
Checks native stack, all saved registers and eight temporary-string cleanups.
This is a prerequisite for continuous setup/evaluation, not the joined EA.
"""
import argparse,hashlib,importlib.util,inspect,json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location('returned_evaluator',ROOT/'cong-cu/kiem-danh-gia-trang-thai-goc-bot-1.py')
observed=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(observed)
d=observed.d;require,sha=observed.require,observed.sha
SAVED=['RBX','RBP','RDI','RSI','R12','R13','R14','R15']+['XMM'+str(i) for i in range(6,13)]

def original(casts):
    source=inspect.getsource(observed.BASE_ORIGINAL)
    stop='self.entry_decision=2 if self.saw_new_bar else 1 if self.display_entered else 0;self.terminal=rva;self.done=True;m.emu_stop();return'
    require(source.count(stop)==1,'EPILOGUE_STOP_PATTERN')
    source=source.replace(stop,stop.replace('m.emu_stop();',''))
    # The earlier runner already computes the MQL decision at this boundary.
    # Leave that decision intact, but execute all native cleanup/pop/ret code.
    exec(compile(source,__file__,'exec'),d.__dict__)
    observed.BASE_ORIGINAL=d.original
    o=observed.original(1,casts)
    o.return_checks=[]
    def entry(m,address,size,user):
        o.caller_sp=m.reg_read(o.x.UC_X86_REG_RSP)
        o.caller_registers={n:m.reg_read(getattr(o.x,'UC_X86_REG_'+n)) for n in SAVED}
        o.in_epilogue=False;o.destructors=0;o.returns=0;o.return_target=None
    def epilogue(m,address,size,user):o.in_epilogue=True
    def destructor(m,address,size,user):
        if o.in_epilogue:o.destructors+=1
    def returned(m,address,size,user):
        o.returns+=1
        o.return_target=struct.unpack('<Q',m.mem_read(m.reg_read(o.x.UC_X86_REG_RSP),8))[0]
    for offset,callback in [(0x18aa0,entry),(0x1a63a,epilogue),(0,destructor),(0x1a6e4,returned)]:
        o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+offset,end=o.base+offset)
    run=o.run
    def checked(c,tape):
        result=run(c,tape);m,x=o.m,o.x
        require(o.in_epilogue and o.destructors==8 and o.returns==1,'NATIVE_EPILOGUE_NOT_EXECUTED')
        require(o.return_target==m.reg_read(x.UC_X86_REG_RIP)==0x60000000,'CALLER_RETURN_ADDRESS')
        require(m.reg_read(x.UC_X86_REG_RSP)==o.caller_sp+8,'CALLER_STACK_CHANGED')
        require(all(m.reg_read(getattr(x,'UC_X86_REG_'+n))==v for n,v in o.caller_registers.items()),'CALLEE_SAVED_REGISTER_CHANGED')
        o.return_checks.append(dict(case=c['id'],native_return_rva='0x1a6e4',temporary_string_cleanups=o.destructors,saved_registers=len(SAVED),stack_restored=True))
        return result
    o.run=checked;o.adapter_sha256=hashlib.sha256(source.encode()).hexdigest();return o

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference');p.add_argument('run');a=p.parse_args()
    require(all(re.fullmatch('[a-z0-9-]{1,48}',n) for n in [a.reference,a.run]),'BAD_RUN')
    home=ROOT/'bot-cua-toi-1';base=home/'bang-chung/kiem-quan-ly-vi-the'
    reference=base/a.reference;folder=base/a.run
    current=observed.identity(1);prior=json.loads((reference/'mql5-run.json').read_text())
    require(all(prior[k]==v for k,v in current.items()),'REFERENCE_IDENTITY_CHANGED')
    for file,key in [('mql5-results.bin','result_sha256'),('sdk-tape.bin','sdk_tape_sha256'),('cast-values.bin','casts_sha256')]:
        require(sha(reference/file)==prior[key],'REFERENCE_BYTES_CHANGED '+file)
    receipt=home/'bang-chung/bien-dich'/prior['build']/'bien-nhan.json'
    require(sha(receipt)==prior['build_receipt_sha256'],'REFERENCE_BUILD_CHANGED')
    build=json.loads(receipt.read_text(encoding='utf-8-sig'))
    require(build['errors']==build['warnings']==0 and all(build['sources_sha256'][k]==v for k,v in current['sources_sha256'].items()),'REFERENCE_BUILD_NOT_CLEAN')
    require(sha(receipt.parent/Path(build['target']).with_suffix('.ex5').name)==build['binary_sha256'],'REFERENCE_BINARY_CHANGED')
    rows=observed.cases(1)
    require((reference/'cases.bin').read_bytes()==d.encode(rows,1),'REFERENCE_CASES_CHANGED')
    folder.mkdir(parents=True,exist_ok=False)
    tape=d.Reader((reference/'sdk-tape.bin').read_bytes());require(tape.take('3i')==(d.MAGIC,1,len(rows)),'TAPE_HEADER')
    casts=d.active.PARTS[1].news.news.news.news.cast_values(reference/'cast-values.bin')
    o=original(casts);o.cast_calls=o.queue_clears=0
    output=bytearray(struct.pack('<3i',d.MAGIC,1,len(rows)));calls=0
    try:
        for c in rows:
            require(tape.take('i')[0]==c['id'],'TAPE_CASE')
            state=o.run(c,tape.block());output+=struct.pack('<2i',c['id'],len(state))+state;calls+=o.api_count
    except Exception as error:
        (folder/'failure.json').write_text(json.dumps(dict(case=c['id'],error=str(error),rip=hex(o.m.reg_read(o.x.UC_X86_REG_RIP)-o.base))),encoding='utf-8')
        raise
    require(tape.pos==len(tape.raw),'TAPE_TRAILING')
    require(bytes(output)==(reference/'mql5-results.bin').read_bytes(),'MQL_RESULTS_DIFFER')
    (folder/'original-results.bin').write_bytes(output)
    report=dict(cases=len(rows),matched=len(rows),failed=0,sdk_calls=calls,native_child_calls=o.executed,
      reference_run=a.reference,reference_mql5_run_sha256=sha(reference/'mql5-run.json'),
      build_receipt_sha256=sha(receipt),result_sha256=sha(folder/'original-results.bin'),
      native_epilogue_sha256=hashlib.sha256(bytes(o.m.mem_read(o.base+0x1a63a,0x1a6e5-0x1a63a))).hexdigest(),
      native_adapter_sha256=o.adapter_sha256,tool_sha256=sha(Path(__file__)),
      return_checks=o.return_checks,observed_state_provenance=observed.provenance(),
      authorization_executed=False,protected_state_unchanged=True,full_ea=False,
      limits=['Existing 57 evaluator cases only. Actual native epilogue, eight string cleanups, saved registers and caller stack checked. Setup/history loop, all branch coverage and complete paired EAs remain unverified.'])
    (folder/'comparison.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps({k:report[k] for k in ['cases','matched','failed','sdk_calls','full_ea']},ensure_ascii=False))
if __name__=='__main__':main()
