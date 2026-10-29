"""Compare native HTTP time-offset bodies with MQL5 using supplied responses.

prepare|mql5 --build BUILD|original|compare BOT RUN. No network requests or
message boxes are executed. Real MQL5 string/date conversions provide SDK replies.
"""
import argparse,calendar,hashlib,importlib.util,json,os,re,shutil,struct,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];MAGIC=0x55544331;MASK=(1<<64)-1;SDK=0x7ff683f20000
PINS={1:dict(fn=0x17d20,end=0x18789,body='4fa6856caa338fbbf2fb4f5587acb355c4427fa46c29d400571162fb29501b0e',base=0x23e5aa10000,ctx=0x23e575eae78,error=0x6a410,string=0x6a43c,terminal='820755052E4765D7D56E6DAAFBB28091',name='Gold Trade Pro MT5',ex5='a3b0de423a06e10ebedc279307b93d7cb9188ba2bb5de77131a913c865b0e922'),
      3:dict(fn=0x20150,end=0x20bb9,body='12af2875eac98743caf666cef66393a2dca7900e3ea8f6c509ad82f25ca49ca8',base=0x17156250000,ctx=0x171514ca538,error=0x1d6e10,string=0x1d6e3c,terminal='D0E8209F77C8CF37AD8BF550E51FF075',name='The Gold Reaper MT5',ex5='ee063d3d87490afe24e2f4ce85f6b05659320e297b102efd70207f71ca2feb83')}
LOADER=ROOT/'cong-cu/kiem-muc-gia-bot-1-3.py';spec=importlib.util.spec_from_file_location('utc_machine',LOADER);loader=importlib.util.module_from_spec(spec);spec.loader.exec_module(loader)
SCOPE=dict(whole_bot_complete=False,full_ea=False,native_body_executed=True,terminal_replies_supplied=True,initial_runtime_scratch_supplied=True,network_executed=False,message_boxes_shown=False,
 limits=['Only the complete broker-hour-offset function. HTTP responses, clocks and optional date-conversion replies are supplied; real MQL5 string/date conversions are recorded. First/second no-write failures preserve the native buffer and compare the hour read by the caller; unobserved stack fields need not equal MQL5 layout. Successful runtime allocation and array release are supplied; allocation failure is not covered. Dispatcher, startup, rendered UI and paired full EAs remain separate.'])
def require(ok,message):
    if not ok:raise ValueError(message)
def sha(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def save(path,value):
    with path.open('x',encoding='utf-8') as f:json.dump(value,f,indent=2,ensure_ascii=False)
def signed(value,bits=64):return (value+(1<<(bits-1)))%(1<<bits)-(1<<(bits-1))
def cases():
    rows=[];day=calendar.timegm((2026,1,1,0,0,0))
    def add(body,now=None,http=200,error=0,mode=0,hours=(0,0),tag='normal'):
        rows.append(dict(id=len(rows),body=body.hex(),now=now or [day+7200]*3,http=http,error=error,mode=mode,hours=hours,initial=65553,tag=tag))
    def html(stamp):return ('<input name="serverTimeStamp" value="'+str(stamp)+'" />').encode()
    for current in range(24):
        for server in range(24):add(html(day+server*3600),[day+current*3600]*3)
    for status in [-1,0,200,404,500]:
        for body in [b'',b'999',b'999\0ignored',b'x',b'x'*24+b'0000000000',html(day),b'"serverTimeStamp" value="bad"',b'"serverTimeStamp" value="0000000000"']:
            for now in [[0,0,0],[day+7200]*3]:add(body,now,http=status,error=65537,tag='http-and-malformed')
    for difference in [-86401,-86400,-86399,0,86400,86401]:add(html(day+difference),[day]*3,tag='timestamp-age')
    for left,right in [(-2147483648,2147483647),(2147483647,-2147483648),(2147483647,0),(-2147483648,0),(-37,0),(-36,0),(-13,0),(-12,0),(12,0),(13,0),(36,0),(37,0),(0,0)]:
        add(html(day),mode=1,hours=(left,right),tag='supplied-int32-hours')
    add(html(day),mode=2,tag='second-date-call-no-write')
    add(html(day),[day,day+23*3600,day+86401],tag='clock-changes-between-reads')
    for mode in [3,4]:
        for stamp in [day,day+23*3600,0]:add(html(stamp),mode=mode,tag='first-or-both-date-calls-no-write')
        add(html(0),[0,0,0],mode=mode,tag='epoch-date-calls-no-write')
    return rows
def encode(rows):
    raw=bytearray(struct.pack('<3i',MAGIC,1,len(rows)))
    for r in rows:
        body=bytes.fromhex(r['body']);raw+=struct.pack('<7i3qi',r['id'],r['http'],r['error'],r['mode'],*r['hours'],r['initial'],*r['now'],len(body))+body
    return raw
class Reader:
    def __init__(self,raw):self.raw=raw;self.pos=0
    def take(self,fmt):
        result=struct.unpack_from('<'+fmt,self.raw,self.pos);self.pos+=struct.calcsize('<'+fmt);return result
    def block(self):
        n,=self.take('i');require(0<=n<=len(self.raw)-self.pos,'BAD_BLOCK');value=self.raw[self.pos:self.pos+n];self.pos+=n;return value
    def text(self):
        n,=self.take('i')
        if n==-1:return None
        require(0<=n<=100000 and 2*n<=len(self.raw)-self.pos,'BAD_TEXT');value=self.raw[self.pos:self.pos+2*n].decode('utf-16-le');self.pos+=2*n;return value
def fixtures(path,count):
    r=Reader(path.read_bytes());require(r.take('3i')==(MAGIC,1,count),'FIXTURE_HEADER');out=[[] for _ in range(count)]
    while r.pos<len(r.raw):
        cid,api,before,*tail=r.take('iiI4qI');require(0<=cid<count and 1<=api<=9,'FIXTURE_ID');texts=[r.text() for _ in range(5)];payload=r.block();out[cid].append((api,before,tail[:4],tail[4],texts,payload))
    require(r.pos==len(r.raw),'FIXTURE_TRAILING');return out
def results(path,count):
    raw=path.read_bytes();require(len(raw)==12+count*16 and struct.unpack_from('<3i',raw)==(MAGIC,1,count),'RESULT_SHAPE');values=list(struct.iter_unpack('<4i',raw[12:]));require([v[0] for v in values]==list(range(count)),'RESULT_IDS');return values

class Native(loader.Original):
    def __init__(self,bot,records):
        super().__init__(bot);self.pin=PINS[bot];self.records=records;require(self.base==self.pin['base'],'CODE_BASE')
        require(hashlib.sha256(bytes(self.m.mem_read(self.base+self.pin['fn'],self.pin['end']-self.pin['fn']))).hexdigest()==self.pin['body'],'BODY_CHANGED')
        self.apis={SDK+k:v for k,v in {0x7b5df0:1,0x7ce920:2,0x7ce4f0:3,0x7d1c40:4,0x7d1f60:5,0x7b49f0:6,0x7b16a0:9,0x7cf6c0:10,0x7a9d20:11,0x7d1190:100,0x7d1200:101}.items()}
        for address in self.apis:
            if not any(lo<=address<=hi for lo,hi,_ in self.m.mem_regions()):self.m.mem_map(address&~4095,4096)
            self.m.mem_write(address,b'\xc3');self.m.hook_add(self.uc.UC_HOOK_CODE,self.call,begin=address,end=address)
        self.m.mem_map(0x70000000,0x200000);self.m.hook_add(self.uc.UC_HOOK_CODE,self.visit)
    def visit(self,m,address,size,user):
        require(address in self.apis or self.base<=address<self.base+0x7d8 or self.base+self.pin['fn']<=address<self.base+self.pin['end'],'UNEXPECTED_CODE '+hex(address))
    def value(self,address,fmt='Q'):return struct.unpack('<'+fmt,self.m.mem_read(address,struct.calcsize('<'+fmt)))[0]
    def text(self,descriptor):
        pointer=self.value(descriptor+4)
        if not pointer:return None
        n=self.value(pointer-4,'I');require(n<=100000,'STRING_LENGTH');return bytes(self.m.mem_read(pointer,2*n)).decode('utf-16-le')
    def allocate(self,n):
        require(0<=n<=100000,'ALLOCATION_SIZE');pointer=self.cursor;self.cursor+=(12+(n+1)*2+15)&~15;require(self.cursor<0x70200000,'HEAP_LIMIT')
        self.m.mem_write(pointer,struct.pack('<3I',n+1,0,0)+bytes((n+1)*2));self.owned.add(pointer);return pointer
    def release(self,descriptor):
        pointer=self.value(descriptor+4)
        if pointer and pointer-12 in self.owned:
            refs=self.value(pointer-8,'I');require(refs>0,'STRING_REFS')
            self.m.mem_write(pointer-8,struct.pack('<I',refs-1))
            if refs==1:self.owned.remove(pointer-12)
    def put_text(self,descriptor,value):
        self.release(descriptor)
        if value is None:self.m.mem_write(descriptor,bytes(12));return
        raw=value.encode('utf-16-le');n=len(raw)//2;pointer=self.allocate(n);self.m.mem_write(pointer+4,struct.pack('<2I',1,n)+raw+b'\0\0');self.m.mem_write(descriptor,struct.pack('<IQ',n+1,pointer+12))
    def event(self,api):
        require(self.position<len(self.events),'EXTRA_API '+str(api));event=self.events[self.position];self.position+=1
        require(event[0]==api,'API_ORDER '+str((self.row['id'],self.position,event[0],api)))
        require(self.value(self.base+self.pin['error'],'I')==event[1],'ERROR_BEFORE '+str((self.row['id'],api,self.value(self.base+self.pin['error'],'I'),event[1])))
        return event[2:]
    def call(self,m,address,size,user):
        x=self.x;reg=lambda n:m.reg_read(getattr(x,'UC_X86_REG_'+n));api=self.apis.get(address);sp=reg('RSP')
        require(reg('RCX')==self.pin['ctx'],'SDK_CONTEXT '+str(api))
        if api==100:m.reg_write(x.UC_X86_REG_RAX,self.allocate(reg('RDX')&0xffffffff));return
        if api==101:
            pointer=reg('RDX');require(pointer in self.owned,'FREE_UNKNOWN '+hex(pointer));self.owned.remove(pointer);return
        if api==11:
            descriptor=reg('RDX');require(descriptor in self.arrays,'ARRAY_RELEASE_UNKNOWN');self.arrays.remove(descriptor);m.mem_write(descriptor+8,bytes(44));self.array_frees+=1;return
        if api==10:
            value=signed(reg('RDX'));require(reg('R8')==0x52,'CAST_KIND');require(self.position<len(self.events),'CAST_WITHOUT_LOG')
            next_event=self.events[self.position];text='GMT_Offset detected: '+str(value);require(next_event[0]==6 and next_event[4][0]==text,'CAST_AND_LOG_VALUE')
            self.put_text(reg('R9'),str(value));return
        if api==6:
            require(reg('RDX')==2 and reg('R9')==0x590008,'PRINT_HEADER');count=reg('R8');label=self.text(self.value(sp+40))
            if count==1:kind=6;number=0
            else:
                require(count==2,'PRINT_COUNT');tag=self.value(sp+48,'I');kind=8 if tag==0x540005 else 7;require(tag in [0x540005,0x520004],'PRINT_TYPE '+hex(tag));number=signed(self.value(sp+56),32 if kind==7 else 64)
            args,error,texts,payload=self.event(kind);require(args==[number,0,0,0] and texts==[label,None,None,None,None] and not payload,'PRINT_ARGUMENTS')
        else:
            args,error,texts,payload=self.event(api)
            if api==1:
                data=self.value(sp+56);result=self.value(sp+72);headers=self.value(sp+80)
                require(args==[signed(self.value(sp+48,'I'),32),signed(self.value(sp+64,'I'),32),self.row['http'],self.value(data+8,'i')],'HTTP_ARGUMENTS')
                require(texts[:4]==[self.text(reg('RDX')),self.text(reg('R8')),self.text(reg('R9')),self.text(self.value(sp+40))] and texts[:4]==['GET','https://www.worldtimeserver.com/time-zones/utc/',None,None],'HTTP_STRINGS')
                require(args[:2]==[10000,0] and args[3]==0 and not payload,'HTTP_DATA')
                body=bytes.fromhex(self.row['body']);pointer=self.cursor;self.cursor+=(len(body)+15)&~15;m.mem_write(pointer,body or b'\0');m.mem_write(result+8,struct.pack('<i',len(body)));m.mem_write(result+28,struct.pack('<Q',pointer));self.arrays={data,result}
                self.put_text(headers,texts[4]);m.reg_write(x.UC_X86_REG_RAX,args[2]&MASK)
            elif api==2:
                descriptor=reg('RDX');n=self.value(descriptor+8,'i');require(args==[reg('R8'),signed(reg('R9'),32),self.value(sp+40,'I'),n] and args[:3]==[0,-1,0],'DECODE_ARGUMENTS')
                require(bytes(m.mem_read(self.value(descriptor+28),n))==bytes.fromhex(self.row['body']),'DECODE_BYTES');self.put_text(self.base+self.pin['string'],texts[0])
            elif api==3:
                require(texts==[self.text(reg('RDX')),None,None,None,None] and args[1:]==[0,0,0],'PARSED_SUBSTRING '+str((self.row['id'],texts[0],self.text(reg('RDX')))));m.reg_write(x.UC_X86_REG_RAX,args[0]&MASK)
            elif api==4:
                require(reg('RDX')==0 and self.now_index<3 and args==[self.now_index,self.row['now'][self.now_index],0,0] and texts==[None]*5,'CLOCK_ARGUMENTS');self.now_index+=1;m.reg_write(x.UC_X86_REG_RAX,args[1]&MASK)
            elif api==5:
                require(args[0]==signed(reg('RDX')) and args[2:]==[self.date_index,self.row['mode']] and len(payload)==32 and texts==[None]*5,'DATE_ARGUMENTS')
                no_write=(self.row['mode']==2 and self.date_index==1) or (self.row['mode']==3 and self.date_index==0) or self.row['mode']==4
                if no_write:
                    require(args[1]==0 and self.value(reg('R8')+12,'i')==struct.unpack_from('<i',payload,12)[0],'DATE_NO_WRITE_HOUR')
                    if self.row['mode']==2:require(bytes(m.mem_read(reg('R8'),32))==payload,'DATE_NO_WRITE_BUFFER')
                else:m.mem_write(reg('R8'),payload)
                self.date_index+=1;m.reg_write(x.UC_X86_REG_RAX,args[1])
            elif api==9:
                require(args==[signed(reg('R9'),32),1,0,0] and texts==[self.text(reg('RDX')),self.text(reg('R8')),None,None,None] and args[0]==64 and not payload,'MESSAGE_ARGUMENTS');m.reg_write(x.UC_X86_REG_RAX,1)
            else:raise ValueError('UNEXPECTED_API '+str(api))
        m.mem_write(self.base+self.pin['error'],struct.pack('<I',error))
    def run(self,row):
        self.row=row;self.events=self.records[row['id']];self.position=self.now_index=self.date_index=self.array_frees=0;self.cursor=0x70001000;self.owned=set();self.arrays=set()
        for region,raw in self.regions:
            if region.get('kind')=='mutable_program_data':self.m.mem_write(region['base'],raw)
        m,x=self.m,self.x;m.mem_write(0x50000000,bytes(0x20000));m.mem_write(self.base+self.pin['error'],struct.pack('<I',row['initial']))
        # The snapshot's scratch pointer targets an uncaptured heap object.
        # Supply an empty SDK scratch string before entering the tested function.
        m.mem_write(self.base+self.pin['string'],bytes(12))
        saved={n:0x12340000+i for i,n in enumerate(['RBX','RBP','RDI','RSI','R12','R13','R14','R15'])}
        for n in ['RAX','RBX','RCX','RDX','RSI','RDI','RBP','R8','R9','R10','R11','R12','R13','R14','R15']:m.reg_write(getattr(x,'UC_X86_REG_'+n),saved.get(n,0))
        top=0x50020000-0x108;m.mem_write(top,struct.pack('<Q',0x60000000));m.reg_write(x.UC_X86_REG_RSP,top);m.reg_write(x.UC_X86_REG_EFLAGS,0x202)
        m.emu_start(self.base+self.pin['fn'],0x60000000,timeout=5000000,count=1000000)
        require(m.reg_read(x.UC_X86_REG_RIP)==0x60000000 and m.reg_read(x.UC_X86_REG_RSP)==top+8 and self.position==len(self.events),'RETURN_SEQUENCE')
        require(all(m.reg_read(getattr(x,'UC_X86_REG_'+n))==v for n,v in saved.items()),'SAVED_REGISTERS')
        scratch=self.value(self.base+self.pin['string']+4)-12
        retained={scratch} if scratch in self.owned else set()
        require(self.owned==retained and all(self.value(p+4,'I')==1 for p in retained) and not self.arrays and self.array_frees==2,'LIFETIME '+str((len(self.owned),self.arrays,self.array_frees)))
        return row['id'],signed(m.reg_read(x.UC_X86_REG_RAX),32),self.value(self.base+self.pin['error'],'I'),self.position

def identity(bot):
    home=ROOT/f'bot-cua-toi-{bot}';pin=PINS[bot];ex5=Path.home()/'AppData/Roaming/MetaQuotes/Terminal'/pin['terminal']/'MQL5/Experts/Market'/(pin['name']+'.ex5');require(sha(ex5)==pin['ex5'],'EX5_CHANGED')
    files=[home/f'source/MQL5/Include/bot-cua-toi-{bot}/Bot{bot}BrokerTimeOffset.mqh',home/f'source/MQL5/Scripts/bot-cua-toi-{bot}/Bot{bot}BrokerTimeOffsetCheck.mq5']
    return dict(original_ex5_sha256=pin['ex5'],native_body_sha256=pin['body'],sources_sha256={p.relative_to(home/'source/MQL5').as_posix():sha(p) for p in files},helpers_sha256={p.relative_to(ROOT).as_posix():sha(p) for p in [Path(__file__),LOADER]})
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('mode',choices=['prepare','mql5','original','compare','reuse-mql5']);ap.add_argument('bot',type=int,choices=[1,3]);ap.add_argument('run');ap.add_argument('--build');ap.add_argument('--reference');a=ap.parse_args();require(re.fullmatch('[a-z0-9-]{1,48}',a.run),'BAD_RUN')
    rows=cases();home=ROOT/f'bot-cua-toi-{a.bot}';folder=home/'bang-chung/kiem-gio-chuan'/a.run;current=identity(a.bot)
    read=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
    if a.mode=='prepare':
        folder.mkdir(parents=True,exist_ok=False);(folder/'cases.bin').write_bytes(encode(rows));save(folder/'baseline.json',dict(current,cases=len(rows),inputs_sha256=sha(folder/'cases.bin'),**SCOPE));print(json.dumps(dict(cases=len(rows))));return
    baseline=read(folder/'baseline.json');require(all(baseline[k]==v for k,v in current.items()) and (folder/'cases.bin').read_bytes()==encode(rows),'INPUTS_CHANGED')
    if a.mode=='reuse-mql5':
        require(a.reference and a.reference!=a.run and re.fullmatch('[a-z0-9-]{1,48}',a.reference),'BAD_REFERENCE')
        old=folder.parent/a.reference;prior=read(old/'mql5-run.json');require(prior['sources_sha256']==current['sources_sha256'] and (old/'cases.bin').read_bytes()==encode(rows),'REUSE_SOURCE_OR_CASES_CHANGED')
        receipt=home/'bang-chung/bien-dich'/prior['build']/'bien-nhan.json';build=read(receipt)
        require(sha(receipt)==prior['build_receipt_sha256'] and build['errors']==build['warnings']==0 and build['target']==f'Scripts/bot-cua-toi-{a.bot}/Bot{a.bot}BrokerTimeOffsetCheck.mq5','REUSE_BUILD_CHANGED')
        require(all(build['sources_sha256'][n]==v for n,v in current['sources_sha256'].items()) and sha(receipt.parent/Path(build['target']).with_suffix('.ex5').name)==build['binary_sha256'],'REUSE_BUILD_BYTES_CHANGED')
        require(sha(old/'mql5-results.bin')==prior['result_sha256'] and sha(old/'api-fixtures.bin')==prior['fixtures_sha256'] and (old/'script-status.bin').read_bytes()==struct.pack('<2i',0,len(rows)),'REUSE_OUTPUT_CHANGED')
        results(old/'mql5-results.bin',len(rows))
        for name in ['mql5-results.bin','api-fixtures.bin','script-status.bin']:os.link(old/name,folder/name)
        save(folder/'mql5-run.json',dict(current,cases=len(rows),build=prior['build'],build_receipt_sha256=sha(receipt),result_sha256=prior['result_sha256'],fixtures_sha256=prior['fixtures_sha256'],mql5_reused_from=a.reference,reference_run_sha256=sha(old/'mql5-run.json'),**SCOPE));print(json.dumps(dict(cases=len(rows),reused=a.reference)));return
    if a.mode=='mql5':
        mt=ROOT.parent/f'.local/mt5-bot{a.bot}-thread-20261025';receipt=home/'bang-chung/bien-dich'/a.build/'bien-nhan.json';build=read(receipt);script=f'Scripts/bot-cua-toi-{a.bot}/Bot{a.bot}BrokerTimeOffsetCheck.mq5';binary=mt/'MQL5'/Path(script).with_suffix('.ex5')
        require(build['target']==script and build['errors']==build['warnings']==0 and sha(binary)==build['binary_sha256']==sha(receipt.parent/binary.name),'BUILD_CHANGED')
        require(all(sha(mt/'MQL5'/n)==build['sources_sha256'][n]==v for n,v in current['sources_sha256'].items()),'BUILD_SOURCE_CHANGED')
        files=mt/f'MQL5/Files/bot{a.bot}-broker-time-offset'/a.run;files.mkdir(parents=True,exist_ok=False);shutil.copyfile(folder/'cases.bin',files/'cases.bin')
        preset=mt/'MQL5/Presets'/('utc-'+a.run+'.set');ini=mt/('utc-'+a.run+'.ini');preset.write_text('CheckRun='+a.run+'\n',encoding='utf-16');ini.write_text(f'[Experts]\nEnabled=0\nAllowLiveTrading=0\nAllowDllImport=0\n[StartUp]\nScript=bot-cua-toi-{a.bot}\\Bot{a.bot}BrokerTimeOffsetCheck\nScriptParameters={preset.name}\nSymbol=XAUUSD_NOCOST_V2\nPeriod=M15\nShutdownTerminal=1\n',encoding='utf-16')
        proc=subprocess.Popen(f'"{mt/"terminal64.exe"}" /portable /config:"{ini}"',cwd=mt,creationflags=subprocess.CREATE_NO_WINDOW)
        try:code=proc.wait(timeout=120)
        except subprocess.TimeoutExpired:proc.terminate();proc.wait(timeout=30);raise RuntimeError('MT5_TIMEOUT')
        require(code==0 and (files/'script-status.bin').read_bytes()==struct.pack('<2i',0,len(rows)),'SCRIPT_FAILED')
        for name in ['mql5-results.bin','api-fixtures.bin','script-status.bin']:
            with (folder/name).open('xb') as f:f.write((files/name).read_bytes())
        results(folder/'mql5-results.bin',len(rows));save(folder/'mql5-run.json',dict(current,cases=len(rows),build=a.build,build_receipt_sha256=sha(receipt),result_sha256=sha(folder/'mql5-results.bin'),fixtures_sha256=sha(folder/'api-fixtures.bin'),**SCOPE));print(json.dumps(dict(cases=len(rows))));return
    if a.mode=='original':
        native=Native(a.bot,fixtures(folder/'api-fixtures.bin',len(rows)));values=[]
        for row in rows:
            try:values.append(native.run(row))
            except Exception as error:raise RuntimeError(f'case={row["id"]} tag={row["tag"]}: {error}') from error
        with (folder/'original-results.bin').open('xb') as f:f.write(struct.pack('<3i',MAGIC,1,len(rows))+b''.join(struct.pack('<4i',*v) for v in values))
        save(folder/'original-run.json',dict(current,cases=len(rows),sdk_calls=sum(v[3] for v in values),result_sha256=sha(folder/'original-results.bin'),fixtures_sha256=sha(folder/'api-fixtures.bin'),**SCOPE));print(json.dumps(dict(cases=len(rows),sdk_calls=sum(v[3] for v in values))));return
    for name in ['mql5','original']:
        report=read(folder/(name+'-run.json'));require(all(report[k]==v for k,v in current.items()) and report['result_sha256']==sha(folder/(name+'-results.bin')) and report['fixtures_sha256']==sha(folder/'api-fixtures.bin'),'RUN_CHANGED')
    native,mql=[results(folder/(n+'-results.bin'),len(rows)) for n in ['original','mql5']];failed=[i for i,(x,y) in enumerate(zip(native,mql)) if x!=y]
    report=dict(cases=len(rows),matched=len(rows)-len(failed),failed=len(failed),first_failures=failed[:10],**SCOPE);save(folder/'comparison.json',report);print(json.dumps(report));require(not failed,'RESULTS_DIFFER')
if __name__=='__main__':main()
