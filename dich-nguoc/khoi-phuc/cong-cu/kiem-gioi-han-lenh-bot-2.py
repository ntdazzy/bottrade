"""Đối chiếu cổng giới hạn lệnh bot2 với mã máy và MT5 riêng."""
import argparse,hashlib,importlib.util,json,re,struct,subprocess,shutil
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]; HOME=ROOT/'bot-cua-toi-2'; MT=ROOT.parent/'.local/mt5-bot3-thread-20261025'
BASE=0x253f2620000; FN=0x3d640; END=0x3d690; SDK=0x7ff79ff60000; CTX=0x253ee076f88; MASK=(1<<64)-1
CODE_SHA='ae4e9020f7f5f08d49774728bed14c17eb2bd26b6271c20da51bd3aaa446014f'; BODY_SHA='60c6ddcd58cbaf27a5ac887b6e701088a065c804ef111b9fdbc87111d06ca538'; EX5_SHA='390d8ab14fc213ff4b8cbe5084bec545526e62c6028516fe21219a59398ce795'
LOADER=ROOT/'cong-cu/kiem-gio-mua-he-bot-2.py'; spec=importlib.util.spec_from_file_location('b2loader',LOADER); loader=importlib.util.module_from_spec(spec); spec.loader.exec_module(loader)
MAGIC=0x4f4c5432; VERSION=2; ERROR_ADDR=0x68410

def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def save(path,value):
    raw=json.dumps(value,ensure_ascii=False,indent=2)+'\n'
    if path.exists():
        if path.read_text(encoding='utf-8')!=raw: raise ValueError('EVIDENCE_EXISTS '+str(path))
        return
    path.write_text(raw,encoding='utf-8',newline='\n')
def i32(v): return ((int(v)+0x80000000)&0xffffffff)-0x80000000
def fnv(words):
    h=0xcbf29ce484222325
    for word in words:
        for b in range(8): h=((h^((int(word)&MASK)>>(8*b)&255))*0x100000001b3)&MASK
    return h
def cases():
    limits=[0,1,-1,2,2147483647,2147483648,4294967295,4294967296,-2147483648,-2147483649,9223372036854775807,-9223372036854775808]
    totals=[-1,0,1,2,2147483647,-2147483648]
    errors=[0,65536,65537,131071]
    rows=[]
    for limit in limits:
        for total in totals:
            for error in errors:
                for account_error in errors:
                    rows.append(dict(id=len(rows),account_limit=limit,orders_total=total,last_error=error,account_error=account_error,orders_error=errors[(len(rows)+1)%len(errors)]))
    return rows
def encode(rows):
    return struct.pack('<3i',MAGIC,VERSION,len(rows))+b''.join(struct.pack('<iqiiii',r['id'],r['account_limit'],r['orders_total'],i32(r['last_error']),i32(r['account_error']),i32(r['orders_error'])) for r in rows)
def read_results(path):
    raw=Path(path).read_bytes(); m,v,n=struct.unpack_from('<3i',raw)
    if (m,v)!=(MAGIC,VERSION) or len(raw)!=12+n*28: raise ValueError('BAD_RESULT_SHAPE')
    return list(struct.iter_unpack('<2i2iQi',raw[12:]))

class Native(loader.Original):
    def __init__(self):
        super().__init__({}); self.ranges=[(0,0x57),(0x5c0,0x7d8),(FN,END)]
        self.apis[SDK+0x7973c0]=1; self.apis[SDK+0x7d81a0]=2
        for address in [SDK+0x7973c0,SDK+0x7d81a0]:
            page=address&~0xfff
            if not any(lo<=page<=hi for lo,hi,_ in self.m.mem_regions()): self.m.mem_map(page,4096)
            self.m.mem_write(address,b'\xc3'); self.m.hook_add(self.uc.UC_HOOK_CODE,self.call,begin=address,end=address)
        raw=bytes(self.m.mem_read(BASE+FN,END-FN))
        if hashlib.sha256(raw).hexdigest()!=BODY_SHA: raise ValueError('NATIVE_BODY_CHANGED')
    def call(self,m,address,size,user):
        api=self.apis[address]; x=self.x; reg=lambda n:m.reg_read(getattr(x,'UC_X86_REG_'+n))
        if reg('RCX')!=CTX: raise ValueError('SDK_CONTEXT')
        if api==1:
            if (reg('RDX')&0xffffffff)!=47: raise ValueError('ACCOUNT_PROPERTY')
            m.reg_write(x.UC_X86_REG_RAX,self.account_limit&MASK)
            if self.account_error: m.mem_write(BASE+ERROR_ADDR,struct.pack('<I',self.account_error&0xffffffff))
            self.trace_words += [1,self.account_limit,self.account_error]
        elif api==2:
            m.reg_write(x.UC_X86_REG_RAX,self.orders_total&MASK)
            if self.orders_error: m.mem_write(BASE+ERROR_ADDR,struct.pack('<I',self.orders_error&0xffffffff))
            self.trace_words += [2,self.orders_total,self.orders_error]
        else: raise ValueError('UNEXPECTED_API')
    def run(self,row):
        self.account_limit=row['account_limit']; self.orders_total=row['orders_total']; self.account_error=row['account_error']; self.orders_error=row['orders_error']; self.trace_words=[]
        for region,raw in self.regions:
            if region.get('kind')=='mutable_program_data': self.m.mem_write(region['base'],raw)
        for name in ['RAX','RBX','RCX','RDX','RSI','RDI','RBP','R8','R9','R10','R11','R12','R13','R14','R15']: self.m.reg_write(getattr(self.x,'UC_X86_REG_'+name),0)
        self.m.reg_write(self.x.UC_X86_REG_EFLAGS,0x202); self.m.mem_write(BASE+ERROR_ADDR,struct.pack('<I',row['last_error']&0xffffffff)); top=0x50020000-0x108; self.m.mem_write(top,struct.pack('<Q',0x60000000)); self.m.reg_write(self.x.UC_X86_REG_RSP,top)
        self.m.emu_start(BASE+FN,0x60000000,timeout=5000000,count=100000)
        if self.m.reg_read(self.x.UC_X86_REG_RIP)!=0x60000000: raise ValueError('NATIVE_DID_NOT_RETURN')
        calls=len(self.trace_words)//3; measured=struct.unpack('<I',self.m.mem_read(BASE+ERROR_ADDR,4))[0]
        return [row['id'],int(bool(self.m.reg_read(self.x.UC_X86_REG_RAX)&255)),int(self.trace_words[0]==1 if calls else 0),int(calls>1),fnv(self.trace_words),measured]

def identity():
    cap=HOME/'bang-chung/captures/luot-20261026-r1/00000253f2620000.bin'; ex5=Path(r'C:\Users\NTD\Desktop\BotTradeEA\local\market-demos-20261020\dich-nguoc-luot2\terminal\MQL5\Experts\Market\Goldbot One MT5.ex5')
    if sha(cap)!=CODE_SHA or sha(ex5)!=EX5_SHA: raise ValueError('ORIGINAL_IDENTITY_CHANGED')
    sources={n:sha(HOME/'source/MQL5'/n) for n in ['Include/bot-cua-toi-2/Bot2OrderLimit.mqh','Scripts/bot-cua-toi-2/Bot2OrderLimitCheck.mq5']}
    helpers={str(p.relative_to(ROOT)).replace('\\','/'):sha(p) for p in [Path(__file__),LOADER,ROOT/'cong-cu/kiem-gia-vao-bot-1-3.py',ROOT/'cong-cu/kiem-khoi-luong-hop-le-bot-1-3.py']}
    return dict(original_ex5_sha256=EX5_SHA,capture_code_sha256=CODE_SHA,native_body_sha256=BODY_SHA,sources_sha256=sources,helpers_sha256=helpers)
def verify_build(build,current):
    receipt=HOME/'bang-chung/bien-dich'/build/'bien-nhan.json'; r=json.loads(receipt.read_text(encoding='utf-8-sig')); target='Scripts/bot-cua-toi-2/Bot2OrderLimitCheck.mq5'; binary=MT/'MQL5'/Path(target).with_suffix('.ex5')
    if r['target']!=target or r['errors']!=0 or r['warnings']!=0 or sha(binary)!=r['binary_sha256'] or sha(receipt.parent/binary.name)!=r['binary_sha256']: raise ValueError('BUILD_NOT_VERIFIED')
    for n,d in current['sources_sha256'].items():
        if r['sources_sha256'][n]!=d or sha(MT/'MQL5'/n)!=d: raise ValueError('BUILD_SOURCE_CHANGED')
    return receipt,binary
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('mode',choices=['prepare','original','mql5','compare']); ap.add_argument('run'); ap.add_argument('--build',default=''); a=ap.parse_args()
    if not re.fullmatch('[a-z0-9-]{1,48}',a.run): raise ValueError('BAD_RUN')
    out=HOME/'bang-chung/kiem-gioi-han-lenh'/a.run; rows=cases(); current=identity()
    if a.mode=='prepare':
        out.mkdir(parents=True,exist_ok=False); (out/'cases.bin').write_bytes(encode(rows)); save(out/'cases.json',rows); save(out/'baseline.json',dict(**current,cases=len(rows),cases_sha256=sha(out/'cases.bin'))); print(json.dumps({'cases':len(rows)})); return
    baseline=json.loads((out/'baseline.json').read_text());
    if any(baseline[k]!=v for k,v in current.items()) or sha(out/'cases.bin')!=baseline['cases_sha256']: raise ValueError('INPUTS_CHANGED')
    if a.mode=='original':
        native=Native(); values=[native.run(row) for row in rows];
        with (out/'original-results.bin').open('xb') as f: f.write(struct.pack('<3i',MAGIC,VERSION,len(values))+b''.join(struct.pack('<2i2iQi',v[0],v[1],v[2],v[3],v[4],i32(v[5])) for v in values))
        save(out/'original-run.json',dict(**current,cases=len(values),result_sha256=sha(out/'original-results.bin'))); print(json.dumps({'cases':len(values)})); return
    if a.mode=='mql5':
        receipt,binary=verify_build(a.build,current); files=MT/'MQL5/Files/bot2-order-limit'/a.run; files.mkdir(parents=True,exist_ok=False); shutil.copyfile(out/'cases.bin',files/'cases.bin'); preset=MT/'MQL5/Presets'/('b2-'+a.run+'.set'); preset.write_text('CheckRun='+a.run+'\n',encoding='utf-16'); ini=MT/('b2-order-limit-'+a.run+'.ini'); ini.write_text('[Experts]\nEnabled=0\nAllowLiveTrading=0\nAllowDllImport=0\n[StartUp]\nScript=bot-cua-toi-2\\Bot2OrderLimitCheck\nScriptParameters='+preset.name+'\nSymbol=XAUUSD_NOCOST_V2\nPeriod=M15\nShutdownTerminal=1\n',encoding='utf-16'); code=subprocess.run(f'"{MT/"terminal64.exe"}" /portable /config:"{ini}"',cwd=MT,creationflags=subprocess.CREATE_NO_WINDOW,timeout=120).returncode; result=files/'mql5-results.bin'
        if code!=0 or not result.is_file(): raise RuntimeError('MQL5_RESULTS_MISSING '+str(code))
        shutil.copyfile(result,out/'mql5-results.bin'); save(out/'mql5-run.json',dict(**current,cases=len(rows),build=a.build,build_receipt_sha256=sha(receipt),result_sha256=sha(out/'mql5-results.bin'),binary_sha256=sha(binary))); print(json.dumps({'cases':len(rows)})); return
    for n in ['original','mql5']:
        r=json.loads((out/(n+'-run.json')).read_text());
        if any(r[k]!=v for k,v in current.items()) or r['result_sha256']!=sha(out/(n+'-results.bin')): raise ValueError('RUN_CHANGED')
    original=read_results(out/'original-results.bin'); rebuilt=read_results(out/'mql5-results.bin')
    if len(original)!=len(rows) or len(rebuilt)!=len(rows): raise ValueError('RESULT_COUNT_MISMATCH')
    failed=[]
    for index,(x,y) in enumerate(zip(original,rebuilt)):
        if x[0]!=rows[index]['id'] or y[0]!=rows[index]['id']: raise ValueError('RESULT_ID_ORDER_MISMATCH')
        if x!=y: failed.append(index)
    result=dict(cases=len(rows),matched=len(rows)-len(failed),failed=len(failed),first_failures=failed[:10],scope='Bot2 native RVA 0x3d640 only; whole EA not covered.')
    save(out/'comparison.json',result); print(json.dumps(result)); raise SystemExit(bool(failed))
if __name__=='__main__': main()
