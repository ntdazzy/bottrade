"""Sinh nguồn kiểm tra phần đuôi điều phối sau vòng chiến lược bot 1.

Chỉ sinh chuỗi MQL5; không ghi đè nguồn hiện có và không chạy native.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "cong-cu" / "kiem-vong-giao-dich-that-bot-1.py"

def _load_base():
    spec = importlib.util.spec_from_file_location("bot1_real_loop", BASE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def render():
    base = _load_base()
    code = base.render()
    # With no strategy, the base fixture retains its existing symbol and seed.
    code = code.replace('} else {SignedCast(casts,PanelBalanceStep);DoubleCast(casts,PanelTradeRisk);}',
                        '} else {S_Inputs.symbol=Execution.symbol;S_ContextInputs.base_magic=Execution.magic_base;SignedCast(casts,PanelBalanceStep);DoubleCast(casts,PanelTradeRisk);}',1)
    code = code.replace(
        "int LoopMask,LoopHour,HistoryMode,LoopSeries,LoopCalls,LoopHistoryCalls;bool HistoryActive;",
        """int LoopMask,LoopHour,HistoryMode,LoopSeries,LoopCalls,LoopHistoryCalls;bool HistoryActive;
long TailPreviousM5;int TailBalanceCalls;uchar TailRowsReady;long TailTimes[2];
double TailBank;int TailObjectOk,TailObjectError,TailCalls;""", 1)
    code = code.replace(
        "LoopMask=FileReadInteger(file);LoopHour=FileReadInteger(file);HistoryMode=FileReadInteger(file);LoopSeries=FileReadInteger(file);",
        """LoopMask=FileReadInteger(file);LoopHour=FileReadInteger(file);HistoryMode=FileReadInteger(file);LoopSeries=FileReadInteger(file);
      TailPreviousM5=FileReadLong(file);TailBalanceCalls=FileReadInteger(file);TailRowsReady=(uchar)FileReadInteger(file);
      TailTimes[0]=FileReadLong(file);TailTimes[1]=FileReadLong(file);TailBank=FileReadDouble(file);
      TailObjectOk=FileReadInteger(file);TailObjectError=FileReadInteger(file);""", 1)
    marker = "Bot1RunEnabledStrategies(LoopFlags,"
    start = code.index(marker)
    end = code.index(";int final_error=", start)
    tail = """;Bot1FinishDispatchFields(PanelShow,PanelTester,S_ContextInputs.base_magic,S_Inputs.symbol,
         VolumeState.effective_balance,PanelMode,PanelTradeRisk,VolumeSettings.strategy_risk,PanelBalanceStep,
         TailRowsReady,LoopTotals,LoopAverages,Volumes,Events,Settings.enabled,Settings.after_minutes,
         InterestSettings.enabled,InterestSettings.after_minutes,CpiSettings.enabled,CpiSettings.after_minutes,
         Selection,Execution.last_ticket,Display.wins,Display.losses,TailPreviousM5,TailBalanceCalls,PreviousBalance)"""
    code = code[:end] + tail + code[end:]
    snapshot = """   Word((ulong)(long)TailPreviousM5);Word((ulong)(long)TailBalanceCalls);
   Word((ulong)TailRowsReady);Word((ulong)TailTimeCalls);Word((ulong)TailCalls);
"""
    code = code.replace("   if(RecordFinal) Word((ulong)Decision);", snapshot+"   if(RecordFinal) Word((ulong)Decision);", 1)
    code = code.replace("RecordFinal=false;EndErrorOverride=-1;CallerIndex=(uint)S_SetupIndex;Decision=0;LoopCalls=0;LoopHistoryCalls=0;HistoryActive=false;", "RecordFinal=false;EndErrorOverride=-1;CallerIndex=(uint)S_SetupIndex;Decision=0;LoopCalls=0;LoopHistoryCalls=0;HistoryActive=false;TailTimeCalls=0;TailCalls=0;", 1)
    tail_include = r'''#include "../../Include/bot-cua-toi-1/Bot1PanelCreation.mqh"
datetime TailMockBar(const string symbol,const ENUM_TIMEFRAMES frame,const int shift);
double TailMockBalance(const ENUM_ACCOUNT_INFO_DOUBLE property);
string TailMockDouble(const double value,const int digits);
string TailMockInteger(const long value,const int width,const ushort fill);
bool TailMockObject(const long chart,const string name,const ENUM_OBJECT_PROPERTY_STRING property,const string value);
void TailOpen(const uchar &show,const uchar &show_tester,const int &seed,const string &symbol,const double &balance,const double &first_volume,const int &mode,const double &trade_risk,const double &strategy_risk,const int &balance_step,const Bot1NewsEvents &events,const uchar &nfp_enabled,const int &nfp_after,const uchar &interest_enabled,const int &interest_after,const uchar &cpi_enabled,const int &cpi_after,Bot1NewsSelection &selection,ulong &last_ticket);
void TailClosed(const uchar &show,const uchar &show_tester,const int &seed,const string &symbol,double &wins,double &losses);
#define iTime TailMockBar
#define AccountInfoDouble TailMockBalance
#define DoubleToString TailMockDouble
#define IntegerToString TailMockInteger
#define ObjectSetString TailMockObject
#define MQLInfoInteger MockInfo
#define Bot1UpdateOpenStatusPanelFields TailOpen
#define Bot1UpdateClosedStatusPanel TailClosed
#include "../../Include/bot-cua-toi-1/Bot1DispatchTail.mqh"
#undef Bot1UpdateClosedStatusPanel
#undef Bot1UpdateOpenStatusPanelFields
#undef iTime
#undef AccountInfoDouble
#undef DoubleToString
#undef IntegerToString
#undef ObjectSetString
#undef MQLInfoInteger
'''
    marker = '#undef IsStopped\n'
    base.require(code.count(marker)==1,'TAIL_INCLUDE_MARKER')
    code = code.replace(marker, marker+tail_include, 1)
    code = code.replace('int LoopMask,LoopHour,HistoryMode,LoopSeries,LoopCalls,LoopHistoryCalls;bool HistoryActive;', 'int LoopMask,LoopHour,HistoryMode,LoopSeries,LoopCalls,LoopHistoryCalls;bool HistoryActive;int TailTimeCalls;', 1)
    code += r'''
datetime TailMockBar(const string symbol,const ENUM_TIMEFRAMES frame,const int shift)
{ Begin();long value=TailTimes[TailTimeCalls<2?TailTimeCalls:1];TailTimeCalls++;TailCalls++;End(60,(ulong)frame,(ulong)(long)shift,(ulong)value,0,symbol);return (datetime)value; }
double TailMockBalance(const ENUM_ACCOUNT_INFO_DOUBLE property)
{ Begin();double value=TailBank;TailCalls++;End(61,(ulong)property,Bits(value));return value; }
string TailMockDouble(const double value,const int digits)
{ Begin();string out=DoubleToString(value,digits);TailCalls++;End(62,Bits(value),(ulong)(long)digits,0,0,out);return out; }
string TailMockInteger(const long value,const int width,const ushort fill)
{ Begin();string out=IntegerToString(value,width,fill);TailCalls++;End(63,(ulong)value,(ulong)(long)width,(ulong)fill,0,out);return out; }
bool TailMockObject(const long chart,const string name,const ENUM_OBJECT_PROPERTY_STRING property,const string value)
{ Begin();SetSdkError((uint)TailObjectError);TailCalls++;End(64,(ulong)chart,(ulong)property,(ulong)TailObjectOk,0,name,value);return TailObjectOk!=0; }
void TailOpen(const uchar &show,const uchar &show_tester,const int &seed,const string &symbol,const double &balance,const double &first_volume,const int &mode,const double &trade_risk,const double &strategy_risk,const int &balance_step,const Bot1NewsEvents &events,const uchar &nfp_enabled,const int &nfp_after,const uchar &interest_enabled,const int &interest_after,const uchar &cpi_enabled,const int &cpi_after,Bot1NewsSelection &selection,ulong &last_ticket)
{
 Begin();uint error=SourceError();Header(65,(ulong)show,(ulong)show_tester,(ulong)(long)seed,(ulong)(long)mode,symbol,selection.label,NULL,NULL,128);
 Word(Bits(balance));Word(Bits(first_volume));Word(Bits(trade_risk));Word(Bits(strategy_risk));Word((ulong)(long)balance_step);
 Word((ulong)events.nfp);Word((ulong)events.interest);Word((ulong)events.cpi);
 Word((ulong)nfp_enabled);Word((ulong)interest_enabled);Word((ulong)cpi_enabled);
 Word((ulong)(long)nfp_after);Word((ulong)(long)interest_after);Word((ulong)(long)cpi_after);
 Word((ulong)selection.block_time);Word(last_ticket);FileWriteInteger(TapeFile,(int)error);
 last_ticket^=(ulong)0x55;TailCalls++;
}
void TailClosed(const uchar &show,const uchar &show_tester,const int &seed,const string &symbol,double &wins,double &losses)
{
 Begin();uint error=SourceError();Header(66,(ulong)show,(ulong)show_tester,(ulong)(long)seed,0,symbol,NULL,NULL,NULL,16);
 Word(Bits(wins));Word(Bits(losses));FileWriteInteger(TapeFile,(int)error);
 wins+=0.5;losses-=0.25;TailCalls++;
}
'''
    return code.replace("Bot1RealTradingLoopCheck", "Bot1RealTradingTailCheck").replace('bot1-real-trading-loop','bot1-real-trading-tail')

if __name__ == "__main__":
    print(render())
