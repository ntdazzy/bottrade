"""Compare bot1 account refresh through clock selection, trades and real return.

generate | prepare|mql5(--build)|original|compare RUN. Native11176..16da0.
Withdrawal, time and trading use the same memory; only SDK replies are supplied.
"""
import copy,importlib.util,inspect,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'cong-cu'/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
t=module('account_timed_flow','kiem-gio-va-giao-dich-bot-1.py');d=t.d;require,sha=t.require,t.sha;SCRIPT=t.SCRIPT.with_name('Bot1AccountTickFlowCheck.mq5')
FIELDS=[(0x6a5f8,'I'),(0x6a780,'B'),(0x6a358,'q'),(0x6a350,'q'),(0x62265,'B'),(0x62267,'B'),(0x62264,'B'),(0x62266,'B')]
def cases(bot=1):
    rows=copy.deepcopy(t.cases())
    for row in rows:
        index=row['id'];row['account']=dict(balance=row['funds'],equity=row['funds']+500.,use_equity=int(index in [1,6,11]),only_up=1,manual=0.,peak=10000.,reset=0,last_check=row['current']-61,last_deal=row['current']-900,mode=0,flags=[0,0],frames=[1,2],select=1,restore=1,select_error=0,peak_key='peak',time_key='time',deals=[])
        if index in [2,3,8,9]:
            a=row['account'];a.update(balance=9000.,equity=9500.,reset=1,peak_key='Vốn.cao',time_key='Vốn.giờ',deals=[[101,2,row['current']-600,-100.],[102,2,row['current']-300,50.],[103,1,row['current']-100,-500.]])
            row['funds']=9000.
        if index==8:row['account']['last_check']=row['current']-59
        if index==9:row['account'].update(select=0,select_error=4401,restore=0)
        if index==7:row['account'].update(manual=7500.,peak=12000.)
    seed=rows[2]
    for balance in [0.,-0.,-1.,float('nan')]:
        row=copy.deepcopy(seed);row.update(id=len(rows),tag='account-zero-negative-nan');row['account'].update(balance=balance,equity=balance,only_up=0,peak=0.,reset=0,mode=0xffffffff,flags=[2,255]);rows.append(row)
    for mode in [0,1,2,3,4,0xffffffff,0x80000000]:
        row=copy.deepcopy(seed);row.update(id=len(rows),tag='candle-mode-unsigned');row['account'].update(reset=0,mode=mode,flags=[2,255]);rows.append(row)
    for position in [1,2]:
        row=copy.deepcopy(rows[1]);row.update(id=len(rows),tag='account-candle-manager-read',position=position,position_magic=42);row['account'].update(mode=3);rows.append(row)
    for row in rows:row['clock']['id']=row['id']
    return rows
def text(value):
    raw=value.encode('utf-16-le');return struct.pack('<i',len(raw)//2)+raw
def encode(rows,bot=1):
    raw=bytearray(struct.pack('<3i',d.MAGIC,1,len(rows)))
    for row in rows:
        a=row['account'];raw+=t.encode([row])[12:]+struct.pack('<4d3i2qI4B3i',a['balance'],a['equity'],a['manual'],a['peak'],a['use_equity'],a['only_up'],a['reset'],a['last_check'],a['last_deal'],a['mode'],*a['flags'],*a['frames'],a['select'],a['restore'],a['select_error'])+text(a['peak_key'])+text(a['time_key'])+struct.pack('<i',len(a['deals']))
        for deal in a['deals']:raw+=struct.pack('<Qqqd',*deal)
    return raw
def render():
    code=t.render();decl='''
double AccountBalance,AccountEquity,AccountManual,AccountPeak;
bool AccountUseEquity,AccountOnlyUp,AccountReset,WithdrawalActive;
long AccountLastCheck,AccountLastDeal;uint AccountMode;uchar AccountFlags[2],AccountFrames[2];
int AccountSelect,AccountRestore,AccountSelectError,AccountDealCount,AccountDealIndex;
string AccountPeakKey,AccountTimeKey;
ulong AccountTickets[8];long AccountTypes[8],AccountTimes[8];double AccountProfits[8];
int SourceError();void SetSdkError(const int error);
void AccountClockReset() { SetSdkError(0); }
'''
    code=code.replace('#property strict','#property strict\n'+decl,1)
    end=code.index('long PreviousHour,HourReplies[2]')
    prefix=code[:end].replace('GetLastError()','SourceError()')
    marker='#include "../../Include/bot-cua-toi-1/Bot1BrokerTimeController.mqh"';require(prefix.count(marker)==1,'CLOCK_ERROR_BRIDGE')
    prefix=prefix.replace(marker,'#define GetLastError SourceError\n#define ResetLastError AccountClockReset\n'+marker+'\n#undef GetLastError\n#undef ResetLastError',1);code=prefix+code[end:]
    marker='#include "../../Include/bot-cua-toi-1/Bot1StrategySelection.mqh"';require(code.count(marker)==1,'ACCOUNT_INCLUDE');code=code.replace(marker,marker+'\n#include "../../Include/bot-cua-toi-1/Bot1AccountPrefix.mqh"',1)
    marker='if(Clock_CaseId!=id)return 72;';require(code.count(marker)==1,'ACCOUNT_INPUT')
    read='''
AccountBalance=Number((ulong)FileReadLong(file));AccountEquity=Number((ulong)FileReadLong(file));AccountManual=Number((ulong)FileReadLong(file));AccountPeak=Number((ulong)FileReadLong(file));
AccountUseEquity=FileReadInteger(file)!=0;AccountOnlyUp=FileReadInteger(file)!=0;AccountReset=FileReadInteger(file)!=0;AccountLastCheck=FileReadLong(file);AccountLastDeal=FileReadLong(file);AccountMode=(uint)FileReadInteger(file);
for(int j=0;j<2;j++)AccountFlags[j]=(uchar)FileReadInteger(file,CHAR_VALUE);for(int j=0;j<2;j++)AccountFrames[j]=(uchar)FileReadInteger(file,CHAR_VALUE);
AccountSelect=FileReadInteger(file);AccountRestore=FileReadInteger(file);AccountSelectError=FileReadInteger(file);
int peak_chars=FileReadInteger(file);AccountPeakKey="";for(int j=0;j<peak_chars;j++)AccountPeakKey+=ShortToString((ushort)FileReadInteger(file,SHORT_VALUE));
int time_chars=FileReadInteger(file);AccountTimeKey="";for(int j=0;j<time_chars;j++)AccountTimeKey+=ShortToString((ushort)FileReadInteger(file,SHORT_VALUE));
AccountDealCount=FileReadInteger(file);if(AccountDealCount<0 || AccountDealCount>8)return 74;
for(int j=0;j<AccountDealCount;j++){AccountTickets[j]=(ulong)FileReadLong(file);AccountTypes[j]=FileReadLong(file);AccountTimes[j]=FileReadLong(file);AccountProfits[j]=Number((ulong)FileReadLong(file));}
WithdrawalActive=false;AccountDealIndex=-1;
''';code=code.replace(marker,marker+read,1)
    old='double value=property==ACCOUNT_MARGIN_FREE ? BrokerFree : BrokerFunds;';require(code.count(old)==1,'ACCOUNT_BALANCE_MOCK');code=code.replace(old,'double value=property==ACCOUNT_MARGIN_FREE ? BrokerFree : (property==ACCOUNT_EQUITY ? AccountEquity : AccountBalance);',1)
    old='bool reply=!(HistoryActive && HistoryMode==3);';require(code.count(old)==1,'WITHDRAWAL_SELECT_MOCK')
    code=code.replace(old,'bool start=(long)to==P[p_current]+86400;bool restore=WithdrawalActive && from==0 && (long)to==2147483647;if(start)WithdrawalActive=true;bool reply=start ? AccountSelect!=0 : (restore ? AccountRestore!=0 : !(HistoryActive && HistoryMode==3));if(start && AccountSelectError!=0)SetSdkError(AccountSelectError);if(restore)WithdrawalActive=false;',1)
    old='int total=HistoryMode==2 && LoopHistoryCalls>1 ? 17 : 16;';require(code.count(old)==1,'WITHDRAWAL_TOTAL_MOCK');code=code.replace(old,'int total=WithdrawalActive ? AccountDealCount : (HistoryMode==2 && LoopHistoryCalls>1 ? 17 : 16);',1)
    old='HistorySelected=index;ulong reply=(ulong)(101+index);';require(code.count(old)==1,'WITHDRAWAL_TICKET_MOCK');code=code.replace(old,'HistorySelected=index;AccountDealIndex=index;ulong reply=WithdrawalActive ? (index>=0 && index<AccountDealCount ? AccountTickets[index] : 0) : (ulong)(101+index);',1)
    old="{ Begin();int row=(int)(ticket-101),group=row/2;long reply=0;";require(code.count(old)==1,'WITHDRAWAL_INTEGER_MOCK')
    code=code.replace(old,'{ Begin();if(WithdrawalActive){long reply=AccountDealIndex>=0 && AccountDealIndex<AccountDealCount ? (property==DEAL_TYPE ? AccountTypes[AccountDealIndex] : (property==DEAL_TIME ? AccountTimes[AccountDealIndex] : 0)) : 0;End(50,ticket,(ulong)property,(ulong)reply);return reply;}int row=(int)(ticket-101),group=row/2;long reply=0;',1)
    old='{ Begin();double reply=(int)property==9 ?';require(code.count(old)==1,'WITHDRAWAL_DOUBLE_MOCK');code=code.replace(old,'{ Begin();if(WithdrawalActive){double reply=AccountDealIndex>=0 && AccountDealIndex<AccountDealCount ? AccountProfits[AccountDealIndex] : 0.;End(52,ticket,(ulong)property,Bits(reply));return reply;}double reply=(int)property==9 ?',1)
    marker='   if(RecordFinal) Word((ulong)Decision);';require(code.count(marker)==1,'ACCOUNT_STATE')
    code=code.replace(marker,'   Word(AccountMode);Word((ulong)AccountReset);Word((ulong)VolumeLastCheck);Word((ulong)VolumeLastDeal);\n   for(int j=0;j<2;j++)Word(Prefix.management.candle_enabled[j]);for(int j=0;j<2;j++)Word(Prefix.management.candle_timeframe[j]);Text(VolumePeak);Text(VolumeTime);\n'+marker,1)
    code=code.replace('int OnStart()','#include "../../Include/bot-cua-toi-1/Bot1AccountTickFlow.mqh"\nint OnStart()',1)
    marker='if(Bot1RunTimedTickTradeFlow(';require(code.count(marker)==1,'ACCOUNT_CALL')
    initialization='VolumeSettings.use_equity=AccountUseEquity;VolumeSettings.only_up=AccountOnlyUp;VolumeSettings.manual_balance=AccountManual;VolumeState.highest_balance=AccountPeak;VolumeLastCheck=AccountLastCheck;VolumeLastDeal=AccountLastDeal;VolumePeak=AccountPeakKey;VolumeTime=AccountTimeKey;for(int j=0;j<2;j++){Prefix.management.candle_enabled[j]=AccountFlags[j];Prefix.management.candle_timeframe[j]=AccountFrames[j];}\n'
    code=code.replace(marker,initialization+'if(Bot1RunAccountTickTradeFlow(AccountMode,',1)
    require(code.count('VolumeSettings,VolumeState,false,VolumePeak')==1,'WITHDRAWAL_ARGUMENT');code=code.replace('VolumeSettings,VolumeState,false,VolumePeak','VolumeSettings,VolumeState,AccountReset,VolumePeak',1)
    return code.replace('bot1-timed-tick-flow','bot1-account-tick-flow')

def original(bot,casts):
    sys.path.insert(0,str(ROOT.parent/'.local/claude-recovery-20261023/python'));import unicorn as uc
    saved=uc.Uc.hook_add;registered=[]
    def record(machine,kind,callback,*args,**kwargs):
        handle=saved(machine,kind,callback,*args,**kwargs);registered.append((machine,handle,callback));return handle
    uc.Uc.hook_add=record
    try:o=t.original(bot,casts)
    finally:uc.Uc.hook_add=saved
    moved=0;phase=None;start=None
    for machine,handle,callback in registered:
        if machine is not o.m or handle not in o.m._callbacks:continue
        if callback.__name__ in ['initialize_history','init','before_route'] or callback.__name__=='entered' and any(v in callback.__code__.co_consts for v in ['daily','clock']):
            if callback.__name__=='entered' and 'clock' in callback.__code__.co_consts:phase=inspect.getclosurevars(callback).nonlocals['phase']
            o.m.hook_del(handle);o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+0x11176,end=o.base+0x11176);moved+=1
        if callback.__name__=='start':start=callback;o.m.hook_del(handle)
    require(moved==5 and phase is not None and start is not None,'ACCOUNT_JOIN_HOOKS')
    old_state=o.state
    def state():
        return old_state()+struct.pack('<8Q',*(o.value(off,kind)&((1<<64)-1) for off,kind in FIELDS))+text(o.read_text(o.base+0x6a330))+text(o.read_text(o.base+0x6a340))
    o.state=state;o.total_account_prefixes=o.total_withdrawals=0
    def redirect(m,address,size,user):
        initial=not o.route_started;start(m,address,size,user)
        if initial:m.reg_write(o.x.UC_X86_REG_RIP,o.base+0x11176)
    def entered(m,address,size,user):
        a=o.case['account'];values=[a['mode'],a['reset'],a['last_check'],a['last_deal'],*a['flags'],*a['frames']]
        for (off,kind),value in zip(FIELDS,values):m.mem_write(o.base+off,struct.pack('<'+kind,value))
        for off,kind,value in [(0x6a790,'B',a['use_equity']),(0x6a770,'B',a['only_up']),(0x6a738,'d',a['manual']),(0x6a328,'d',a['peak'])]:m.mem_write(o.base+off,struct.pack('<'+kind,value))
        for off,key in [(0x6a330,'peak_key'),(0x6a340,'time_key')]:m.mem_write(o.base+off,struct.pack('<IQ',0,o.string(a[key])))
        o.account_entered=True;phase['value']='account'
    def completed(m,address,size,user):
        require(o.account_entered and phase['value']=='account' and m.reg_read(o.x.UC_X86_REG_RSP)==o.dispatch_sp,'ACCOUNT_BOUNDARY');o.account_finished=True;phase['value']='clock'
    def service(m,address,size,user):
        if phase['value']=='account':o.call(m,address,size,user)
    def withdrawal_entered(m,address,size,user):
        o.withdrawals+=1
        if phase['value']!='account':return
        require(m.reg_read(o.x.UC_X86_REG_XMM0)&((1<<64)-1)==o.value(0x6a320,'Q'),'WITHDRAWAL_BALANCE')
        o.withdrawal_sp=m.reg_read(o.x.UC_X86_REG_RSP);o.withdrawal_return=struct.unpack('<Q',m.mem_read(o.withdrawal_sp,8))[0];require(o.withdrawal_return==o.base+0x111e1,'WITHDRAWAL_RETURN_ADDRESS');phase['value']='evaluation'
    def withdrawal_returned(m,address,size,user):
        if address==o.withdrawal_return:
            require(m.reg_read(o.x.UC_X86_REG_RSP)==o.withdrawal_sp+8,'WITHDRAWAL_FRAME');o.withdrawal_return=0;phase['value']='account'
    for address in set(o.sdk)|{a for a,api in o.apis.items() if api in [100,101]}:o.m.hook_add(o.uc.UC_HOOK_CODE,service,begin=address,end=address)
    for off,callback in [(0x18aa0,redirect),(0x11176,entered),(0x1128e,completed),(0x173f0,withdrawal_entered),(0x111e1,withdrawal_returned)]:o.m.hook_add(o.uc.UC_HOOK_CODE,callback,begin=o.base+off,end=o.base+off)
    run=o.run
    def joined(row,tape):
        o.account_entered=o.account_finished=False;o.withdrawal_return=o.withdrawals=0
        result=run(row,tape);require(o.account_entered and o.account_finished and o.withdrawal_return==0 and o.withdrawals>=1,'ACCOUNT_JOIN_INCOMPLETE');o.total_account_prefixes+=1;o.total_withdrawals+=o.withdrawals;return result
    o.run=joined;return o
def identity(bot=1):
    current=t.identity();src=ROOT/'bot-cua-toi-1/source/MQL5';current['sources_sha256']={p.relative_to(src).as_posix():sha(p) for p in d.pub.closure(SCRIPT,src)};current['helpers_sha256'][Path(__file__).relative_to(ROOT).as_posix()]=sha(Path(__file__));return current
source=t.source.replace('TimedTickFlowCheck','AccountTickFlowCheck').replace('timed-tick-flow','account-tick-flow')
source=source.replace('native_clock_http_calls=o.total_clock_http,','native_clock_http_calls=o.total_clock_http,native_account_prefixes=o.total_account_prefixes,native_withdrawal_calls=o.total_withdrawals,')
exec(compile(source,__file__,'exec'),d.__dict__);d.cases=cases;d.encode=encode;d.identity=identity;d.original=original
d.SCOPE=dict(d.SCOPE,withdrawals_disabled=False,native_account_prefix_executed=True,limits=['Native11176..16da0: live balance/equity, real withdrawal helper, peak/manual balance, candle flags, clock, daily-loss, trading and return share one memory. Initial prepared state/frame and terminal/HTTP replies supplied. Authorization/startup prefix, exhaustive branch/error coverage, real broker/HTTP/UI and paired full EAs remain excluded.'])
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='generate':
        code=render();require(not SCRIPT.exists() or SCRIPT.read_text(encoding='utf-8-sig')==code,'SOURCE_EXISTS')
        if not SCRIPT.exists():SCRIPT.write_text(code,encoding='utf-8',newline='\n')
        print(SCRIPT)
    else:d.main()
