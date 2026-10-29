"""Compare the bot2 send wrapper and complete message helpers with original code.

prepare | mql5 RUN --build BUILD | original | compare RUN.
Terminal sends are recorded replies; no order is sent to a broker.
"""
import argparse,copy,hashlib,importlib.util,inspect,json,re,shutil,struct,subprocess,textwrap
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    s=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
send=module('bot2_send_contract','kiem-gui-lenh-bot-1-3.py')
loader=module('bot2_send_loader','kiem-gio-mua-he-bot-2.py')
pub=module('bot2_send_publication','kiem-ban-git-quan-ly.py')
require=pub.require
MT=ROOT.parent/'.local/mt5-bot3-thread-20261025';HOME=ROOT/'bot-cua-toi-2';SRC=HOME/'source/MQL5'
SCRIPT='Scripts/bot-cua-toi-2/Bot2TradeSendCheck.mq5';MAGIC=0x534e4432
CFG=dict(context=0x653d0,request=0x653f0,result=0x654e0,slot=0x6843c,chart=0x68428,digits=0x68420)
RANGES=[(0,0x57),(0x60,0x1d8),(0x4a0,0x5bd),(0x5c0,0x7d8),(0x950,0xb5e),(0x23930,0x2430f),(0x24310,0x263cb),(0x263d0,0x266c6),(0x266d0,0x26908)]
send.MAGIC=MAGIC
SCOPE=dict(whole_bot_complete=False,full_ea=False,full_send_wrapper=True,full_message_helpers=True,terminal_send_replies_supplied=True,allocation_success_supplied=True,original_ex5_changed=False,authorization_executed=False,initial_error_values=[0,65553],last_error_compared=True,service_error_injection=False)

def cases():
    rows=send.cases()
    for row in rows:row['initial_error']=0
    # Repeat each send/log combination with a prior error already present.
    for source in rows[:112]:
        row=copy.deepcopy(source);row.update(id=len(rows),initial_error=65553);rows.append(row)
    return rows

def encode(rows):
    return struct.pack('<3i',MAGIC,1,len(rows))+b''.join(struct.pack('<I',r['initial_error'])+send.encode([r])[12:] for r in rows)
def sha(path):
    digest=hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda:stream.read(8*1024*1024),b''):digest.update(block)
    return digest.hexdigest()
def save(path,value):
    with path.open('x',encoding='utf-8') as file:json.dump(value,file,indent=2)
def read_results(path):
    raw=path.read_bytes();require(len(raw)>=12,'RESULT_HEADER_MISSING')
    magic,version,count=struct.unpack_from('<3i',raw)
    require((magic,version)==(MAGIC,1) and len(raw)==12+216*count,'RESULT_SHAPE')
    rows=[raw[12+216*i:12+216*(i+1)] for i in range(count)]
    require(all(struct.unpack_from('<i',row)[0]==i for i,row in enumerate(rows)),'RESULT_IDS')
    return rows
def identity():
    loader.verify_pins();capture=HOME/'bang-chung/captures/luot-20261026-r1';raw=(capture/'00000253f2620000.bin').read_bytes()
    helpers=[Path(__file__),Path(send.__file__),Path(loader.__file__),Path(pub.__file__),Path(loader.validation.__file__),send.LAYOUT,Path(send.pending.__file__),Path(send.pending.fill.__file__),Path(send.pending.fill.entry.__file__)]
    return dict(original_ex5_sha256=loader.EX5_SHA,capture_code_sha256=loader.CODE_SHA,
        native_functions_sha256={hex(lo):dict(end=hex(hi),sha256=hashlib.sha256(raw[lo:hi]).hexdigest()) for lo,hi in RANGES},
        sources_sha256={p.relative_to(SRC).as_posix():sha(p) for p in pub.closure(SRC/SCRIPT,SRC)},helpers_sha256={p.relative_to(ROOT).as_posix():sha(p) for p in helpers})

class Original(loader.Original):
    populate=send.Original.populate
    struct_bytes=send.Original.struct_bytes
    shared=send.Original.shared
    next=send.Original.next
    def __init__(self,fixtures,casts,chart,digits):
        super().__init__({});self.bot=2;self.send_cfg=CFG;self.ranges=RANGES
        self.records_by_id=fixtures;self.casts=casts;self.chart=chart;self.default_digits=digits;self.schemas=send.layout()
        base=0x7ff79ff60000
        extra={base+0x7d8b70:41,base+0x7d8be0:42,base+0x7c29d0:43,base+0x7cd7c0:44,base+0x7b49f0:45,base+0x7cf6c0:46,base+0x3959a0:200}
        existed=set(self.apis);self.apis.update(extra)
        for address in extra:
            if not any(lo<=address<=hi for lo,hi,_ in self.m.mem_regions()):self.m.mem_map(address&~4095,4096)
            self.m.mem_write(address,b'\xc3')
            if address not in existed:self.m.hook_add(self.uc.UC_HOOK_CODE,self.call,begin=address,end=address)
    def release(self,descriptor):
        owner,pointer=struct.unpack('<IQ',self.m.mem_read(descriptor,12))
        if owner and pointer:
            head=pointer-12;count=struct.unpack('<I',self.m.mem_read(pointer-8,4))[0]
            require(head in self.live_allocs and count>0,'UNKNOWN_STRING_OWNER')
            self.m.mem_write(pointer-8,struct.pack('<I',count-1))
            if count==1:self.live_allocs.remove(head);self.frees+=1
        self.m.mem_write(descriptor,bytes(12))
    def supply(self,descriptor,value):
        # Replacing an owned terminal/string value releases its previous reference.
        self.release(descriptor);self.supply_text(descriptor,value)
    def call(self,m,address,size,user):
        api=self.apis[address]
        if api in [100,101]:return super().call(m,address,size,user)
        require(m.reg_read(self.x.UC_X86_REG_RCX)==0x253ee076f88,'SEND_SDK_CONTEXT')
        return send.Original.call(self,m,address,size,user)
    def clear_native(self,descriptor):
        m,x=self.m,self.x;top=0x5001fef8
        m.mem_write(top,struct.pack('<Q',0x60000000));m.reg_write(x.UC_X86_REG_RSP,top);m.reg_write(x.UC_X86_REG_RCX,descriptor)
        m.emu_start(self.base,0x60000000,timeout=1000000,count=10000)
        require(m.reg_read(x.UC_X86_REG_RIP)==0x60000000,'STRING_DESTRUCTOR_DID_NOT_RETURN')

source=textwrap.dedent(inspect.getsource(send.Original.run))
source=source.replace('self.cursor=0x70001000;', 'self.cursor=0x70001000;self.live_allocs=set();')
source=source.replace("m.mem_write(self.base+cfg['slot'],b'\\0'*12)","m.mem_write(self.base+cfg['slot'],b'\\0'*12);m.mem_write(self.base+0x68410,struct.pack('<I',row['initial_error']))")
marker="    self.populate('request',req,row['request'],bool(row['symbol_null']));"
require(source.count(marker)==1,'SEND_INITIALIZER_MARKER')
source=source.replace(marker,"    for key,pointer in [('request',req),('result',res)]:\n        for field in self.schemas[key]['fields']:\n            if field['kind']=='s':m.mem_write(pointer+field['offset'],bytes(12))\n    m.mem_write(self.base+cfg['chart'],bytes(12))\n"+marker)
start=source.index('    # Consume the transient return value')
source=source[:start]+'''    output=struct.pack('<2i',row['id'],int(bool(m.reg_read(x.UC_X86_REG_RAX)&255)))+self.struct_bytes('request',req)+self.struct_bytes('result',res)+struct.pack('<2iQ',self.position,self.print_count,self.print_hash)+bytes(m.mem_read(self.base+0x68410,4))
    for key,pointer in [('request',req),('result',res)]:
        for field in self.schemas[key]['fields']:
            if field['kind']=='s':self.clear_native(pointer+field['offset'])
    self.clear_native(self.base+cfg['chart']);self.clear_native(self.base+cfg['slot'])
    require(not self.live_allocs and self.allocs==self.frees,'STRING_LIFETIME '+str((self.allocs,self.frees,sorted(self.live_allocs))))
    return output
'''
env=dict(send.__dict__,require=require);exec(compile(source,__file__,'exec'),env);Original.run=env['run']

def check_build(build):
    require(build and re.fullmatch('[a-z0-9-]{1,64}',build),'BAD_BUILD')
    receipt=HOME/'bang-chung/bien-dich'/build/'bien-nhan.json';data=json.loads(receipt.read_text(encoding='utf-8-sig'))
    require(data['target']==SCRIPT and data['errors']==data['warnings']==0,'BUILD_NOT_CLEAN')
    for name,digest in identity()['sources_sha256'].items():require(sha(SRC/name)==sha(MT/'MQL5'/name)==data['sources_sha256'][name],'BUILD_SOURCE_CHANGED')
    binary=MT/'MQL5'/Path(SCRIPT).with_suffix('.ex5')
    require(sha(binary)==data['binary_sha256']==sha(receipt.parent/binary.name),'BUILD_BINARY_CHANGED')
    return receipt,binary

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('mode',choices=['prepare','mql5','original','compare']);ap.add_argument('run');ap.add_argument('--build');a=ap.parse_args()
    require(re.fullmatch('[a-z0-9-]{1,48}',a.run),'BAD_RUN')
    folder=HOME/'bang-chung/kiem-gui-lenh'/a.run;rows=cases();current=identity();header=struct.pack('<3i',MAGIC,1,len(rows))
    if a.mode=='prepare':
        folder.mkdir(parents=True,exist_ok=False);(folder/'cases.bin').write_bytes(encode(rows));save(folder/'baseline.json',dict(current,cases=len(rows),inputs_sha256=sha(folder/'cases.bin'),**SCOPE));print(json.dumps(dict(cases=len(rows))));return
    before=json.loads((folder/'baseline.json').read_text());require(all(before[k]==v for k,v in current.items()) and (folder/'cases.bin').read_bytes()==encode(rows),'IDENTITY_CHANGED')
    if a.mode=='mql5':
        receipt,binary=check_build(a.build)
        command=f"Get-CimInstance Win32_Process | Where-Object {{ $_.ExecutablePath -eq '{MT/'terminal64.exe'}' -or $_.ExecutablePath -eq '{MT/'metaeditor64.exe'}' }} | Select-Object -ExpandProperty ProcessId"
        probe=subprocess.run(['powershell','-NoProfile','-Command',command],capture_output=True,text=True,creationflags=subprocess.CREATE_NO_WINDOW)
        require(probe.returncode==0 and not probe.stdout.strip(),'PRIVATE_MT5_BUSY')
        files=MT/'MQL5/Files/bot2-trade-send'/a.run;files.mkdir(parents=True,exist_ok=False);shutil.copyfile(folder/'cases.bin',files/'cases.bin')
        preset=MT/'MQL5/Presets'/('b2-send-'+a.run+'.set');ini=MT/('b2-send-'+a.run+'.ini')
        with preset.open('x',encoding='utf-16') as file:file.write('CheckRun='+a.run+'\n')
        with ini.open('x',encoding='utf-16') as file:file.write(f'[Experts]\nEnabled=0\nAllowLiveTrading=0\nAllowDllImport=0\n[StartUp]\nScript=bot-cua-toi-2\\Bot2TradeSendCheck\nScriptParameters={preset.name}\nSymbol=XAUUSD_NOCOST_V2\nPeriod=M15\nShutdownTerminal=1\n')
        proc=subprocess.Popen(f'"{MT/"terminal64.exe"}" /portable /config:"{ini}"',cwd=MT,creationflags=subprocess.CREATE_NO_WINDOW)
        try:code=proc.wait(timeout=120)
        except subprocess.TimeoutExpired:proc.terminate();proc.wait(timeout=30);raise RuntimeError('MT5_TIMEOUT')
        require(code==0,'MT5_FAILED');check_build(a.build)
        for name in ['mql5-results.bin','api-fixtures.bin']:
            with (files/name).open('rb') as source,(folder/name).open('xb') as target:shutil.copyfileobj(source,target,8*1024*1024)
        require(len(read_results(folder/'mql5-results.bin'))==len(rows),'MQL_CASE_COUNT')
        send.read_fixtures(folder/'api-fixtures.bin',len(rows),MAGIC)
        save(folder/'mql5-run.json',dict(current,cases=len(rows),result_sha256=sha(folder/'mql5-results.bin'),fixtures_sha256=sha(folder/'api-fixtures.bin'),build=a.build,build_receipt_sha256=sha(receipt),**SCOPE));print(json.dumps(dict(cases=len(rows))));return
    if a.mode=='original':
        mql=json.loads((folder/'mql5-run.json').read_text());require(all(mql[k]==v for k,v in current.items()) and mql['fixtures_sha256']==sha(folder/'api-fixtures.bin') and mql['result_sha256']==sha(folder/'mql5-results.bin'),'MQL_EVIDENCE_CHANGED')
        fixtures,casts,chart,digits=send.read_fixtures(folder/'api-fixtures.bin',len(rows),MAGIC);o=Original(fixtures,casts,chart,digits);output=bytearray(header);calls=0
        try:
            for row in rows:output+=o.run(row);calls+=o.position
        except Exception as error:save(folder/'failure.json',dict(case=row['id'],error=str(error),rip=hex(o.m.reg_read(o.x.UC_X86_REG_RIP)),live_allocs=sorted(o.live_allocs)));raise
        with (folder/'original-results.bin').open('xb') as file:file.write(output)
        require(len(read_results(folder/'original-results.bin'))==len(rows),'NATIVE_CASE_COUNT')
        save(folder/'original-run.json',dict(current,cases=len(rows),result_sha256=sha(folder/'original-results.bin'),fixtures_sha256=sha(folder/'api-fixtures.bin'),sdk_calls=calls,owned_strings_destroyed_after_output=True,**SCOPE));print(json.dumps(dict(cases=len(rows),sdk_calls=calls)));return
    for name in ['mql5','original']:
        report=json.loads((folder/(name+'-run.json')).read_text());require(all(report[k]==v for k,v in current.items()) and report['result_sha256']==sha(folder/(name+'-results.bin')) and report['fixtures_sha256']==sha(folder/'api-fixtures.bin'),'RESULT_CHANGED')
    native,mql=[read_results(folder/(name+'-results.bin')) for name in ['original','mql5']]
    require(len(native)==len(mql)==len(rows),'RESULT_COUNTS')
    failed=[i for i,(left,right) in enumerate(zip(native,mql)) if left!=right]
    save(folder/'comparison.json',dict(cases=len(rows),matched=len(rows)-len(failed),failed=len(failed),first_failures=failed[:10],**SCOPE));print(json.dumps(dict(cases=len(rows),matched=len(rows)-len(failed),failed=len(failed))));require(not failed,'RESULTS_DIFFER')
if __name__=='__main__':main()
