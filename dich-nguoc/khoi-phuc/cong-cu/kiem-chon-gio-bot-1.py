"""Compare the complete bot1 clock controller with real DST/HTTP child bodies.

generate | prepare|mql5(--build)|original|compare RUN. Native 1128e..11bd6;
caller frame and SDK replies supplied. Earlier prefix and following daily flow excluded.
"""
import argparse,calendar,copy,hashlib,importlib.util,json,re,shutil,struct,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];SRC=ROOT/'bot-cua-toi-1/source/MQL5';MAGIC=0x54434c31;MASK=(1<<64)-1
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
clock=module('controller_clock','kiem-gio-chuan-bot-1-3.py');pub=module('controller_publication','kiem-ban-git-quan-ly.py')
require,sha,save=clock.require,clock.sha,clock.save;SCRIPT=SRC/'Scripts/bot-cua-toi-1/Bot1BrokerTimeControllerCheck.mq5';TEMPLATE=SCRIPT.with_name('Bot1BrokerTimeOffsetCheck.mq5')
FIELDS=[(0x6a650,'B'),(0x6a658,'i'),(0x6a660,'i'),(0x69f60,'B'),(0x69f61,'B'),(0x69f62,'B'),(0x69f64,'i'),(0x69f68,'i'),(0x68320,'q')]
SCOPE=dict(whole_bot_complete=False,full_ea=False,native_controller_executed=True,native_dst_and_http_bodies_executed=True,terminal_replies_supplied=True,initial_frame_and_scratch_supplied=True,network_executed=False,message_boxes_shown=False,
 limits=['Native clock controller from 1128e through UTC storage at 11bd3, before daily-loss processing. Real AmericanDST and HTTP-offset bodies execute in the same memory. SDK date/string/math results are measured from MQL5; HTTP/clock/tester replies and caller state are supplied. Allocation faults, all no-write calendar failures, preceding account/authorization flow and paired complete EAs remain outside this cohort.'])
def stamp(year,month,day,hour=12):return calendar.timegm((year,month,day,hour,0,0))
def cases():
    rows=[]
    def add(now,auto=1,flags=(0,0,0),detected=2,winter=2,summer=3,tester=0,http=(200,200),times=None,tag='cache-matrix'):
        body=('<input name="serverTimeStamp" value="'+str(now-7200)+'" />').encode()
        rows.append(dict(id=len(rows),body=body.hex(),now=times or [now]*3,http=http[0],again=http[1],error=65537 if -1 in http else 0,mode=0,hours=(0,0),initial=65553,
            state=[auto,winter,summer,*flags,-77,detected,12345],tester=tester,gmt=now-7200,tag=tag))
    for now in [stamp(2026,1,15),stamp(2026,3,20),stamp(2026,7,15),stamp(2026,10,28)]:
        for auto in [0,1,2,255]:
            for us in [0,1,2,255]:
                for eu in [0,1,2,255]:
                    for ready in [0,1,2,255]:add(now,auto,(us,eu,ready))
    for month,day in [(3,7),(3,8),(3,9),(3,28),(3,29),(3,30),(10,24),(10,25),(10,26),(10,31),(11,1),(11,2)]:
        for flags in [(0,0,1),(1,1,1),(1,0,1)]:add(stamp(2026,month,day),flags=flags,tag='US-EU-boundaries')
    for http in [(200,200),(-1,200),(-1,-1)]:
        for flags in [(0,0,0),(0,0,1),(1,1,1),(1,0,1)]:
            for now in [stamp(2026,1,15),stamp(2026,3,20),stamp(2026,7,15)]:add(now,flags=flags,http=http,tag='retry-and-fallback')
    for tester in [-1,0,1,2]:
        for value in [-2147483648,-1,0,2,596524,2147483647]:
            add(stamp(2026,1,15),flags=(0,0,1),winter=value,detected=value,tester=tester,tag='manual-32-vs-detected-64')
            add(stamp(2026,1,15),flags=(0,0,1),winter=value,detected=999,tester=tester,tag='cached-failure-uses-GMT')
    for year in [1986,1987,2006,2007,2024]:add(stamp(year,7,15),tag='DST-eras')
    add(stamp(2026,12,31),times=[stamp(2026,12,31),stamp(2027,1,1),stamp(2026,12,31)],tag='changing-year')
    return rows
def encode(rows):return struct.pack('<3i',MAGIC,1,len(rows))+b''.join(clock.encode([r])[12:]+struct.pack('<9qiqi',*r['state'],r['tester'],r['gmt'],r['again']) for r in rows)
def render():
    code=TEMPLATE.read_text(encoding='utf-8-sig').replace('0x55544331','0x54434c31').replace('bot1-broker-time-offset','bot1-broker-time-controller')
    code=code.replace('input string CheckRun="";','input string CheckRun="";\nint TesterReply,AgainCode,HttpIndex;long GmtReply;\nvoid WriteClockState(const int handle);\nunion ControllerBits { double value;ulong bits; };\nlong ControllerWord(const double value) { ControllerBits n;n.value=value;return (long)n.bits; }',1)
    marker='FileWriteInteger(FixtureFile,(int)before);';require(code.count(marker)==1,'SNAPSHOT_MARKER');code=code.replace(marker,marker+'WriteClockState(FixtureFile);',1)
    code=code.replace('const uint before=(uint)GetLastError();BeginApi(1,before);','const uint before=(uint)GetLastError();const int reply=HttpIndex++==0?HttpCode:AgainCode;BeginApi(1,before);',1)
    code=code.replace('timeout,data_size,HttpCode,ArraySize(data)','timeout,data_size,reply,ArraySize(data)').replace('return HttpCode;','return reply;')
    code=code.replace('const long value=index<3?NowValues[index]:0;if(index>=3)Fault=1;','const long value=NowValues[index<3?index:2];')
    mocks='''datetime ControllerParse(const string value)
{ uint before=(uint)GetLastError();datetime answer=StringToTime(value);uint after=(uint)GetLastError();BeginApi(10,before);EndApi(10,before,after,(long)answer,0,0,0,value);return answer; }
datetime ControllerGMT()
{ uint before=(uint)GetLastError();BeginApi(11,before);EndApi(11,before,before,GmtReply);return (datetime)GmtReply; }
int ControllerInfo(const ENUM_MQL_INFO_INTEGER property)
{ uint before=(uint)GetLastError();BeginApi(12,before);EndApi(12,before,before,(long)property,TesterReply);return TesterReply; }
void ControllerSleep(const int milliseconds)
{ uint before=(uint)GetLastError();BeginApi(13,before);EndApi(13,before,before,milliseconds); }
double ControllerMod(const double a,const double b)
{ uint before=(uint)GetLastError();double value=MathMod(a,b);uint after=(uint)GetLastError();BeginApi(14,before);EndApi(14,before,after,ControllerWord(a),ControllerWord(b),ControllerWord(value));return value; }
int ControllerConcat(string &target,const int year,const string suffix)
{ uint before=(uint)GetLastError();int reply=StringConcatenate(target,year,suffix);uint after=(uint)GetLastError();BeginApi(15,before);EndApi(15,before,after,year,reply,0,0,suffix,target);return reply; }
'''
    code=code.replace('#define WebRequest MockWebRequest',mocks+'\n#define WebRequest MockWebRequest',1)
    marker='#include "../../Include/bot-cua-toi-1/Bot1BrokerTimeOffset.mqh"';require(code.count(marker)==1,'INCLUDE_MARKER')
    aliases={'StringToTime':'ControllerParse','TimeGMT':'ControllerGMT','MQLInfoInteger':'ControllerInfo','Sleep':'ControllerSleep','MathMod':'ControllerMod','StringConcatenate':'ControllerConcat'}
    code=code.replace(marker,'\n'.join('#define '+k+' '+v for k,v in aliases.items())+'\n#include "../../Include/bot-cua-toi-1/Bot1BrokerTimeController.mqh"\n'+'\n'.join('#undef '+k for k in aliases),1)
    fields=['ClockInputs.automatic','ClockInputs.winter_offset','ClockInputs.summer_offset','ClockState.native_69f60','ClockState.native_69f61','ClockState.native_69f62','ClockState.native_69f64','ClockState.native_69f68','ClockState.utc_reference']
    declarations='Bot1BrokerTimeInputs ClockInputs;Bot1BrokerTimeState ClockState;\nvoid WriteClockState(const int handle)\n{\n'+''.join(' FileWriteLong(handle,(long)'+f+');\n' for f in fields)+'}\n'
    code=code.replace('int OnStart()',declarations+'\nint OnStart()',1)
    marker='NowIndex=0;TimeStructCalls=0;ApiCount=0;Fault=0;';require(code.count(marker)==1,'READ_MARKER')
    types=['uchar','int','int','uchar','uchar','uchar','int','int','long']
    code=code.replace(marker,''.join(f'{field}=({kind})FileReadLong(SourceFile);' for field,kind in zip(fields,types))+'TesterReply=FileReadInteger(SourceFile);GmtReply=FileReadLong(SourceFile);AgainCode=FileReadInteger(SourceFile);HttpIndex=0;'+marker,1)
    code=code.replace('const int returned=Bot1DetectBrokerTimeOffset();','Bot1UpdateBrokerTime(ClockInputs,ClockState);const int returned=0;',1)
    marker='FileWriteInteger(ResultFile,ApiCount);';require(code.count(marker)==1,'RESULT_MARKER');code=code.replace(marker,marker+'WriteClockState(ResultFile);',1)
    return code
def fixtures(path,count):
    r=clock.Reader(path.read_bytes());require(r.take('3i')==(MAGIC,1,count),'FIXTURE_HEADER');out=[[] for _ in range(count)]
    while r.pos<len(r.raw):
        cid,api,before=r.take('iiI');state=r.raw[r.pos:r.pos+72];r.pos+=72;*args,after=r.take('4qI');texts=[r.text() for _ in range(5)];payload=r.block();require(0<=cid<count,'FIXTURE_ID');out[cid].append((api,before,args,after,texts,payload,state))
    require(r.pos==len(r.raw),'FIXTURE_TRAILING');return out
def results(path,count):
    raw=path.read_bytes();require(raw[:12]==struct.pack('<3i',MAGIC,1,count) and len(raw)==12+88*count,'RESULT_SHAPE');require([struct.unpack_from('<i',raw,12+88*i)[0] for i in range(count)]==list(range(count)),'RESULT_IDS');return raw
class Native(clock.Native):
    def __init__(self,records):
        super().__init__(1,records)
        require(hashlib.sha256(bytes(self.m.mem_read(self.base+0x10f60,0x173e4-0x10f60))).hexdigest()=='f5edd0f5e9033ddddb289a3419406c06292ce22bff197bea6d10acea1756c721','DISPATCHER_CHANGED')
        for offset,api in [(0x7cd370,20),(0x7d1e20,21),(0x7c0fd0,22),(0x7b17c0,23),(0xaa9970,24)]:
            address=clock.SDK+offset;self.apis[address]=api
            if not any(lo<=address<=hi for lo,hi,_ in self.m.mem_regions()):self.m.mem_map(address&~4095,4096)
            self.m.mem_write(address,b'\xc3');self.m.hook_add(self.uc.UC_HOOK_CODE,self.call,begin=address,end=address)
    def visit(self,m,address,size,user):
        require(address in self.apis or any(self.base+lo<=address<self.base+hi for lo,hi in [(0,0x7d8),(0x1128e,0x11bd6),(0x17840,0x17d17),(0x17d20,0x18789)]),'UNEXPECTED_CODE '+hex(address))
    def state(self):return struct.pack('<9Q',*(self.value(self.base+off,kind)&MASK for off,kind in FIELDS))
    def event(self,api):
        require(self.position<len(self.events),'EXTRA_API');event=self.events[self.position];self.position+=1
        require(event[0]==api,'API_ORDER '+str((self.row['id'],self.position,event[0],api)))
        require(self.state()==event[6],'CLOCK_STATE '+str((self.row['id'],self.position,api,struct.unpack('<9q',self.state()),struct.unpack('<9q',event[6]))))
        require(self.value(self.base+self.pin['error'],'I')==event[1],'ERROR_BEFORE '+str((self.row['id'],self.position,api,self.value(self.base+self.pin['error'],'I'),event[1])))
        return event[2:6]
    def call(self,m,address,size,user):
        api=self.apis.get(address);x=self.x;reg=lambda n:m.reg_read(getattr(x,'UC_X86_REG_'+n));sp=reg('RSP')
        if api==10:
            require(reg('RCX')==self.pin['ctx'] and reg('R8')==0x52,'CAST_TYPE');self.put_text(reg('R9'),str(clock.signed(reg('RDX'),32)));return
        if api==1:
            self.row['http']=self.first_http if self.http_count==0 else self.row['again'];self.http_count+=1
        if api==4:
            args,error,texts,payload=self.event(4);require(reg('RCX')==self.pin['ctx'] and reg('RDX')==0 and args==[self.now_index,self.row['now'][min(self.now_index,2)],0,0] and texts==[None]*5 and not payload,'CLOCK_ARGS');self.now_index+=1;m.reg_write(x.UC_X86_REG_RAX,args[1]&MASK)
        elif api==6 and reg('RDX')==0x174:
            args,error,texts,payload=self.event(15);require(reg('RCX')==self.pin['ctx'] and reg('R8')==3 and reg('R9')==0x59000a,'CONCAT_HEADER')
            require(self.value(sp+48,'I')==0x520004 and self.value(sp+64,'I')==0x590008 and args[0]==self.value(sp+56,'i') and args[2:]==[0,0] and texts[0]==self.text(self.value(sp+72)) and texts[2:]==[None]*3 and not payload,'CONCAT_ARGUMENTS')
            self.put_text(self.value(sp+40),texts[1]);m.reg_write(x.UC_X86_REG_RAX,args[1]&MASK)
        elif api in [20,21,22,23,24]:
            kind={20:10,21:11,22:12,23:13,24:14}[api];args,error,texts,payload=self.event(kind);require(not payload,'EXTRA_PAYLOAD')
            if api!=24:require(reg('RCX')==self.pin['ctx'],'SDK_CONTEXT')
            if api==20:
                require(texts==[self.text(reg('RDX')),None,None,None,None] and args[1:]==[0,0,0],'STRING_TO_TIME');m.reg_write(x.UC_X86_REG_RAX,args[0]&MASK)
            elif api==21:
                require(reg('RDX')==0 and args==[self.row['gmt'],0,0,0] and texts==[None]*5,'TIME_GMT');m.reg_write(x.UC_X86_REG_RAX,args[0]&MASK)
            elif api==22:
                require(args==[reg('RDX'),self.row['tester'],0,0] and args[0]==6 and texts==[None]*5,'TESTER_INFO');m.reg_write(x.UC_X86_REG_RAX,args[1]&MASK)
            elif api==23:require(args==[clock.signed(reg('RDX'),32),0,0,0] and args[0]==2000 and texts==[None]*5,'RETRY_SLEEP')
            else:
                require([a&MASK for a in args[:2]]==[reg('XMM0')&MASK,reg('XMM1')&MASK] and args[3]==0 and texts==[None]*5,'MATH_MOD');m.reg_write(x.UC_X86_REG_XMM0,args[2]&MASK)
        else:return super().call(m,address,size,user)
        m.mem_write(self.base+self.pin['error'],struct.pack('<I',error))
    def run(self,row):
        self.row=copy.deepcopy(row);self.events=self.records[row['id']];self.position=self.now_index=self.date_index=self.array_frees=self.http_count=0;self.first_http=row['http'];self.cursor=0x70001000;self.owned=set();self.arrays=set()
        m,x=self.m,self.x
        for region,raw in self.regions:
            if region.get('kind')=='mutable_program_data':m.mem_write(region['base'],raw)
        m.mem_write(0x50000000,bytes(0x20000));m.mem_write(self.base+self.pin['string'],bytes(12));m.mem_write(self.base+self.pin['error'],struct.pack('<I',row['initial']))
        for (off,kind),value in zip(FIELDS,row['state']):m.mem_write(self.base+off,struct.pack('<'+kind,value))
        for name in ['RAX','RBX','RCX','RDX','RSI','RDI','RBP','R8','R9','R10','R11','R12','R13','R14','R15']:m.reg_write(getattr(x,'UC_X86_REG_'+name),0)
        sp=0x5001e000;m.reg_write(x.UC_X86_REG_RSP,sp);m.reg_write(x.UC_X86_REG_EFLAGS,0x202);m.reg_write(x.UC_X86_REG_MXCSR,0x1f80)
        m.emu_start(self.base+0x1128e,self.base+0x11bd6,timeout=10000000,count=2000000)
        require(m.reg_read(x.UC_X86_REG_RIP)==self.base+0x11bd6 and m.reg_read(x.UC_X86_REG_RSP)==sp and self.position==len(self.events),'CONTROLLER_BOUNDARY')
        scratch=self.value(self.base+self.pin['string']+4)-12;require(self.owned==({scratch} if scratch in self.owned else set()) and not self.arrays and self.array_frees==2*self.http_count,'LIFETIME')
        return struct.pack('<4i',row['id'],0,self.value(self.base+self.pin['error'],'I'),self.position)+self.state()
def identity():
    current=clock.identity(1);current['sources_sha256']={p.relative_to(SRC.resolve()).as_posix():sha(p) for p in pub.closure(SCRIPT,SRC)}
    for p in [Path(__file__),TEMPLATE]:current['helpers_sha256'][p.relative_to(ROOT).as_posix()]=sha(p)
    current['native_controller_outer_sha256']='f5edd0f5e9033ddddb289a3419406c06292ce22bff197bea6d10acea1756c721';return current
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['generate','prepare','mql5','original','compare']);p.add_argument('run',nargs='?');p.add_argument('--build');a=p.parse_args()
    if a.mode=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT);return
    require(a.run and re.fullmatch('[a-z0-9-]{1,48}',a.run),'BAD_RUN');rows=cases();current=identity();home=ROOT/'bot-cua-toi-1';folder=home/'bang-chung/kiem-chon-gio'/a.run;read=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
    if a.mode=='prepare':
        folder.mkdir(parents=True,exist_ok=False);(folder/'cases.bin').write_bytes(encode(rows));save(folder/'baseline.json',dict(current,cases=len(rows),inputs_sha256=sha(folder/'cases.bin'),**SCOPE));print(json.dumps(dict(cases=len(rows))));return
    baseline=read(folder/'baseline.json');require(all(baseline[k]==v for k,v in current.items()) and (folder/'cases.bin').read_bytes()==encode(rows),'INPUTS_CHANGED')
    if a.mode=='mql5':
        mt=ROOT.parent/'.local/mt5-bot1-thread-20261025';receipt=home/'bang-chung/bien-dich'/a.build/'bien-nhan.json';build=read(receipt);target=SCRIPT.relative_to(SRC).as_posix();binary=mt/'MQL5'/Path(target).with_suffix('.ex5')
        require(build['target']==target and build['errors']==build['warnings']==0 and sha(binary)==build['binary_sha256']==sha(receipt.parent/binary.name),'BUILD_CHANGED');require(all(sha(mt/'MQL5'/n)==build['sources_sha256'][n]==v for n,v in current['sources_sha256'].items()),'BUILD_SOURCE_CHANGED')
        files=mt/'MQL5/Files/bot1-broker-time-controller'/a.run;files.mkdir(parents=True,exist_ok=False);shutil.copyfile(folder/'cases.bin',files/'cases.bin')
        preset=mt/'MQL5/Presets'/('time-controller-'+a.run+'.set');ini=mt/('time-controller-'+a.run+'.ini');preset.write_text('CheckRun='+a.run+'\n',encoding='utf-16');ini.write_text(f'[Experts]\nEnabled=0\nAllowLiveTrading=0\nAllowDllImport=0\n[StartUp]\nScript=bot-cua-toi-1\\Bot1BrokerTimeControllerCheck\nScriptParameters={preset.name}\nSymbol=XAUUSD_NOCOST_V2\nPeriod=M15\nShutdownTerminal=1\n',encoding='utf-16')
        proc=subprocess.Popen(f'"{mt/"terminal64.exe"}" /portable /config:"{ini}"',cwd=mt,creationflags=subprocess.CREATE_NO_WINDOW)
        try:code=proc.wait(timeout=120)
        except subprocess.TimeoutExpired:proc.terminate();proc.wait(timeout=30);raise RuntimeError('MT5_TIMEOUT')
        require(code==0 and (files/'script-status.bin').read_bytes()==struct.pack('<2i',0,len(rows)),'SCRIPT_FAILED')
        for name in ['mql5-results.bin','api-fixtures.bin','script-status.bin']:
            with (folder/name).open('xb') as f:f.write((files/name).read_bytes())
        results(folder/'mql5-results.bin',len(rows));save(folder/'mql5-run.json',dict(current,cases=len(rows),build=a.build,build_receipt_sha256=sha(receipt),result_sha256=sha(folder/'mql5-results.bin'),fixtures_sha256=sha(folder/'api-fixtures.bin'),**SCOPE));print(json.dumps(dict(cases=len(rows))));return
    if a.mode=='original':
        o=Native(fixtures(folder/'api-fixtures.bin',len(rows)));values=[];calls=0
        for row in rows:
            try:values.append(o.run(row));calls+=o.position
            except Exception as error:raise RuntimeError(f'case={row["id"]} tag={row["tag"]}: {error}') from error
        with (folder/'original-results.bin').open('xb') as f:f.write(struct.pack('<3i',MAGIC,1,len(rows))+b''.join(values))
        save(folder/'original-run.json',dict(current,cases=len(rows),sdk_calls=calls,result_sha256=sha(folder/'original-results.bin'),fixtures_sha256=sha(folder/'api-fixtures.bin'),**SCOPE));print(json.dumps(dict(cases=len(rows),sdk_calls=calls)));return
    for side in ['mql5','original']:
        report=read(folder/(side+'-run.json'));require(all(report[k]==v for k,v in current.items()) and report['result_sha256']==sha(folder/(side+'-results.bin')) and report['fixtures_sha256']==sha(folder/'api-fixtures.bin'),'RUN_CHANGED')
    require(results(folder/'original-results.bin',len(rows))==results(folder/'mql5-results.bin',len(rows)),'RESULTS_DIFFER');save(folder/'comparison.json',dict(cases=len(rows),matched=len(rows),failed=0,**SCOPE));print(json.dumps(dict(cases=len(rows),matched=len(rows),failed=0)))
if __name__=='__main__':main()
