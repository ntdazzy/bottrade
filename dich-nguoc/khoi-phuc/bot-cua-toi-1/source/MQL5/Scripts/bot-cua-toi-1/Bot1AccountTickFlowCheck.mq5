#property strict

double AccountBalance,AccountEquity,AccountManual,AccountPeak;
bool AccountUseEquity,AccountOnlyUp,AccountReset,WithdrawalActive;
long AccountLastCheck,AccountLastDeal;uint AccountMode;uchar AccountFlags[2],AccountFrames[2];
int AccountSelect,AccountRestore,AccountSelectError,AccountDealCount,AccountDealIndex;
string AccountPeakKey,AccountTimeKey;
ulong AccountTickets[8];long AccountTypes[8],AccountTimes[8];double AccountProfits[8];
int SourceError();void SetSdkError(const int error);
void AccountClockReset() { SetSdkError(0); }




int Clock_TesterReply,Clock_AgainCode,Clock_HttpIndex;long Clock_GmtReply;
void Clock_WriteClockState(const int handle);
union Clock_ControllerBits { double value;ulong bits; };
long Clock_ControllerWord(const double value) { Clock_ControllerBits n;n.value=value;return (long)n.bits; }

const int Clock_MAGIC=0x54434c31;
int Clock_SourceFile,Clock_FixtureFile,Clock_ResultFile;
int Clock_CaseId,Clock_HttpCode,Clock_HttpError,Clock_DateMode,Clock_Hour0,Clock_Hour1,Clock_InitialError;
long Clock_NowValues[3];int Clock_NowIndex,Clock_TimeStructCalls,Clock_ApiCount,Clock_Fault;
char Clock_Body[];int Clock_BodyLength;

void Clock_WriteText(const string value)
{
   if(value==NULL){FileWriteInteger(Clock_FixtureFile,-1);return;}
   const int n=StringLen(value);FileWriteInteger(Clock_FixtureFile,n);if(n>0)FileWriteString(Clock_FixtureFile,value,n);
}
void Clock_BeginApi(const int api,const uint before)
{
   FileWriteInteger(Clock_FixtureFile,Clock_CaseId);FileWriteInteger(Clock_FixtureFile,api);FileWriteInteger(Clock_FixtureFile,(int)before);Clock_WriteClockState(Clock_FixtureFile);
}
void Clock_EndApi(const int api,const uint before,const uint after,const long a=0,const long b=0,const long c=0,const long d=0,
           const string t0=NULL,const string t1=NULL,const string t2=NULL,const string t3=NULL,const string t4=NULL)
{
   FileWriteLong(Clock_FixtureFile,a);FileWriteLong(Clock_FixtureFile,b);FileWriteLong(Clock_FixtureFile,c);FileWriteLong(Clock_FixtureFile,d);
   FileWriteInteger(Clock_FixtureFile,(int)after);Clock_WriteText(t0);Clock_WriteText(t1);Clock_WriteText(t2);Clock_WriteText(t3);Clock_WriteText(t4);
   FileWriteInteger(Clock_FixtureFile,0);Clock_ApiCount++;
}
void Clock_EndDateApi(const uint after,const long a,const long b,const long c,const long d,const MqlDateTime &date)
{
   FileWriteLong(Clock_FixtureFile,a);FileWriteLong(Clock_FixtureFile,b);FileWriteLong(Clock_FixtureFile,c);FileWriteLong(Clock_FixtureFile,d);
   FileWriteInteger(Clock_FixtureFile,(int)after);for(int i=0;i<5;i++)Clock_WriteText(NULL);FileWriteInteger(Clock_FixtureFile,32);
   FileWriteInteger(Clock_FixtureFile,date.year);FileWriteInteger(Clock_FixtureFile,date.mon);FileWriteInteger(Clock_FixtureFile,date.day);FileWriteInteger(Clock_FixtureFile,date.hour);
   FileWriteInteger(Clock_FixtureFile,date.min);FileWriteInteger(Clock_FixtureFile,date.sec);FileWriteInteger(Clock_FixtureFile,date.day_of_week);FileWriteInteger(Clock_FixtureFile,date.day_of_year);Clock_ApiCount++;
}

int Clock_MockWebRequest(const string method,const string url,const string cookie,const string referer,const int timeout,
                  const char &data[],const int data_size,char &result[],string &result_headers)
{
   const uint before=(uint)SourceError();const int reply=Clock_HttpIndex++==0?Clock_HttpCode:Clock_AgainCode;Clock_BeginApi(1,before);ArrayResize(result,Clock_BodyLength);for(int i=0;i<Clock_BodyLength;i++)result[i]=Clock_Body[i];result_headers="test headers";
   if(Clock_HttpError>=65536)SetUserError((ushort)(Clock_HttpError-65536));const uint after=(uint)SourceError();
   Clock_EndApi(1,before,after,timeout,data_size,reply,ArraySize(data),method,url,cookie,referer,result_headers);return reply;
}
string Clock_MockCharArrayToString(const char &array[],const int start,const int count,const uint codepage)
{
   const uint before=(uint)SourceError();string value=CharArrayToString(array,start,count,codepage);const uint after=(uint)SourceError();
   Clock_BeginApi(2,before);Clock_EndApi(2,before,after,start,count,codepage,ArraySize(array),value);return value;
}
long Clock_MockStringToInteger(const string value)
{
   const uint before=(uint)SourceError();long result=StringToInteger(value);const uint after=(uint)SourceError();
   Clock_BeginApi(3,before);Clock_EndApi(3,before,after,result,0,0,0,value);return result;
}
datetime Clock_MockTimeCurrent()
{
   const uint before=(uint)SourceError();const int index=Clock_NowIndex++;const long value=Clock_NowValues[index<3?index:2];const uint after=(uint)SourceError();
   Clock_BeginApi(4,before);Clock_EndApi(4,before,after,index,value);return (datetime)value;
}
bool Clock_MockTimeToStruct(const datetime value,MqlDateTime &date)
{
   const uint before=(uint)SourceError();const int call=Clock_TimeStructCalls++;bool ok=true;
   if(Clock_DateMode==0)ok=TimeToStruct(value,date);
   else if(Clock_DateMode==1){ZeroMemory(date);date.hour=call==0?Clock_Hour0:Clock_Hour1;}
   else if(Clock_DateMode==2){if(call==0)ok=TimeToStruct(value,date);else ok=false;}
   else if(Clock_DateMode==3){if(call==0)ok=false;else ok=TimeToStruct(value,date);}
   else if(Clock_DateMode==4)ok=false;
   else Clock_Fault=2;
   const uint after=(uint)SourceError();Clock_BeginApi(5,before);Clock_EndDateApi(after,value,ok,call,Clock_DateMode,date);return ok;
}
void Clock_MockPrint(const string value)
{
   const uint before=(uint)SourceError();Clock_BeginApi(6,before);const uint after=(uint)SourceError();Clock_EndApi(6,before,after,0,0,0,0,value);
}
void Clock_MockPrint(const string label,const int value)
{
   const uint before=(uint)SourceError();Clock_BeginApi(7,before);const uint after=(uint)SourceError();Clock_EndApi(7,before,after,value,0,0,0,label);
}
void Clock_MockPrint(const string label,const datetime value)
{
   const uint before=(uint)SourceError();Clock_BeginApi(8,before);const uint after=(uint)SourceError();Clock_EndApi(8,before,after,value,0,0,0,label);
}
int Clock_MockMessageBox(const string text,const string caption,const int flags)
{
   const uint before=(uint)SourceError();Clock_BeginApi(9,before);const uint after=(uint)SourceError();Clock_EndApi(9,before,after,flags,1,0,0,text,caption);return 1;
}

datetime Clock_ControllerParse(const string value)
{ uint before=(uint)SourceError();datetime answer=StringToTime(value);uint after=(uint)SourceError();Clock_BeginApi(10,before);Clock_EndApi(10,before,after,(long)answer,0,0,0,value);return answer; }
datetime Clock_ControllerGMT()
{ uint before=(uint)SourceError();Clock_BeginApi(11,before);Clock_EndApi(11,before,before,Clock_GmtReply);return (datetime)Clock_GmtReply; }
int Clock_ControllerInfo(const ENUM_MQL_INFO_INTEGER property)
{ uint before=(uint)SourceError();Clock_BeginApi(12,before);Clock_EndApi(12,before,before,(long)property,Clock_TesterReply);return Clock_TesterReply; }
void Clock_ControllerSleep(const int milliseconds)
{ uint before=(uint)SourceError();Clock_BeginApi(13,before);Clock_EndApi(13,before,before,milliseconds); }
double Clock_ControllerMod(const double a,const double b)
{ uint before=(uint)SourceError();double value=MathMod(a,b);uint after=(uint)SourceError();Clock_BeginApi(14,before);Clock_EndApi(14,before,after,Clock_ControllerWord(a),Clock_ControllerWord(b),Clock_ControllerWord(value));return value; }
int Clock_ControllerConcat(string &target,const int year,const string suffix)
{ uint before=(uint)SourceError();int reply=StringConcatenate(target,year,suffix);uint after=(uint)SourceError();Clock_BeginApi(15,before);Clock_EndApi(15,before,after,year,reply,0,0,suffix,target);return reply; }

#define WebRequest Clock_MockWebRequest
#define CharArrayToString Clock_MockCharArrayToString
#define StringToInteger Clock_MockStringToInteger
#define TimeCurrent Clock_MockTimeCurrent
#define TimeToStruct Clock_MockTimeToStruct
#define Print Clock_MockPrint
#define MessageBox Clock_MockMessageBox
#define StringToTime Clock_ControllerParse
#define TimeGMT Clock_ControllerGMT
#define MQLInfoInteger Clock_ControllerInfo
#define Sleep Clock_ControllerSleep
#define MathMod Clock_ControllerMod
#define StringConcatenate Clock_ControllerConcat
#define GetLastError SourceError
#define ResetLastError AccountClockReset
#include "../../Include/bot-cua-toi-1/Bot1BrokerTimeController.mqh"
#undef GetLastError
#undef ResetLastError
#undef StringToTime
#undef TimeGMT
#undef MQLInfoInteger
#undef Sleep
#undef MathMod
#undef StringConcatenate
#undef WebRequest
#undef CharArrayToString
#undef StringToInteger
#undef TimeCurrent
#undef TimeToStruct
#undef Print
#undef MessageBox

Bot1BrokerTimeInputs ClockInputs;Bot1BrokerTimeState ClockState;
void Clock_WriteClockState(const int handle)
{
 FileWriteLong(handle,(long)ClockInputs.automatic);
 FileWriteLong(handle,(long)ClockInputs.winter_offset);
 FileWriteLong(handle,(long)ClockInputs.summer_offset);
 FileWriteLong(handle,(long)ClockState.native_69f60);
 FileWriteLong(handle,(long)ClockState.native_69f61);
 FileWriteLong(handle,(long)ClockState.native_69f62);
 FileWriteLong(handle,(long)ClockState.native_69f64);
 FileWriteLong(handle,(long)ClockState.native_69f68);
 FileWriteLong(handle,(long)ClockState.utc_reference);
}


int DailyBars(const string symbol,const ENUM_TIMEFRAMES period);
double DailyAccountInfoDouble(const ENUM_ACCOUNT_INFO_DOUBLE property);
bool DailyHistorySelect(const datetime from,const datetime to);
int DailyHistoryDealsTotal();
ulong DailyHistoryDealGetTicket(const int index);
long DailyHistoryDealGetInteger(const ulong ticket,const ENUM_DEAL_PROPERTY_INTEGER property);
double DailyHistoryDealGetDouble(const ulong ticket,const ENUM_DEAL_PROPERTY_DOUBLE property);
datetime DailyITime(const string symbol,const ENUM_TIMEFRAMES period,const int shift);
long PreviousHour,HourReplies[2];int HourCalls,HourEffect;
datetime HourBar(const string symbol,const ENUM_TIMEFRAMES frame,const int shift);
#define iTime HourBar
#include "../../Include/bot-cua-toi-1/Bot1StrategyHour.mqh"
#undef iTime
#define _Symbol RouteChart
int RouteConfigured;
string RouteChart;uchar RouteVirtual;int RouteConfirmation;
int TailOpenBodies,TailClosedBodies;
int LoopMask,LoopHour,HistoryMode,LoopSeries,LoopCalls,LoopHistoryCalls;bool HistoryActive;int TailTimeCalls;
long TailPreviousM5;int TailBalanceCalls;uchar TailRowsReady;long TailTimes[2];
double TailBank;int TailObjectOk,TailObjectError,TailCalls;
int LoopClosed[8];double LoopTotals[8],LoopAverages[8];
int MockResize(ulong &values[],const int size,const int reserve=0);

double BrokerFunds,BrokerFree,BrokerRequired;int BrokerCalcOk,BrokerError;
input string CheckRun="";
datetime MockBarTime(const string symbol,const ENUM_TIMEFRAMES timeframe,const int shift);
double MockHigh(const string symbol,const ENUM_TIMEFRAMES timeframe,const int shift);
double MockLow(const string symbol,const ENUM_TIMEFRAMES timeframe,const int shift);
void EntryEffect(const int api,const long property=-1);
void MockPrint(const string a,const string b,const string c);
void MockPrint(const string a,const int b,const string c,const int d,const string e,const long f,const string g);
void MockPrint(const string a,const string b,const string c,const string d,const string e,const string f);
void MockPrint(const string a,const string b,const string c,const int error);
void MockPrint(const string a,const string b,const string c,const double volume,const string d,const string e,const string f,const int error);
double MockAccountDouble(const ENUM_ACCOUNT_INFO_DOUBLE property);
datetime MockGlobalSet(const string name,const double value);
string MockAccountString(const ENUM_ACCOUNT_INFO_STRING property);
long MockAccountInteger(const ENUM_ACCOUNT_INFO_INTEGER property);
bool MockMargin(const ENUM_ORDER_TYPE type,const string symbol,const double volume,const double price,double &margin);
string MockPanelDoubleText(const double value,const int digits);
bool MockPanelObjectText(const long chart,const string name,const ENUM_OBJECT_PROPERTY_STRING property,const string value);
void MockPanelSetError(const ushort code);
int MockResize(long &values[],const int size,const int reserve=0);
bool MockSession(const string symbol,const ENUM_DAY_OF_WEEK day,const uint session,datetime &from,datetime &to);
bool MockHistorySelect(const datetime from,const datetime to);
int MockHistoryTotal();ulong MockHistoryTicket(const int index);
long MockHistoryInteger(const ulong ticket,const ENUM_DEAL_PROPERTY_INTEGER property);
string MockHistoryString(const ulong ticket,const ENUM_DEAL_PROPERTY_STRING property);
double MockHistoryDouble(const ulong ticket,const ENUM_DEAL_PROPERTY_DOUBLE property);
int SourceError();void MockSleep(const int milliseconds);
int MockInfo(const ENUM_MQL_INFO_INTEGER property);
datetime MockServer();datetime MockCurrent();datetime MockCurrent(MqlDateTime &dt);
bool MockStruct(const datetime value,MqlDateTime &dt);double MockMod(const double a,const double b);
datetime MockParse(const string value);string MockTimeText(const datetime value,const int flags=TIME_DATE|TIME_MINUTES);
string MockIntegerText(const long value,const int length=0,const ushort fill=' ');
bool MockConcat(string &target,const int year,const string suffix);void MockPrint(const string value);void MockPrint(const string a,const string b);
int MockEvents(const string currency,MqlCalendarEvent &events[]);int MockValues(const ulong id,MqlCalendarValue &values[],const datetime from,const datetime to=0);
int MockOrders();ulong MockOrderTicket(const int index);int MockPositions();ulong MockPositionTicket(const int index);
long MockOrderInteger(const ENUM_ORDER_PROPERTY_INTEGER property);string MockOrderString(const ENUM_ORDER_PROPERTY_STRING property);
double MockOrderDouble(const ENUM_ORDER_PROPERTY_DOUBLE property);bool MockOrderSelect(const ulong ticket);
bool MockSend(const MqlTradeRequest &request,MqlTradeResult &result);bool MockAsync(const MqlTradeRequest &request,MqlTradeResult &result);
long MockPositionInteger(const ENUM_POSITION_PROPERTY_INTEGER property);string MockPositionString(const ENUM_POSITION_PROPERTY_STRING property);
double MockPositionDouble(const ENUM_POSITION_PROPERTY_DOUBLE property);bool MockPositionSelect(const ulong ticket);
long MockSymbolInteger(const string symbol,const ENUM_SYMBOL_INFO_INTEGER property);bool MockSymbolInteger(const string symbol,const ENUM_SYMBOL_INFO_INTEGER property,long &value);
double MockSymbolDouble(const string symbol,const ENUM_SYMBOL_INFO_DOUBLE property);bool MockTick(const string symbol,MqlTick &tick);bool MockStopped();
int MockCountry(const string country,MqlCalendarEvent &events[]);
union S_Bits { double d;ulong u; };
ulong S_ValueBits(const double value) { S_Bits b;b.d=value;return b.u; }
double S_Sample,S_CheckPoint,S_Bid,S_Ask;long S_Now,S_Stops,S_Freeze;int S_CheckDigits,S_Fault,S_SampleCount;
ulong S_OrderHash,S_ATRSymbolHash;int S_Calls[6],S_PrintCalls,S_ATRFrame,S_ATRPeriod;
ulong S_TextHash(const string value) { ulong h=(ulong)0xcbf29ce484222325;for(int i=0;i<StringLen(value);i++) { ushort ch=StringGetCharacter(value,i);h^=(ulong)(ch&255);h*=(ulong)0x100000001b3;h^=(ulong)(ch>>8);h*=(ulong)0x100000001b3; }return h; }
ulong S_CombinedHash,S_FXServiceHash,S_FXPriceHash;int S_FXAccountReads,S_FXPriceReads;string S_FXCurrency;
void S_HashWord(ulong &hash,const ulong word) { for(int j=0;j<8;j++) { hash^=(word>>(j*8))&255;hash*=(ulong)0x100000001b3; } }
string S_SetupAccount(const ENUM_ACCOUNT_INFO_STRING property) { if(property!=ACCOUNT_CURRENCY) S_Fault=40;S_FXAccountReads++;S_HashWord(S_FXServiceHash,10);S_HashWord(S_FXServiceHash,S_TextHash(S_FXCurrency));S_HashWord(S_CombinedHash,10);S_HashWord(S_CombinedHash,S_TextHash(S_FXCurrency));return S_FXCurrency; }
double S_SetupClose(const string symbol,const ENUM_TIMEFRAMES frame,const int shift)
{
   double prices[]={2.,3.,4.,5.};double value=prices[(S_FXPriceReads++)%4];
   S_HashWord(S_FXPriceHash,S_TextHash(symbol));S_HashWord(S_FXPriceHash,(ulong)frame);S_HashWord(S_FXPriceHash,(ulong)shift);S_HashWord(S_FXPriceHash,S_ValueBits(value));
   S_HashWord(S_FXServiceHash,11);S_HashWord(S_CombinedHash,11);return value;
}
void S_Event(const int kind) { S_HashWord(S_CombinedHash,(ulong)(100+kind)); if(kind<=6) S_Calls[kind-1]++;else S_PrintCalls++;for(int i=0;i<8;i++) { S_OrderHash^=((ulong)kind>>(i*8))&255;S_OrderHash*=(ulong)0x100000001b3; } }
int S_FakeATR(const string symbol,const ENUM_TIMEFRAMES frame,const int period) { S_Event(1);S_ATRFrame=(int)frame;S_ATRPeriod=period;S_ATRSymbolHash=S_TextHash(symbol);return 17; }
int S_FakeCopy(const int handle,const int buffer,const int start,const int count,double &target[]) { S_Event(2);if(handle!=17 || buffer!=0 || start!=0 || count!=100) S_Fault=22;bool series=ArrayGetAsSeries(target);ArraySetAsSeries(target,false);ArrayResize(target,S_SampleCount);for(int j=0;j<S_SampleCount;j++) target[j]=S_Sample+250.0*j;ArraySetAsSeries(target,series);return S_SampleCount; }
bool S_FakeTick(const string symbol,MqlTick &tick) { S_Event(3);if(symbol!="XAUUSD") S_Fault=23;tick.time=(datetime)S_Now;tick.bid=S_Bid;tick.ask=S_Ask;return true; }
datetime S_FakeTime(MqlDateTime &calendar) { S_Event(4);ZeroMemory(calendar);return (datetime)S_Now; }
datetime S_FakeTime() { S_Event(4);return (datetime)S_Now; }
double S_FakeDouble(const string symbol,const ENUM_SYMBOL_INFO_DOUBLE property) { S_Event(5);if(symbol!="XAUUSD" || property!=SYMBOL_POINT) S_Fault=25;return S_CheckPoint; }
long S_FakeInteger(const string symbol,const ENUM_SYMBOL_INFO_INTEGER property) { S_Event(6);if(symbol!="XAUUSD") S_Fault=26;if(property==SYMBOL_DIGITS) return S_CheckDigits;if(property==SYMBOL_TRADE_STOPS_LEVEL) return S_Stops;if(property==SYMBOL_TRADE_FREEZE_LEVEL) return S_Freeze;S_Fault=27;return 0; }
int S_FakeLastError() { return 5017; }
void S_FakePrint(const string text) { S_Event(7); }
void S_FakePrint(const string text,const int code) { S_Event(7);if(code!=5017) S_Fault=30; }
#define Print S_FakePrint
#define GetLastError S_FakeLastError
#define iATR S_FakeATR
#define CopyBuffer S_FakeCopy
#define SymbolInfoTick S_FakeTick
#define TimeCurrent S_FakeTime
#define SymbolInfoDouble S_FakeDouble
#define SymbolInfoInteger S_FakeInteger
#define AccountInfoString S_SetupAccount
#define iClose S_SetupClose
#include "../../Include/bot-cua-toi-1/Bot1StrategySetup.mqh"
#undef AccountInfoString
#undef iClose
#undef Print
#undef GetLastError
#undef iATR
#undef CopyBuffer
#undef SymbolInfoTick
#undef TimeCurrent
#undef SymbolInfoDouble
#undef SymbolInfoInteger

#define GetLastError SourceError
#define Sleep MockSleep
#define iTime MockBarTime
#define iHigh MockHigh
#define iLow MockLow
#define AccountInfoDouble MockAccountDouble
#define GlobalVariableSet MockGlobalSet
#define AccountInfoString MockAccountString
#define AccountInfoInteger MockAccountInteger
#define OrderCalcMargin MockMargin
#define DoubleToString MockPanelDoubleText
#define ObjectSetString MockPanelObjectText
#define SetUserError MockPanelSetError
#define ArrayResize MockResize
#define SymbolInfoSessionTrade MockSession
#define HistorySelect MockHistorySelect
#define HistoryDealsTotal MockHistoryTotal
#define HistoryDealGetTicket MockHistoryTicket
#define HistoryDealGetInteger MockHistoryInteger
#define HistoryDealGetString MockHistoryString
#define HistoryDealGetDouble MockHistoryDouble
#define MQLInfoInteger MockInfo
#define TimeTradeServer MockServer
#define TimeCurrent MockCurrent
#define TimeToStruct MockStruct
#define MathMod MockMod
#define StringToTime MockParse
#define TimeToString MockTimeText
#define IntegerToString MockIntegerText
#define StringConcatenate MockConcat
#define Print MockPrint
#define CalendarEventByCurrency MockEvents
#define CalendarEventByCountry MockCountry
#define CalendarValueHistoryByEvent MockValues
#define OrdersTotal MockOrders
#define OrderGetTicket MockOrderTicket
#define PositionsTotal MockPositions
#define PositionGetTicket MockPositionTicket
#define OrderGetInteger MockOrderInteger
#define OrderGetString MockOrderString
#define OrderGetDouble MockOrderDouble
#define OrderSelect MockOrderSelect
#define OrderSend MockSend
#define OrderSendAsync MockAsync
#define PositionGetInteger MockPositionInteger
#define PositionGetString MockPositionString
#define PositionGetDouble MockPositionDouble
#define PositionSelectByTicket MockPositionSelect
#define SymbolInfoInteger MockSymbolInteger
#define SymbolInfoDouble MockSymbolDouble
#define SymbolInfoTick MockTick
#define IsStopped MockStopped
#include "../../Include/bot-cua-toi-1/Bot1EvaluationEntryLevels.mqh"
#include "../../Include/bot-cua-toi-1/Bot1EvaluationWithDisplay.mqh"
#include "../../Include/bot-cua-toi-1/Bot1StrategyHistory.mqh"
#include "../../Include/bot-cua-toi-1/Bot1StrategySelection.mqh"
#include "../../Include/bot-cua-toi-1/Bot1AccountPrefix.mqh"
#undef Bars
#define Bars DailyBars
#undef AccountInfoDouble
#define AccountInfoDouble DailyAccountInfoDouble
#undef HistorySelect
#define HistorySelect DailyHistorySelect
#undef HistoryDealsTotal
#define HistoryDealsTotal DailyHistoryDealsTotal
#undef HistoryDealGetTicket
#define HistoryDealGetTicket DailyHistoryDealGetTicket
#undef HistoryDealGetInteger
#define HistoryDealGetInteger DailyHistoryDealGetInteger
#undef HistoryDealGetDouble
#define HistoryDealGetDouble DailyHistoryDealGetDouble
#undef iTime
#define iTime DailyITime
#include "../../Include/bot-cua-toi-1/Bot1DailyLossGuard.mqh"
double Percent;Bot1DailyLossState Daily;
long HistorySelectReply,HistoryDealsTotalReply;long BarsReplies[256],EquityReplies[256],BalanceReplies[256],TimeReplies[256];
int BarsReplyCount,EquityReplyCount,BalanceReplyCount,TimeReplyCount;
int BarsReplyPos,EquityReplyPos,BalanceReplyPos,TimeReplyPos;
long DealTicket[256],DealTime[256],DealEntry[256],DealProfit[256],DealCommission[256],DealSwap[256];int DealCount,SelectedDeal;
long EffectApi[256],EffectN[256],EffectField[256],EffectValue[256];int EffectCount,ApiN[64];
bool DailyActive;int DailyExpectedBlocked;

Bot1StrategyHistoryCache LoopCache;Bot1StrategySelectionInput LoopFlags;

#undef GetLastError
#undef Sleep
#undef iTime
#undef iHigh
#undef iLow
#undef AccountInfoDouble
#undef GlobalVariableSet
#undef AccountInfoString
#undef AccountInfoInteger
#undef OrderCalcMargin
#undef DoubleToString
#undef ObjectSetString
#undef SetUserError
#undef ArrayResize
#undef SymbolInfoSessionTrade
#undef HistorySelect
#undef HistoryDealsTotal
#undef HistoryDealGetTicket
#undef HistoryDealGetInteger
#undef HistoryDealGetString
#undef HistoryDealGetDouble
#undef MQLInfoInteger
#undef TimeTradeServer
#undef TimeCurrent
#undef TimeToStruct
#undef MathMod
#undef StringToTime
#undef TimeToString
#undef IntegerToString
#undef StringConcatenate
#undef Print
#undef CalendarEventByCurrency
#undef CalendarEventByCountry
#undef CalendarValueHistoryByEvent
#undef OrdersTotal
#undef OrderGetTicket
#undef PositionsTotal
#undef PositionGetTicket
#undef OrderGetInteger
#undef OrderGetString
#undef OrderGetDouble
#undef OrderSelect
#undef OrderSend
#undef OrderSendAsync
#undef PositionGetInteger
#undef PositionGetString
#undef PositionGetDouble
#undef PositionSelectByTicket
#undef SymbolInfoInteger
#undef SymbolInfoDouble
#undef SymbolInfoTick
#undef IsStopped
#include "../../Include/bot-cua-toi-1/Bot1PanelCreation.mqh"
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
enum Parameter { p_enabled,p_use_calendar,p_throttle,p_delete_pending,p_close_positions,p_before_minutes,p_after_minutes,p_initialization_notice,p_notice,p_blocked,p_last_query,p_utc_reference,p_nfp,p_server,p_current,p_release,p_info,p_calendar_status,p_orders,p_position,p_async_mode,p_accepted,p_order_select };
long P[23],History[300];MqlDateTime Cached;
Bot1NfpFilterSettings Settings;Bot1NfpFilterState State;Bot1NewsEvents Events;Bot1NfpExecution Execution;
Bot1ReleaseFilterSettings InterestSettings,CpiSettings;Bot1ReleaseFilterState InterestState,CpiState;Bot1NewsSelection Selection;
long Extra[18],FridayData[12];Bot1FridaySettings Friday;uchar FridayClosed;
bool Mutated=false,RecordFinal=false;Bot1EntryLevelDecision Decision=BOT1_LEVEL_STOP;int OrderTypeReads=0,MagicReads=0,PriceReads=0;long WideData[21];
Bot1SpreadSettings SpreadSettings;Bot1PendingQueue Queue;double CurrentSpread;
Bot1PendingRestoreSettings Restore;long RestoreData[14],SyntheticError=-1;bool CastProofOk=true;int SendCalls=0,SleepCalls=0,RestorePrints=0;
int TotalCalls=0;long LimitData[11],LevelData[14],BarTimes[100];Bot1LevelCacheSettings LevelSettings;uint CallerIndex=0,CurrentIndex=0;
double CachedUpper[100],CachedLower[100],HighValues[16],LowValues[16];int TimeCalls=0,HighCalls=0,LowCalls=0,DigitCalls=0;
Bot1EntryLoopSettings LoopSettings;Bot1EntryLoopState LoopState;Bot1VolumeSettings VolumeSettings;Bot1VolumeState VolumeState;
long LoopData[23];double Volumes[8];long VolumeLastCheck=0,VolumeLastDeal=0;string VolumePeak="peak",VolumeTime="time",VolumeSuffix="";
uchar PanelShow;
uchar PanelTester;
int PanelMode;
uchar DaySwitch;
double ChangePercent;
double PreviousBalance;
int BlockFlags;
int TradeAllowed;
double PanelTradeRisk;
int PanelBalanceStep;
long ActiveData[11];
Bot1EvaluationPrefixSettings Prefix;Bot1EvaluationPrefixState PrefixState;long PrefixData[16];int ManagerTimeCalls=0;
Bot1DisplayState Display;int HistorySelected=-1;
Bot1PreparationInputs S_Inputs;Bot1StrategyContextInputs S_ContextInputs;Bot1ProfileRuntimeState S_Profile;Bot1StrategyContextState S_Context;Bot1PreparationState S_Preparation;
double S_ExtraDouble(const int S_SetupId,const int j) { return .5+(double)S_SetupId*.125+(double)j*.25; }
int S_ExtraInt(const int S_SetupId,const int j) { return (S_SetupId%2==0 ? 1 : -1)*(S_SetupId+j+1); }

int TapeFile,EndErrorOverride=-1;union NumberBits { double value;ulong bits; };
ulong Bits(const double value) { NumberBits n;n.value=value;return n.bits; }
void Word(const ulong value) { FileWriteLong(TapeFile,(long)value); }
void Text(const string value)
{
   if(value==NULL) { FileWriteInteger(TapeFile,-1);return; }
   int n=StringLen(value);FileWriteInteger(TapeFile,n);if(n>0) FileWriteString(TapeFile,value,n);
}
void Snapshot()
{
   uint error=EndErrorOverride>=0 ? (uint)EndErrorOverride : SourceError();

   Word(Settings.enabled);Word(Settings.use_calendar);Word(Settings.throttle);Word(Settings.delete_pending);Word(Settings.close_positions);
   Word((ulong)(long)Settings.before_minutes);Word((ulong)(long)Settings.after_minutes);
   Word(State.initialization_notice);Word(State.notice);Word(State.blocked);Word((ulong)State.last_query);Word((ulong)State.utc_reference);
   Word(InterestSettings.enabled);Word(InterestSettings.delete_pending);Word(InterestSettings.close_positions);Word((ulong)(long)InterestSettings.before_minutes);Word((ulong)(long)InterestSettings.after_minutes);Word(InterestState.notice);Word(InterestState.blocked);Word((ulong)InterestState.last_query);
   Word(CpiSettings.enabled);Word(CpiSettings.delete_pending);Word(CpiSettings.close_positions);Word((ulong)(long)CpiSettings.before_minutes);Word((ulong)(long)CpiSettings.after_minutes);Word(CpiState.notice);Word(CpiState.blocked);Word((ulong)CpiState.last_query);
   Word((ulong)Selection.block_time);Text(Selection.label);
   Word((ulong)Events.nfp);Word((ulong)Events.interest);Word((ulong)Events.cpi);
   Word((ulong)(long)Cached.year);Word((ulong)(long)Cached.mon);Word((ulong)(long)Cached.day);Word((ulong)(long)Cached.hour);
   Word((ulong)(long)Cached.min);Word((ulong)(long)Cached.sec);Word((ulong)(long)Cached.day_of_week);Word((ulong)(long)Cached.day_of_year);
   Word((ulong)(long)Execution.strategy_magic);Word((ulong)(long)Execution.magic_base);Text(S_Inputs.symbol);
   Word(Bits(Execution.tick.bid));Word(Bits(Execution.tick.ask));Word(Bits(Execution.threshold_a));Word(Bits(Execution.gap));
   Word(Execution.last_ticket);Word(Execution.deviation);
   Word((ulong)Execution.trade.request.action);
   Word((ulong)Execution.trade.request.magic);
   Word((ulong)Execution.trade.request.order);
   Text(Execution.trade.request.symbol);
   Word(Bits(Execution.trade.request.volume));
   Word(Bits(Execution.trade.request.price));
   Word(Bits(Execution.trade.request.stoplimit));
   Word(Bits(Execution.trade.request.sl));
   Word(Bits(Execution.trade.request.tp));
   Word((ulong)Execution.trade.request.deviation);
   Word((ulong)Execution.trade.request.type);
   Word((ulong)Execution.trade.request.type_filling);
   Word((ulong)Execution.trade.request.type_time);
   Word((ulong)Execution.trade.request.expiration);
   Text(Execution.trade.request.comment);
   Word((ulong)Execution.trade.request.position);
   Word((ulong)Execution.trade.request.position_by);
   Word((ulong)Execution.trade.result.retcode);
   Word((ulong)Execution.trade.result.deal);
   Word((ulong)Execution.trade.result.order);
   Word(Bits(Execution.trade.result.volume));
   Word(Bits(Execution.trade.result.price));
   Word(Bits(Execution.trade.result.bid));
   Word(Bits(Execution.trade.result.ask));
   Text(Execution.trade.result.comment);
   Word((ulong)Execution.trade.result.request_id);
   Word((ulong)Execution.trade.result.retcode_external);
   Word((ulong)Execution.trade.check.retcode);
   Word(Bits(Execution.trade.check.balance));
   Word(Bits(Execution.trade.check.equity));
   Word(Bits(Execution.trade.check.profit));
   Word(Bits(Execution.trade.check.margin));
   Word(Bits(Execution.trade.check.margin_free));
   Word(Bits(Execution.trade.check.margin_level));
   Text(Execution.trade.check.comment);
   Word(Execution.trade.magic);Word((ulong)(long)Execution.trade.preferred);Word(Execution.options.async_mode);
   Word((ulong)(long)Execution.options.log_level);Word((ulong)(long)Execution.options.margin_mode);Word(error);
   Word(Friday.enabled);Word((ulong)(long)Friday.hour);Word(FridayClosed);
   Word(SpreadSettings.enabled);Word((ulong)(long)SpreadSettings.distance_points);Word(Queue.enabled);
   Word(Bits(SpreadSettings.maximum));Word(Bits(SpreadSettings.minimum));Word(Bits(S_Preparation.unit));Word(Bits(CurrentSpread));
   for(int row=0;row<100;row++) for(int col=0;col<3;col++) Word(Bits(Queue.orders[row][col]));
   for(int row=0;row<100;row++) for(int col=0;col<2;col++) Word(Bits(Queue.results[row][col]));
   Word(Bits(Restore.sl_distance));Word(Bits(Restore.tp_distance));Word((ulong)Restore.expiration_base);
   Word(Restore.virtual_expiration);Word(Queue.error_count);Text(Restore.comment);
   Word((ulong)(long)S_Preparation.native_62428);Word((ulong)(long)S_Preparation.native_62458);
   Word(LevelSettings.blocked);Word((ulong)(long)LevelSettings.timeframe);Word((ulong)(long)LevelSettings.aux_timeframe);
   Word((ulong)(long)LevelSettings.aux_older);Word((ulong)(long)LevelSettings.aux_recent);Word((ulong)(long)LevelSettings.last_shift);Word(Bits(LevelSettings.aux_offset));
   Word(CallerIndex);Word(CurrentIndex);
   for(int i=0;i<100;i++) Word((ulong)BarTimes[i]);
   for(int i=0;i<100;i++) Word(Bits(CachedUpper[i]));
   for(int i=0;i<100;i++) Word(Bits(i==99 ? LoopState.active_step : CachedLower[i]));

   Word((ulong)(long)Execution.strategy_magic);Word((ulong)(long)Execution.magic_base);Text(S_Inputs.symbol);
   Word(Bits(Execution.tick.bid));Word(Bits(Execution.tick.ask));Word(Bits(Execution.threshold_a));Word(Bits(Execution.gap));
   Word(Execution.last_ticket);Word(Execution.deviation);
   Word((ulong)Execution.trade.request.action);
   Word((ulong)Execution.trade.request.magic);
   Word((ulong)Execution.trade.request.order);
   Text(Execution.trade.request.symbol);
   Word(Bits(Execution.trade.request.volume));
   Word(Bits(Execution.trade.request.price));
   Word(Bits(Execution.trade.request.stoplimit));
   Word(Bits(Execution.trade.request.sl));
   Word(Bits(Execution.trade.request.tp));
   Word((ulong)Execution.trade.request.deviation);
   Word((ulong)Execution.trade.request.type);
   Word((ulong)Execution.trade.request.type_filling);
   Word((ulong)Execution.trade.request.type_time);
   Word((ulong)Execution.trade.request.expiration);
   Text(Execution.trade.request.comment);
   Word((ulong)Execution.trade.request.position);
   Word((ulong)Execution.trade.request.position_by);
   Word((ulong)Execution.trade.result.retcode);
   Word((ulong)Execution.trade.result.deal);
   Word((ulong)Execution.trade.result.order);
   Word(Bits(Execution.trade.result.volume));
   Word(Bits(Execution.trade.result.price));
   Word(Bits(Execution.trade.result.bid));
   Word(Bits(Execution.trade.result.ask));
   Text(Execution.trade.result.comment);
   Word((ulong)Execution.trade.result.request_id);
   Word((ulong)Execution.trade.result.retcode_external);
   Word((ulong)Execution.trade.check.retcode);
   Word(Bits(Execution.trade.check.balance));
   Word(Bits(Execution.trade.check.equity));
   Word(Bits(Execution.trade.check.profit));
   Word(Bits(Execution.trade.check.margin));
   Word(Bits(Execution.trade.check.margin_free));
   Word(Bits(Execution.trade.check.margin_level));
   Text(Execution.trade.check.comment);
   Word(Execution.trade.magic);Word((ulong)(long)Execution.trade.preferred);Word(Execution.options.async_mode);
   Word((ulong)(long)Execution.options.log_level);Word((ulong)(long)Execution.options.margin_mode);Word(error);
   Word((ulong)(long)S_Preparation.native_62458);
   Word((ulong)(long)LoopSettings.buy_enabled);
   Word((ulong)(long)LoopSettings.sell_enabled);
   Word((ulong)(long)LoopSettings.volume_enabled);
   Word((ulong)(long)LoopSettings.delete_expired);
   Word((ulong)(long)LoopSettings.skip_position_gate);
   Word((ulong)(long)LoopSettings.replace_at_equal);
   Word((ulong)(long)LoopSettings.submission.check_free_margin);
   Word((ulong)(long)LoopSettings.submission.omit_real_sl_tp);
   Word((ulong)(long)LoopSettings.confirmation_frame);
   Word((ulong)(long)LoopSettings.older_width);
   Word((ulong)(long)LoopSettings.recent_width);
   Word((ulong)(long)LoopSettings.last_shift);
   Word((ulong)(long)LoopSettings.expiration_setting);
   Word((ulong)(long)LoopSettings.expiration_seconds);
   Word(Bits(LoopSettings.gap_points));
   Word(Bits(LoopSettings.buy_offset));
   Word(Bits(LoopSettings.sell_offset));
   Word(Bits(LoopSettings.radius));
   Word(Bits(LoopSettings.step_reference));
   Word(Bits(LoopState.candidate_buy));
   Word(Bits(LoopState.candidate_sell));
   Word(Bits(LoopState.rounded_buy));
   Word(Bits(LoopState.rounded_sell));
   Word(Bits(LoopState.active_step));
   Word((ulong)(long)VolumeSettings.use_equity);
   Word((ulong)(long)VolumeSettings.only_up);
   Word(Bits(VolumeSettings.manual_balance));
   Word(Bits(VolumeSettings.start_lots));
   Word(Bits(VolumeSettings.max_lots));
   Word(Bits(VolumeSettings.lot_scale));
   Word(Bits(VolumeSettings.manual_risk));
   Word(Bits(VolumeSettings.strategy_risk));
   Word(Bits(VolumeState.effective_balance));
   Word(Bits(VolumeState.highest_balance));
   Word((ulong)(long)VolumeState.mode);
   Word(Bits(VolumeState.strategy_loss));
   Word((ulong)(long)VolumeState.balance_step);
   for(int i=0;i<8;i++) Word(Bits(Volumes[i]));
   Word(Bits(S_Preparation.unit));Word(CurrentIndex);
   Word(Bits(Restore.sl_distance));Word(Bits(Restore.tp_distance));Word((ulong)Restore.expiration_base);
   Word(Restore.virtual_expiration);Text(Restore.comment);Word(Queue.error_count);
   for(int row=0;row<100;row++) for(int col=0;col<2;col++) Word(Bits(Queue.results[row][col]));
   Word((ulong)(long)PanelShow);
   Word((ulong)(long)PanelTester);
   Word((ulong)(long)PanelMode);
   Word((ulong)(long)DaySwitch);
   Word(Bits(ChangePercent));
   Word(Bits(PreviousBalance));
   Word((ulong)(long)BlockFlags);
   Word((ulong)(long)TradeAllowed);
   Word(Bits(PanelTradeRisk));
   Word((ulong)(long)PanelBalanceStep);
   Word((ulong)(long)VolumeState.mode);
   Word((ulong)(long)Prefix.inputs.native_6a3b4);
   Word((ulong)(long)PrefixData[1]);
   Word((ulong)(long)PrefixData[2]);
   Word((ulong)(long)PrefixData[3]);
   Word((ulong)(long)PrefixData[4]);
   Word((ulong)(long)PrefixData[5]);
   Word((ulong)(long)PrefixData[6]);
   Word((ulong)(long)PrefixData[7]);
   Word((ulong)(long)PrefixData[8]);
   Word((ulong)(long)Prefix.management_timeframe);
   Word((ulong)(long)PrefixData[10]);
   Word((ulong)(long)PrefixData[11]);
   Word((ulong)(long)PrefixData[12]);
   Word((ulong)(long)PrefixData[13]);
   Word((ulong)(long)PrefixData[14]);
   Word((ulong)(long)PrefixData[15]);
   Word((ulong)Execution.tick.time);Word(Bits(Execution.tick.bid));Word(Bits(Execution.tick.ask));Word(Bits(Execution.tick.last));
   Word(Execution.tick.volume);Word((ulong)Execution.tick.time_msc);FileWriteInteger(TapeFile,(int)Execution.tick.flags);FileWriteInteger(TapeFile,0);Word(Bits(Execution.tick.volume_real));
   for(int i=0;i<8;i++) Word((ulong)PrefixState.management_times[i]);
   Word(Bits(PrefixState.management.current_stop));Word((ulong)(long)PrefixState.management.counter);Word(PrefixState.management.table.guard);
   for(int i=0;i<500;i++) for(int j=0;j<3;j++) Word(Bits(PrefixState.management.table.rows[i][j]));
   Word((ulong)ArraySize(PrefixState.management.open_tickets));for(int i=0;i<ArraySize(PrefixState.management.open_tickets);i++) Word((ulong)PrefixState.management.open_tickets[i]);Word((ulong)PrefixState.management.table.reported_ticket);
   Word(Bits(Display.wins));Word(Bits(Display.losses));Word((ulong)(long)Display.last_hour);
   Word((ulong)LoopCalls);Word((ulong)LoopHistoryCalls);
   for(int i=0;i<8;i++)Word((ulong)(long)LoopClosed[i]);
   for(int i=0;i<8;i++)Word(Bits(LoopTotals[i]));
   for(int i=0;i<8;i++)Word(Bits(LoopAverages[i]));
   Word((ulong)(long)LoopCache.count);Word((ulong)(long)LoopCache.total);
   int n=ArraySize(LoopCache.positions);bool reverse=ArrayGetAsSeries(LoopCache.positions);Word((ulong)n);Word((ulong)reverse);
   for(int i=0;i<n;i++)Word(LoopCache.positions[reverse ? n-1-i : i]);
   n=ArraySize(LoopCache.magics);reverse=ArrayGetAsSeries(LoopCache.magics);Word((ulong)n);Word((ulong)reverse);
   for(int i=0;i<n;i++)Word((ulong)LoopCache.magics[reverse ? n-1-i : i]);
   Word((ulong)(long)TailPreviousM5);Word((ulong)(long)TailBalanceCalls);
   Word((ulong)TailRowsReady);Word((ulong)TailTimeCalls);Word((ulong)TailCalls);
   Word((ulong)TailOpenBodies);Word((ulong)TailClosedBodies);
   Word((ulong)PreviousHour);Word((ulong)HourCalls);
   Word(Bits(Percent));Word((ulong)(long)Daily.bars);Word(Daily.blocked);Word(Bits(Daily.peak));
   Clock_WriteClockState(TapeFile);Word((ulong)Clock_ApiCount);Word((ulong)Clock_HttpIndex);
   Word(AccountMode);Word((ulong)AccountReset);Word((ulong)VolumeLastCheck);Word((ulong)VolumeLastDeal);
   for(int j=0;j<2;j++)Word(Prefix.management.candle_enabled[j]);for(int j=0;j<2;j++)Word(Prefix.management.candle_timeframe[j]);Text(VolumePeak);Text(VolumeTime);
   if(RecordFinal) Word((ulong)Decision);
}
void Begin()
{
   ulong start=FileTell(TapeFile);FileWriteInteger(TapeFile,0);Snapshot();ulong end=FileTell(TapeFile);
   FileSeek(TapeFile,(long)start,SEEK_SET);FileWriteInteger(TapeFile,(int)(end-start-4));FileSeek(TapeFile,(long)end,SEEK_SET);
}
void Header(const int api,const ulong a,const ulong b,const ulong c,const ulong d,
            const string t0,const string t1,const string t2,const string t3,const int bytes)
{
   FileWriteInteger(TapeFile,api);Word(a);Word(b);Word(c);Word(d);Text(t0);Text(t1);Text(t2);Text(t3);FileWriteInteger(TapeFile,bytes);
}
void End(const int api,const ulong a=0,const ulong b=0,const ulong c=0,const ulong d=0,
         const string t0=NULL,const string t1=NULL,const string t2=NULL,const string t3=NULL)
{ uint error=SourceError();Header(api,a,b,c,d,t0,t1,t2,t3,0);FileWriteInteger(TapeFile,(int)error); }
void CalendarPayload(const MqlDateTime &dt)
{ FileWriteInteger(TapeFile,dt.year);FileWriteInteger(TapeFile,dt.mon);FileWriteInteger(TapeFile,dt.day);FileWriteInteger(TapeFile,dt.hour);FileWriteInteger(TapeFile,dt.min);FileWriteInteger(TapeFile,dt.sec);FileWriteInteger(TapeFile,dt.day_of_week);FileWriteInteger(TapeFile,dt.day_of_year); }
int MockInfo(const ENUM_MQL_INFO_INTEGER property) { Begin();int value=(int)property==7 ? (int)PrefixData[1] : ((int)property==4 ? TradeAllowed : (int)P[p_info]);End(1,(ulong)property,(ulong)(long)value);return value; }
datetime MockServer() { Begin();long value=P[p_server];End(2,(ulong)value);return (datetime)value; }
datetime MockCurrent() { Begin();long value=P[p_current];End(3,0,(ulong)value);return (datetime)value; }
datetime MockCurrent(MqlDateTime &dt)
{
   Begin();long value=P[p_current];TimeToStruct((datetime)value,dt);uint error=SourceError();
   Header(3,1,(ulong)value,0,0,NULL,NULL,NULL,NULL,32);CalendarPayload(dt);FileWriteInteger(TapeFile,(int)error);return (datetime)value;
}
bool MockStruct(const datetime value,MqlDateTime &dt)
{ Begin();bool ok=TimeToStruct(value,dt);uint error=SourceError();Header(4,(ulong)value,(ulong)ok,0,0,NULL,NULL,NULL,NULL,32);CalendarPayload(dt);FileWriteInteger(TapeFile,(int)error);return ok; }
double MockMod(const double a,const double b) { Begin();double value=MathMod(a,b);End(5,Bits(a),Bits(b),Bits(value));return value; }
datetime MockParse(const string value) { Begin();datetime result=StringToTime(value);End(6,(ulong)result,0,0,0,value);return result; }
string MockTimeText(const datetime value,const int flags)
{ Begin();string result=TimeToString(value,flags);End(7,(ulong)value,(ulong)flags,0,0,result);return result; }
string MockIntegerText(const long value,const int length,const ushort fill)
{ Begin();string result=IntegerToString(value,length,fill);End(8,(ulong)value,(ulong)(long)length,fill,0,result);return result; }
bool MockConcat(string &target,const int year,const string suffix)
{ Begin();string before=target;bool ok=StringConcatenate(target,year,suffix);End(9,(ulong)(long)year,(ulong)ok,0,0,before,suffix,target);return ok; }
void ServiceEffect(const int api,const string text=NULL,const long property=-1)
{
   const int mode=(int)FridayData[10];
   if(((mode==1 && api==13) || (mode==2 && api==17 && property==15)) && !Mutated)
   { Execution.magic_base=(int)FridayData[11];Mutated=true; }
   if(mode==3 && api==10 && text=="deleting pending order") { Execution.last_ticket=999;Mutated=true; }
   if(mode==4 && api==10 && text=="Weekend starting! closing trades..") { FridayClosed=2;Mutated=true; }

}
void WideEffect(const int api,const string text=NULL,const long property=-1)
{
   const int mode=(int)WideData[11];
   if(api==19 && property==9)
   {
      PriceReads++;
      if(mode==1 && PriceReads==1) Execution.tick.ask=105.;
      if(mode==2 && PriceReads==2) Execution.tick.ask=1000.;
   }
   if(mode==3 && api==10 && StringFind(text,"Spread too high..(")==0) Queue.enabled=0;
   if(mode==4 && api==10 && StringFind(text,"Storing pending order nr ")==0) Execution.last_ticket=999;
   if(mode==5 && api==19 && property==7) { Queue.results[0][0]=(double)(long)Execution.last_ticket;Queue.results[0][1]=3.; }
   if(mode==6 && api==17 && property==15 && MagicReads==1) Execution.strategy_magic=43;
   if(mode==7 && api==10 && StringFind(text,"Spread too high..(")==0) SpreadSettings.minimum=-1.;
   if(mode==8 && api==18) S_Inputs.symbol="OTHER";
}
int SourceError() { return SyntheticError>=0 ? (int)SyntheticError : GetLastError(); }
void SetSdkError(const int error)
{
   if(error==0) { SyntheticError=-1;ResetLastError(); }
   else SyntheticError=error;
}
void RestoreEffect(const int api,const string text=NULL)
{
   const int mode=(int)RestoreData[5];bool first=false;
   if(api==10 && (text=="Restoring pending buy-order" || text=="Restoring pending sell-order"))
   { RestorePrints++;first=RestorePrints==1; }
   if((mode==1 && first) || (mode==2 && api==21 && SendCalls==1) || (mode==3 && api==33 && SleepCalls==1))
   {
      Restore.sl_distance=12.;Restore.tp_distance=7.;S_Preparation.unit=.5;Execution.strategy_magic=77;Restore.comment="updated";
      if(mode==3) { int row=(int)RestoreData[6];Queue.orders[row][0]=RestoreData[7]==4 ? 112. : 88.;Queue.orders[row][1]=(double)RestoreData[7];Queue.orders[row][2]=.5; }
   }
   if((mode==4 || mode==5) && api==21 && SendCalls==1) Queue.enabled=(uchar)(mode==4 ? 0 : 2);
   if(mode==6 && first) { int row=(int)RestoreData[6];Queue.orders[row][0]=90.;Queue.orders[row][1]=5.;Queue.orders[row][2]=.25; }
   if(mode==8 && first) Execution.threshold_a=1000.;
   if(mode==9 && api==33 && SleepCalls==1) SetSdkError(0);
}
void MockSleep(const int milliseconds) { Begin();SleepCalls++;RestoreEffect(33);End(33,(ulong)(long)milliseconds); }
void MockPrint(const string value) { Begin();ServiceEffect(10,value);WideEffect(10,value);RestoreEffect(10,value);End(10,1,0,0,0,value); }
void MockPrint(const string a,const string b) { Begin();End(10,2,0,0,0,a,b); }
int MockEvents(const string currency,MqlCalendarEvent &events[])
{
   Begin();int status=(int)P[p_calendar_status],count=status>0 ? 2 : 0;ArrayResize(events,count);
   if(count>0)
   {
      ZeroMemory(events[0]);ZeroMemory(events[1]);events[0].id=status==3 ? 0 : 77;events[1].id=status==3 ? 0 : 88;
      events[0].name=status==4 ? NULL : (status==2 ? "Other" : "Nonfarm Payrolls");
      events[1].name=status==4 ? NULL : (status==2 ? "Other" : "CPI (YoY)");
   }
   int reply=status<0 ? -1 : count;End(11,(ulong)(long)reply,(ulong)count,0,0,currency);return reply;
}
int MockCountry(const string country,MqlCalendarEvent &events[])
{
   Begin();int status=(int)P[p_calendar_status],count=status>0 ? 1 : 0;ArrayResize(events,count);
   if(count>0) { ZeroMemory(events[0]);events[0].id=status==3 ? 0 : 99;events[0].name=status==4 ? NULL : (status==2 ? "Other" : "Fed Interest Rate Decision"); }
   int reply=status<0 ? -1 : count;End(31,(ulong)(long)reply,(ulong)count,0,0,country);return reply;
}
int MockValues(const ulong event_id,MqlCalendarValue &values[],const datetime from,const datetime to)
{ Begin();ArrayResize(values,1);ZeroMemory(values[0]);values[0].time=(datetime)(event_id==99 || event_id==0x3212255e ? Extra[16] : (event_id==88 || event_id==0x3211d735 ? Extra[17] : P[p_release]));End(12,event_id,(ulong)from,(ulong)to,1);return 1; }
void LimitEffect(const int api)
{
   const int mode=(int)LimitData[10];
   if(mode==1 && api==13 && TotalCalls==1) S_Preparation.native_62428=2;
   if(mode==2 && api==13 && TotalCalls==2) S_Preparation.native_62458=2;
   if(mode==3 && api==18) S_Preparation.native_62458=0;
   if(mode==4 && api==21 && SendCalls==1) S_Preparation.native_62428=0;
   if(mode==5 && api==14) S_Preparation.native_62458=2;
}
int MockOrders() { Begin();int index=TotalCalls<8 ? TotalCalls : 7;int total=(int)LimitData[2+index];TotalCalls++;ServiceEffect(13);LimitEffect(13);End(13,(ulong)(long)total);return total; }
ulong MockOrderTicket(const int index) { Begin();ulong value=P[p_orders]!=0 && index==0 ? (ulong)WideData[13] : 0;OrderTypeReads=0;MagicReads=0;PriceReads=0;LimitEffect(14);End(14,(ulong)(long)index,value);return value; }
int MockPositions() { Begin();int total=P[p_position]<0 ? -1 : (P[p_position]!=0 ? 1 : 0);ServiceEffect(15);End(15,(ulong)(long)total);return total; }
ulong MockPositionTicket(const int index) { Begin();ulong value=P[p_position]!=0 && index==0 ? 21 : 0;End(16,(ulong)(long)index,value);return value; }
long MockOrderInteger(const ENUM_ORDER_PROPERTY_INTEGER property)
{
   Begin();long value=property==ORDER_MAGIC ? (MagicReads++==0 ? FridayData[6] : WideData[12]) : (property==(ENUM_ORDER_PROPERTY_INTEGER)1 ? LoopData[20] : (OrderTypeReads++==0 ? FridayData[8] : FridayData[9]));
   ServiceEffect(17,NULL,(long)property);WideEffect(17,NULL,(long)property);End(17,(ulong)property,(ulong)value);return value;
}

string MockOrderString(const ENUM_ORDER_PROPERTY_STRING property)
{ Begin();string value=FridayData[7]==1 ? "xauusd" : (FridayData[7]==2 ? "OTHER" : "XAUUSD");WideEffect(18);LimitEffect(18);End(18,(ulong)property,0,0,0,value);return value; }
double MockOrderDouble(const ENUM_ORDER_PROPERTY_DOUBLE property)
{ Begin();double value=property==ORDER_PRICE_OPEN ? Number((ulong)WideData[14+(PriceReads<6 ? PriceReads : 5)]) : Number((ulong)WideData[20]);WideEffect(19,NULL,(long)property);End(19,(ulong)property,Bits(value));return value; }
bool MockOrderSelect(const ulong ticket)
{ Begin();bool ok=P[p_order_select]!=0 && ticket==11;End(20,ticket,(ulong)ok);return ok; }
bool MockSend(const MqlTradeRequest &request,MqlTradeResult &result)
{ Begin();int index=SendCalls<3 ? SendCalls : 2;bool ok=RestoreData[8+index]!=0;SetSdkError((int)RestoreData[11+index]);SendCalls++;RestoreEffect(21);LimitEffect(21);End(21,0,(ulong)ok);return ok; }
bool MockAsync(const MqlTradeRequest &request,MqlTradeResult &result)
{ Begin();int index=SendCalls<3 ? SendCalls : 2;bool ok=RestoreData[8+index]!=0;SetSdkError((int)RestoreData[11+index]);SendCalls++;RestoreEffect(21);LimitEffect(21);End(21,1,(ulong)ok);return ok; }
long MockPositionInteger(const ENUM_POSITION_PROPERTY_INTEGER property)
{ Begin();long value=property==POSITION_MAGIC ? LoopData[21] : (P[p_position]==2 ? 1 : 0);End(22,(ulong)property,(ulong)value);return value; }
string MockPositionString(const ENUM_POSITION_PROPERTY_STRING property)
{ Begin();string value=RouteConfigured!=0 || DailyActive ? "XAUUSD" : RouteChart;End(23,(ulong)property,0,0,0,value);return value; }
double MockPositionDouble(const ENUM_POSITION_PROPERTY_DOUBLE property)
{ Begin();double value=property==POSITION_VOLUME ? .25 : 0.;End(24,(ulong)property,Bits(value));return value; }
bool MockPositionSelect(const ulong ticket) { Begin();bool ok=ticket==21;End(25,ticket,(ulong)ok);return ok; }
long MockSymbolInteger(const string symbol,const ENUM_SYMBOL_INFO_INTEGER property)
{ Begin();long value=property==SYMBOL_DIGITS ? LevelData[9] : (property==SYMBOL_TRADE_FREEZE_LEVEL ? 5 : (property==SYMBOL_FILLING_MODE ? 3 : 0));EntryEffect(26,(long)property);End(26,(ulong)property,(ulong)value,0,0,symbol);return value; }
bool MockSymbolInteger(const string symbol,const ENUM_SYMBOL_INFO_INTEGER property,long &value)
{ Begin();value=(RestoreData[5]==7 && property==SYMBOL_ORDER_MODE) ? 0 : 63;if(RestoreData[5]==7 && property==SYMBOL_ORDER_MODE) SetSdkError(3);End(29,(ulong)property,(ulong)value,1,0,symbol);return true; }
double MockSymbolDouble(const string symbol,const ENUM_SYMBOL_INFO_DOUBLE property)
{ Begin();double value=property==SYMBOL_TRADE_TICK_VALUE ? 1. : (property==SYMBOL_VOLUME_MIN || property==SYMBOL_VOLUME_STEP || property==SYMBOL_POINT ? .01 : (property==SYMBOL_VOLUME_MAX ? 100. : (property==SYMBOL_BID ? Number((ulong)WideData[8]) : Number((ulong)WideData[7]))));End(27,(ulong)property,Bits(value),0,0,symbol);return value; }
bool MockTick(const string symbol,MqlTick &tick)
{
   Begin();if(PrefixData[4]!=0) { ZeroMemory(tick);tick.bid=Number((ulong)WideData[8]);tick.ask=Number((ulong)WideData[7]); }
   uint error=SourceError();Header(28,(ulong)PrefixData[3],0,0,0,symbol,NULL,NULL,NULL,64);
   Word((ulong)tick.time);Word(Bits(tick.bid));Word(Bits(tick.ask));Word(Bits(tick.last));Word(tick.volume);Word((ulong)tick.time_msc);FileWriteInteger(TapeFile,(int)tick.flags);FileWriteInteger(TapeFile,0);Word(Bits(tick.volume_real));FileWriteInteger(TapeFile,(int)error);return PrefixData[3]!=0;
}

bool MockStopped() { return false; }
double Number(const ulong bits) { NumberBits value;value.bits=bits;return value.value; }
void WriteCast(const int file,const int kind,const ulong bits,const uint error,const string text)
{
   FileWriteInteger(file,kind);FileWriteLong(file,(long)bits);FileWriteInteger(file,(int)error);
   int length=StringLen(text);FileWriteInteger(file,length);if(length>0) FileWriteString(file,text,length);
}
void DoubleCast(const int file,const double value)
{
   ResetLastError();string text=(string)value;SetUserError(7);uint before=GetLastError();string second=(string)value;uint after=GetLastError();
   if(before!=after || text!=second) CastProofOk=false;WriteCast(file,0x58,Bits(value),0xffffffff,text);
}
void TicketCast(const int file,const ulong value)
{
   ResetLastError();string text=(string)value;SetUserError(7);uint before=GetLastError();string second=(string)value;uint after=GetLastError();
   if(before!=after || text!=second) CastProofOk=false;WriteCast(file,0x55,value,0xffffffff,text);
}
void SignedCast(const int file,const int value)
{
   ResetLastError();string text=(string)value;SetUserError(7);uint before=GetLastError();string second=(string)value;uint after=GetLastError();
   if(before!=after || text!=second) CastProofOk=false;WriteCast(file,0x52,(ulong)(uint)value,0xffffffff,text);
}
void EntryEffect(const int api,const long property)
{
   const int mode=(int)LevelData[12];
   if(api==35)
   {
      if(mode==1 && TimeCalls==1) BarTimes[CallerIndex]=LevelData[10];
      if(mode==2 && TimeCalls==1) { LevelSettings.timeframe=PERIOD_M30;S_Inputs.symbol="OTHER"; }
      if(mode==8 && TimeCalls==1) LevelSettings.aux_older=0;
   }
   if(api==36 && HighCalls==1)
   {
      if(mode==3) CurrentIndex=3;
      if(mode==4) { LevelSettings.last_shift=1;Execution.tick.ask=999.; }
      if(mode==10) S_Inputs.symbol="OTHER";
   }
   if(api==37 && LowCalls==1 && mode==5) { Execution.tick.bid=-999.;Execution.threshold_a=2.; }
   if(api==26 && property==17)
   {
      DigitCalls++;
      if(mode==6) { CurrentIndex=DigitCalls==1 ? 4 : 5;LevelSettings.aux_offset=7.;S_Preparation.unit=2.;CurrentSpread=3.; }
      if(mode==7) { HighValues[2]=123.456789;LowValues[2]=78.123456; }
   }
   if(api==36 && DigitCalls>0 && mode==9) { LevelSettings.aux_timeframe=PERIOD_M30;LevelSettings.aux_older=1;LevelSettings.aux_recent=0; }
}
datetime MockBarTime(const string symbol,const ENUM_TIMEFRAMES timeframe,const int shift)
{
   if((int)timeframe==Prefix.management_timeframe)
   { Begin();long reply=PrefixData[ManagerTimeCalls==0 ? 11 : 12];ManagerTimeCalls++;End(35,(ulong)(long)timeframe,(ulong)(long)shift,(ulong)reply,0,symbol);return (datetime)reply; }
   Begin();datetime value=(datetime)LevelData[TimeCalls==0 ? 10 : 11];TimeCalls++;
   End(35,(ulong)(long)timeframe,(ulong)(long)shift,(ulong)value,0,symbol);EntryEffect(35);return value;
}
double MockHigh(const string symbol,const ENUM_TIMEFRAMES timeframe,const int shift)
{
   Begin();double value=shift>=0 ? HighValues[MathMin(shift,15)] : 0.;HighCalls++;
   End(36,(ulong)(long)timeframe,(ulong)(long)shift,Bits(value),0,symbol);EntryEffect(36);return value;
}
double MockLow(const string symbol,const ENUM_TIMEFRAMES timeframe,const int shift)
{
   Begin();double value=shift>=0 ? LowValues[MathMin(shift,15)] : 0.;LowCalls++;
   End(37,(ulong)(long)timeframe,(ulong)(long)shift,Bits(value),0,symbol);EntryEffect(37);return value;
}
void MockPrint(const string a,const string b,const string c,const string d,const string e,const string f)
{
   Begin();uint error=SourceError();int size=8+2*(StringLen(e)+StringLen(f));
   Header(10,6,0,0,0,a,b,c,d,size);Text(e);Text(f);FileWriteInteger(TapeFile,(int)error);
}
double MockAccountDouble(const ENUM_ACCOUNT_INFO_DOUBLE property)
{ Begin();double value=property==ACCOUNT_MARGIN_FREE ? BrokerFree : (property==ACCOUNT_EQUITY ? AccountEquity : AccountBalance);End(38,(ulong)property,Bits(value));return value; }
datetime MockGlobalSet(const string name,const double value)
{ Begin();End(39,Bits(value),0,0,0,name);return 0; }
string MockAccountString(const ENUM_ACCOUNT_INFO_STRING property)
{ Begin();string value="USD";End(40,(ulong)property,0,0,0,value);return value; }
long MockAccountInteger(const ENUM_ACCOUNT_INFO_INTEGER property)
{ Begin();long value=LoopData[22];End(41,(ulong)property,(ulong)value);return value; }
bool MockMargin(const ENUM_ORDER_TYPE type,const string symbol,const double volume,const double price,double &margin)
{
   Begin();margin=BrokerRequired;SetSdkError(BrokerError);uint error=SourceError();Header(42,(ulong)type,Bits(volume),Bits(price),(ulong)BrokerCalcOk,symbol,NULL,NULL,NULL,8);
   Word(Bits(margin));FileWriteInteger(TapeFile,(int)error);return BrokerCalcOk!=0;
}
string MockPanelDoubleText(const double value,const int digits)
{
   Begin();string text=DoubleToString(value,digits);End(43,Bits(value),(ulong)(uint)digits,0,0,text);return text;
}
bool MockPanelObjectText(const long chart,const string name,const ENUM_OBJECT_PROPERTY_STRING property,const string value)
{
   Begin();End(44,(ulong)chart,(ulong)property,1,0,name,value);return true;
}
void MockPanelSetError(const ushort code) { SetSdkError(65536+(int)code); }
void DateCast(const int file,const datetime value)
{
   ResetLastError();string text=(string)value;SetUserError(7);uint before=GetLastError();string second=(string)value;uint after=GetLastError();
   if(before!=after || text!=second) CastProofOk=false;WriteCast(file,0x54,(ulong)value,0xffffffff,text);
}
bool MockSession(const string symbol,const ENUM_DAY_OF_WEEK day,const uint session,datetime &from,datetime &to)
{
   Begin();bool ok=session==0 && PrefixData[2]!=0;from=PrefixData[2]==2 ? 1 : 0;to=PrefixData[2]==2 ? 2 : 86400;
   uint error=SourceError();Header(45,(ulong)(int)day,(ulong)session,(ulong)ok,0,symbol,NULL,NULL,NULL,16);
   Word((ulong)from);Word((ulong)to);FileWriteInteger(TapeFile,(int)error);return ok;
}
int MockResize(long &values[],const int size,const int reserve)
{
   Begin();int reply=ArrayResize(values,size,reserve);uint error=SourceError();int n=ArraySize(values);bool reverse=ArrayGetAsSeries(values);
   if(HistoryActive){Header(55,2,(ulong)(long)size,(ulong)(long)reserve,(ulong)(long)reply,NULL,NULL,NULL,NULL,8+n*8);Word((ulong)reverse);}
   else Header(46,(ulong)(long)size,(ulong)(long)reserve,(ulong)(long)reply,(ulong)n,NULL,NULL,NULL,NULL,n*8);
   for(int i=0;i<n;i++)Word((ulong)values[reverse ? n-1-i : i]);FileWriteInteger(TapeFile,(int)error);return reply;
}
int MockResize(ulong &values[],const int size,const int reserve)
{
   Begin();int reply=ArrayResize(values,size,reserve);uint error=SourceError();int n=ArraySize(values);bool reverse=ArrayGetAsSeries(values);
   Header(55,1,(ulong)(long)size,(ulong)(long)reserve,(ulong)(long)reply,NULL,NULL,NULL,NULL,8+n*8);Word((ulong)reverse);
   for(int i=0;i<n;i++)Word(values[reverse ? n-1-i : i]);FileWriteInteger(TapeFile,(int)error);return reply;
}

void MockPrint(const string a,const string b,const string c)
{ Begin();End(10,3,0,0,0,a,b,c); }
void MockPrint(const string a,const int b,const string c,const int d,const string e,const long f,const string g)
{ Begin();End(10,7,(ulong)(long)b,(ulong)(long)d,(ulong)f,a,c,e,g); }
void MockPrint(const string a,const string b,const string c,const int error)
{Begin();End(53,(ulong)(long)error,0,0,0,a,b,c);}
void MockPrint(const string a,const string b,const string c,const double volume,const string d,const string e,const string f,const int error)
{Begin();uint last=SourceError();int size=8+2*(StringLen(e)+StringLen(f));Header(54,Bits(volume),(ulong)(long)error,0,0,a,b,c,d,size);Text(e);Text(f);FileWriteInteger(TapeFile,(int)last);}
bool MockHistorySelect(const datetime from,const datetime to)
{ Begin();bool start=(long)to==P[p_current]+86400;bool restore=WithdrawalActive && from==0 && (long)to==2147483647;if(start)WithdrawalActive=true;bool reply=start ? AccountSelect!=0 : (restore ? AccountRestore!=0 : !(HistoryActive && HistoryMode==3));if(start && AccountSelectError!=0)SetSdkError(AccountSelectError);if(restore)WithdrawalActive=false;End(47,(ulong)from,(ulong)to,(ulong)reply);return reply; }
int MockHistoryTotal() { Begin();int total=WithdrawalActive ? AccountDealCount : (HistoryMode==2 && LoopHistoryCalls>1 ? 17 : 16);End(48,(ulong)total);return total; }
ulong MockHistoryTicket(const int index)
{ Begin();HistorySelected=index;AccountDealIndex=index;ulong reply=WithdrawalActive ? (index>=0 && index<AccountDealCount ? AccountTickets[index] : 0) : (ulong)(101+index);End(49,(ulong)(uint)index,reply);return reply; }
long MockHistoryInteger(const ulong ticket,const ENUM_DEAL_PROPERTY_INTEGER property)
{ Begin();if(WithdrawalActive){long reply=AccountDealIndex>=0 && AccountDealIndex<AccountDealCount ? (property==DEAL_TYPE ? AccountTypes[AccountDealIndex] : (property==DEAL_TIME ? AccountTimes[AccountDealIndex] : 0)) : 0;End(50,ticket,(ulong)property,(ulong)reply);return reply;}int row=(int)(ticket-101),group=row/2;long reply=0;
   if((int)property==3)reply=group%2;
   else if((int)property==4)reply=row%2;
   else if((int)property==12)reply=800-group;
   else if((int)property==11 && row%2==0)reply=(long)(int)((uint)S_ContextInputs.base_magic+(uint)((HistoryMode!=0 && LoopHistoryCalls>1) ? 8 : group+1));End(50,ticket,(ulong)property,(ulong)reply);return reply; }
string MockHistoryString(const ulong ticket,const ENUM_DEAL_PROPERTY_STRING property)
{ Begin();string reply="XAUUSD";End(51,ticket,(ulong)property,0,0,reply);return reply; }
double MockHistoryDouble(const ulong ticket,const ENUM_DEAL_PROPERTY_DOUBLE property)
{ Begin();if(WithdrawalActive){double reply=AccountDealIndex>=0 && AccountDealIndex<AccountDealCount ? AccountProfits[AccountDealIndex] : 0.;End(52,ticket,(ulong)property,Bits(reply));return reply;}double reply=(int)property==9 ? (HistorySelected%2==0 ? 0.0 : 10.0+(double)(HistorySelected/2)) : ((int)property==7 ? -.1 : -.05);End(52,ticket,(ulong)property,Bits(reply));return reply; }
Bot1EntryLevelDecision LoopEvaluate(const Bot1NfpFilterSettings &nfp_settings,Bot1NfpFilterState &nfp,
                                             const Bot1ReleaseFilterSettings &interest_settings,Bot1ReleaseFilterState &interest,
                                             const Bot1ReleaseFilterSettings &cpi_settings,Bot1ReleaseFilterState &cpi,
                                             Bot1NewsEvents &events,MqlDateTime &cached_calendar,
                                             const long &nfp_history[],const long &interest_history[],const long &cpi_history[],
                                             Bot1NfpExecution &execution,Bot1NewsSelection &selection,
                                             const Bot1FridaySettings &friday,uchar &friday_closed,
                                             const Bot1SpreadSettings &spread_settings,const double &unit,double &spread,
                                             Bot1PendingQueue &queue,Bot1PendingRestoreSettings &restore,
                                             const int &pending_enabled,const int &maximum_pending,
                                             const Bot1LevelCacheSettings &level_settings,const uint caller_index,
                                             uint &current_index,long &bar_times[],double &upper[],double &lower[],
                                             const Bot1EntryLoopSettings &loop_settings,Bot1EntryLoopState &loop_state,
                                             const Bot1VolumeSettings &volume_settings,Bot1VolumeState &volume_state,
                                             const bool reset_on_withdrawal,const string &peak_key,const string &time_key,
                                             long &last_check,long &last_deal_time,const string &suffix,double &volumes[],
                                             const uchar &panel_show,const uchar &panel_tester,const int &panel_mode,
                                             const double &panel_trade_risk,const int &panel_balance_step,
                                             const uchar &day_switch_filter,
                                             const double &balance_change_percent,double &previous_balance,
                                             Bot1EvaluationPrefixSettings &prefix,Bot1EvaluationPrefixState &state,Bot1DisplayState &display)
{CallerIndex=caller_index;LoopCalls++;Decision=Bot1EvaluateWithDisplay(nfp_settings,nfp,interest_settings,interest,cpi_settings,cpi,events,cached_calendar,nfp_history,interest_history,cpi_history,execution,selection,friday,friday_closed,spread_settings,unit,spread,queue,restore,pending_enabled,maximum_pending,level_settings,caller_index,current_index,bar_times,upper,lower,loop_settings,loop_state,volume_settings,volume_state,reset_on_withdrawal,peak_key,time_key,last_check,last_deal_time,suffix,volumes,panel_show,panel_tester,panel_mode,panel_trade_risk,panel_balance_step,day_switch_filter,balance_change_percent,previous_balance,prefix,state,display);return Decision;}
double LoopHistory(const uchar &show_tester,const string &symbol,const int &magic,const uint &current,int &closed[],Bot1StrategyHistoryCache &cache)
{HistoryActive=true;LoopHistoryCalls++;double result=Bot1StrategyClosedProfit(show_tester,symbol,magic,current,closed,cache);HistoryActive=false;return result;}
#define Bot1EvaluateWithDisplay LoopEvaluate
#define Bot1StrategyClosedProfit LoopHistory
#include "../../Include/bot-cua-toi-1/Bot1StrategyDispatcher.mqh"
#undef Bot1StrategyClosedProfit
#undef Bot1EvaluateWithDisplay

#include "../../Include/bot-cua-toi-1/Bot1ConfiguredTickFlow.mqh"
#define Bot1EvaluateWithDisplay LoopEvaluate
#include "../../Include/bot-cua-toi-1/Bot1TickTradeFlow.mqh"
#define iTime HourBar
#include "../../Include/bot-cua-toi-1/Bot1HourlyTickFlow.mqh"
#undef iTime
#undef Bot1EvaluateWithDisplay
bool DailyGuard(const double &percent,Bot1DailyLossState &state,Bot1NfpExecution &execution)
{ DailyActive=true;bool blocked=Bot1ProcessDailyLoss(percent,state,execution);DailyActive=false;return blocked; }
#define Bot1ProcessDailyLoss DailyGuard
#include "../../Include/bot-cua-toi-1/Bot1DailyTickFlow.mqh"
#undef Bot1ProcessDailyLoss

void JoinedClockUpdate(const Bot1BrokerTimeInputs &inputs,Bot1BrokerTimeState &state)
{
   Bot1UpdateBrokerTime(inputs,state);int error=GetLastError();
   FileWriteInteger(Clock_ResultFile,Clock_CaseId);FileWriteInteger(Clock_ResultFile,0);FileWriteInteger(Clock_ResultFile,error);FileWriteInteger(Clock_ResultFile,Clock_ApiCount);Clock_WriteClockState(Clock_ResultFile);
}
#define Bot1UpdateBrokerTime JoinedClockUpdate
#include "../../Include/bot-cua-toi-1/Bot1TimedTickFlow.mqh"
#undef Bot1UpdateBrokerTime

#include "../../Include/bot-cua-toi-1/Bot1AccountTickFlow.mqh"
int OnStart()
{
   if(CheckRun=="") return 1;
   string folder="bot1-account-tick-flow\\"+CheckRun+"\\";
   int file=FileOpen(folder+"cases.bin",FILE_READ|FILE_BIN);if(file==INVALID_HANDLE) return 2;
   int magic=FileReadInteger(file),version=FileReadInteger(file),count=FileReadInteger(file);
   if(magic!=0x4e465231 || version!=1 || count<1) { FileClose(file);return 3; }
   int output=FileOpen(folder+"mql5-results.bin",FILE_WRITE|FILE_BIN),tapes=FileOpen(folder+"sdk-tape.bin",FILE_WRITE|FILE_BIN);
   int casts=FileOpen(folder+"cast-values.bin",FILE_WRITE|FILE_BIN);if(casts==INVALID_HANDLE) return 8;
   FileWriteInteger(casts,magic);FileWriteInteger(casts,version);FileWriteInteger(casts,count*24);
   if(output==INVALID_HANDLE || tapes==INVALID_HANDLE) { FileClose(file);return 4; }
   FileWriteInteger(output,magic);FileWriteInteger(output,version);FileWriteInteger(output,count);
   FileWriteInteger(tapes,magic);FileWriteInteger(tapes,version);FileWriteInteger(tapes,count);
   Clock_FixtureFile=FileOpen(folder+"clock-api-fixtures.bin",FILE_WRITE|FILE_BIN);Clock_ResultFile=FileOpen(folder+"clock-mql5-results.bin",FILE_WRITE|FILE_BIN);
   if(Clock_FixtureFile==INVALID_HANDLE || Clock_ResultFile==INVALID_HANDLE)return 73;
   FileWriteInteger(Clock_FixtureFile,Clock_MAGIC);FileWriteInteger(Clock_FixtureFile,1);FileWriteInteger(Clock_FixtureFile,count);
   FileWriteInteger(Clock_ResultFile,Clock_MAGIC);FileWriteInteger(Clock_ResultFile,1);FileWriteInteger(Clock_ResultFile,count);

   for(int row=0;row<count;row++)
   {
      int id=FileReadInteger(file);for(int i=0;i<23;i++) P[i]=FileReadLong(file);
      Cached.year=FileReadInteger(file);Cached.mon=FileReadInteger(file);Cached.day=FileReadInteger(file);Cached.hour=FileReadInteger(file);
      Cached.min=FileReadInteger(file);Cached.sec=FileReadInteger(file);Cached.day_of_week=FileReadInteger(file);Cached.day_of_year=FileReadInteger(file);
      for(int i=0;i<300;i++) History[i]=FileReadLong(file);
      for(int i=0;i<18;i++) Extra[i]=FileReadLong(file);
      for(int i=0;i<12;i++) FridayData[i]=FileReadLong(file);
      for(int i=0;i<21;i++) WideData[i]=FileReadLong(file);
      ZeroMemory(SpreadSettings);ZeroMemory(Queue);SpreadSettings.enabled=(uchar)WideData[0];SpreadSettings.distance_points=(int)WideData[1];Queue.enabled=(uchar)WideData[2];
      SpreadSettings.maximum=Number((ulong)WideData[3]);SpreadSettings.minimum=Number((ulong)WideData[4]);S_Preparation.unit=Number((ulong)WideData[5]);CurrentSpread=Number((ulong)WideData[6]);
      for(int row=0;row<100;row++) for(int col=0;col<3;col++) Queue.orders[row][col]=FileReadDouble(file);
      for(int row=0;row<100;row++) for(int col=0;col<2;col++) Queue.results[row][col]=FileReadDouble(file);
      for(int i=0;i<14;i++) RestoreData[i]=FileReadLong(file);
      for(int i=0;i<11;i++) LimitData[i]=FileReadLong(file);S_Preparation.native_62428=(int)LimitData[0];S_Preparation.native_62458=(int)LimitData[1];TotalCalls=0;
      for(int i=0;i<14;i++) LevelData[i]=FileReadLong(file);ZeroMemory(LevelSettings);
      LevelSettings.blocked=(uchar)LevelData[0];LevelSettings.timeframe=(ENUM_TIMEFRAMES)LevelData[1];LevelSettings.aux_timeframe=(ENUM_TIMEFRAMES)LevelData[2];
      LevelSettings.aux_older=(int)LevelData[3];LevelSettings.aux_recent=(int)LevelData[4];LevelSettings.last_shift=(int)LevelData[5];LevelSettings.aux_offset=Number((ulong)LevelData[6]);
      CallerIndex=(uint)LevelData[7];CurrentIndex=(uint)LevelData[8];TimeCalls=0;HighCalls=0;LowCalls=0;DigitCalls=0;
      for(int i=0;i<100;i++) BarTimes[i]=FileReadLong(file);
      for(int i=0;i<100;i++) CachedUpper[i]=FileReadDouble(file);
      for(int i=0;i<100;i++) CachedLower[i]=FileReadDouble(file);
      for(int i=0;i<16;i++) HighValues[i]=FileReadDouble(file);
      for(int i=0;i<16;i++) LowValues[i]=FileReadDouble(file);
      for(int i=0;i<23;i++) LoopData[i]=FileReadLong(file);ZeroMemory(LoopSettings);ZeroMemory(LoopState);ZeroMemory(VolumeSettings);ZeroMemory(VolumeState);
      for(int i=0;i<11;i++) ActiveData[i]=FileReadLong(file);
      for(int i=0;i<16;i++) PrefixData[i]=FileReadLong(file);int S_SetupId=FileReadInteger(file),S_SetupIndex=FileReadInteger(file),S_SetupHl=FileReadInteger(file);uint S_SetupSeed=(uint)FileReadInteger(file);Bot1ProfileAdjustments S_Adjustments;S_Adjustments.randomization=FileReadDouble(file);S_Adjustments.price_delta=FileReadDouble(file);S_Adjustments.stop_delta=FileReadDouble(file);S_Adjustments.target_delta=FileReadDouble(file);S_Adjustments.trail_delta=FileReadDouble(file);BrokerFunds=FileReadDouble(file);BrokerFree=FileReadDouble(file);BrokerRequired=FileReadDouble(file);BrokerCalcOk=FileReadInteger(file);BrokerError=FileReadInteger(file);LoopMask=FileReadInteger(file);LoopHour=FileReadInteger(file);HistoryMode=FileReadInteger(file);LoopSeries=FileReadInteger(file);
      TailPreviousM5=FileReadLong(file);TailBalanceCalls=FileReadInteger(file);TailRowsReady=(uchar)FileReadInteger(file);
      TailTimes[0]=FileReadLong(file);TailTimes[1]=FileReadLong(file);TailBank=FileReadDouble(file);
      TailObjectOk=FileReadInteger(file);TailObjectError=FileReadInteger(file);RouteVirtual=(uchar)FileReadInteger(file);RouteConfirmation=FileReadInteger(file);int route_chars=FileReadInteger(file);RouteChart=route_chars<0 ? NULL : "";for(int j=0;j<route_chars;j++)RouteChart+=ShortToString((ushort)FileReadInteger(file,SHORT_VALUE));RouteConfigured=FileReadInteger(file);PreviousHour=FileReadLong(file);HourReplies[0]=FileReadLong(file);HourReplies[1]=FileReadLong(file);HourEffect=FileReadInteger(file);HourCalls=0;
      NumberBits percent_bits;percent_bits.bits=(ulong)FileReadLong(file);Percent=percent_bits.value;
      NumberBits peak_bits;peak_bits.bits=(ulong)FileReadLong(file);Daily.peak=peak_bits.value;Daily.bars=(int)FileReadLong(file);Daily.blocked=(uchar)FileReadLong(file);
      BarsReplyCount=FileReadInteger(file);if(BarsReplyCount<0 || BarsReplyCount>256) { FileClose(file);return 8; }for(int i=0;i<BarsReplyCount;i++) BarsReplies[i]=FileReadLong(file);BarsReplyPos=0;
      EquityReplyCount=FileReadInteger(file);if(EquityReplyCount<0 || EquityReplyCount>256) { FileClose(file);return 8; }for(int i=0;i<EquityReplyCount;i++) EquityReplies[i]=FileReadLong(file);EquityReplyPos=0;
      BalanceReplyCount=FileReadInteger(file);if(BalanceReplyCount<0 || BalanceReplyCount>256) { FileClose(file);return 8; }for(int i=0;i<BalanceReplyCount;i++) BalanceReplies[i]=FileReadLong(file);BalanceReplyPos=0;
      TimeReplyCount=FileReadInteger(file);if(TimeReplyCount<0 || TimeReplyCount>256) { FileClose(file);return 8; }for(int i=0;i<TimeReplyCount;i++) TimeReplies[i]=FileReadLong(file);TimeReplyPos=0;
      HistorySelectReply=FileReadInteger(file);HistoryDealsTotalReply=FileReadInteger(file);DealCount=FileReadInteger(file);if(DealCount<0 || DealCount>256) { FileClose(file);return 8; }SelectedDeal=-1;
      for(int i=0;i<DealCount;i++) { DealTicket[i]=FileReadLong(file);DealTime[i]=FileReadLong(file);DealEntry[i]=FileReadLong(file);DealProfit[i]=FileReadLong(file);DealCommission[i]=FileReadLong(file);DealSwap[i]=FileReadLong(file); }
      EffectCount=FileReadInteger(file);if(EffectCount<0 || EffectCount>256) { FileClose(file);return 8; }for(int i=0;i<EffectCount;i++) { EffectApi[i]=FileReadLong(file);EffectN[i]=FileReadLong(file);EffectField[i]=FileReadLong(file);EffectValue[i]=FileReadLong(file); }ArrayInitialize(ApiN,0);
DailyExpectedBlocked=FileReadInteger(file);DailyActive=false;Clock_SourceFile=file;
      Clock_CaseId=FileReadInteger(Clock_SourceFile);Clock_HttpCode=FileReadInteger(Clock_SourceFile);Clock_HttpError=FileReadInteger(Clock_SourceFile);Clock_DateMode=FileReadInteger(Clock_SourceFile);Clock_Hour0=FileReadInteger(Clock_SourceFile);Clock_Hour1=FileReadInteger(Clock_SourceFile);Clock_InitialError=FileReadInteger(Clock_SourceFile);
      for(int i=0;i<3;i++)Clock_NowValues[i]=FileReadLong(Clock_SourceFile);Clock_BodyLength=FileReadInteger(Clock_SourceFile);if(Clock_BodyLength<0 || Clock_BodyLength>1000000){Clock_Fault=3;break;}
      ArrayResize(Clock_Body,Clock_BodyLength);if(Clock_BodyLength>0)FileReadArray(Clock_SourceFile,Clock_Body,0,Clock_BodyLength);ClockInputs.automatic=(uchar)FileReadLong(Clock_SourceFile);ClockInputs.winter_offset=(int)FileReadLong(Clock_SourceFile);ClockInputs.summer_offset=(int)FileReadLong(Clock_SourceFile);ClockState.native_69f60=(uchar)FileReadLong(Clock_SourceFile);ClockState.native_69f61=(uchar)FileReadLong(Clock_SourceFile);ClockState.native_69f62=(uchar)FileReadLong(Clock_SourceFile);ClockState.native_69f64=(int)FileReadLong(Clock_SourceFile);ClockState.native_69f68=(int)FileReadLong(Clock_SourceFile);ClockState.utc_reference=(long)FileReadLong(Clock_SourceFile);Clock_TesterReply=FileReadInteger(Clock_SourceFile);Clock_GmtReply=FileReadLong(Clock_SourceFile);Clock_AgainCode=FileReadInteger(Clock_SourceFile);Clock_HttpIndex=0;Clock_NowIndex=0;Clock_TimeStructCalls=0;Clock_ApiCount=0;Clock_Fault=0;
if(Clock_CaseId!=id)return 72;
AccountBalance=Number((ulong)FileReadLong(file));AccountEquity=Number((ulong)FileReadLong(file));AccountManual=Number((ulong)FileReadLong(file));AccountPeak=Number((ulong)FileReadLong(file));
AccountUseEquity=FileReadInteger(file)!=0;AccountOnlyUp=FileReadInteger(file)!=0;AccountReset=FileReadInteger(file)!=0;AccountLastCheck=FileReadLong(file);AccountLastDeal=FileReadLong(file);AccountMode=(uint)FileReadInteger(file);
for(int j=0;j<2;j++)AccountFlags[j]=(uchar)FileReadInteger(file,CHAR_VALUE);for(int j=0;j<2;j++)AccountFrames[j]=(uchar)FileReadInteger(file,CHAR_VALUE);
AccountSelect=FileReadInteger(file);AccountRestore=FileReadInteger(file);AccountSelectError=FileReadInteger(file);
int peak_chars=FileReadInteger(file);AccountPeakKey="";for(int j=0;j<peak_chars;j++)AccountPeakKey+=ShortToString((ushort)FileReadInteger(file,SHORT_VALUE));
int time_chars=FileReadInteger(file);AccountTimeKey="";for(int j=0;j<time_chars;j++)AccountTimeKey+=ShortToString((ushort)FileReadInteger(file,SHORT_VALUE));
AccountDealCount=FileReadInteger(file);if(AccountDealCount<0 || AccountDealCount>8)return 74;
for(int j=0;j<AccountDealCount;j++){AccountTickets[j]=(ulong)FileReadLong(file);AccountTypes[j]=FileReadLong(file);AccountTimes[j]=FileReadLong(file);AccountProfits[j]=Number((ulong)FileReadLong(file));}
WithdrawalActive=false;AccountDealIndex=-1;

      LoopSettings.buy_enabled=(uchar)LoopData[0];
      LoopSettings.sell_enabled=(uchar)LoopData[1];
      LoopSettings.volume_enabled=(uchar)LoopData[2];
      LoopSettings.delete_expired=(uchar)LoopData[3];
      LoopSettings.skip_position_gate=(uchar)LoopData[4];
      LoopSettings.replace_at_equal=(uchar)LoopData[5];
      LoopSettings.submission.check_free_margin=(uchar)LoopData[6];
      LoopSettings.submission.omit_real_sl_tp=(uchar)LoopData[7];
      LoopSettings.confirmation_frame=(ENUM_TIMEFRAMES)LoopData[8];
      LoopSettings.older_width=(int)LoopData[9];
      LoopSettings.recent_width=(int)LoopData[10];
      LoopSettings.last_shift=(int)LoopData[11];
      LoopSettings.expiration_setting=(int)LoopData[12];
      LoopSettings.expiration_seconds=(uint)LoopData[13];
      LoopSettings.gap_points=Number((ulong)LoopData[14]);
      LoopSettings.buy_offset=Number((ulong)LoopData[15]);
      LoopSettings.sell_offset=Number((ulong)LoopData[16]);
      LoopSettings.radius=Number((ulong)LoopData[17]);
      LoopSettings.step_reference=Number((ulong)LoopData[18]);
      VolumeSettings.use_equity=0;
      VolumeSettings.only_up=1;
      VolumeSettings.manual_balance=0.0;
      VolumeSettings.start_lots=0.1;
      VolumeSettings.max_lots=Number((ulong)LoopData[19]);
      VolumeSettings.lot_scale=1.0;
      VolumeSettings.manual_risk=1.2;
      VolumeSettings.strategy_risk=3.0;
      VolumeState.effective_balance=0.0;
      VolumeState.highest_balance=10000.0;
      VolumeState.mode=0;
      VolumeState.strategy_loss=1400.0;
      VolumeState.balance_step=600;
      ArrayInitialize(Volumes,.1);VolumeLastCheck=0;VolumeLastDeal=0;VolumePeak="peak";VolumeTime="time";VolumeSuffix="";
      ZeroMemory(Restore);Restore.sl_distance=Number((ulong)RestoreData[0]);Restore.tp_distance=Number((ulong)RestoreData[1]);
      Restore.expiration_base=(datetime)RestoreData[2];Restore.virtual_expiration=(uchar)RestoreData[3];Queue.error_count=(uint)RestoreData[4];Restore.comment="restore";
      SyntheticError=-1;SendCalls=0;SleepCalls=0;RestorePrints=0;
      ZeroMemory(Friday);Friday.enabled=(uchar)FridayData[0];Friday.hour=(int)FridayData[1];FridayClosed=(uchar)FridayData[2];
      Mutated=false;OrderTypeReads=0;MagicReads=0;PriceReads=0;
      ZeroMemory(Settings);ZeroMemory(State);ZeroMemory(Events);ZeroMemory(Execution);ZeroMemory(InterestSettings);ZeroMemory(InterestState);ZeroMemory(CpiSettings);ZeroMemory(CpiState);ZeroMemory(Selection);
      InterestSettings.enabled=(uchar)Extra[0];InterestSettings.delete_pending=(uchar)Extra[1];InterestSettings.close_positions=(uchar)Extra[2];InterestSettings.before_minutes=(int)Extra[3];InterestSettings.after_minutes=(int)Extra[4];InterestState.notice=(uchar)Extra[5];InterestState.blocked=(uchar)Extra[6];InterestState.last_query=Extra[7];
      CpiSettings.enabled=(uchar)Extra[8];CpiSettings.delete_pending=(uchar)Extra[9];CpiSettings.close_positions=(uchar)Extra[10];CpiSettings.before_minutes=(int)Extra[11];CpiSettings.after_minutes=(int)Extra[12];CpiState.notice=(uchar)Extra[13];CpiState.blocked=(uchar)Extra[14];CpiState.last_query=Extra[15];
      Settings.enabled=(uchar)P[p_enabled];Settings.use_calendar=(uchar)P[p_use_calendar];Settings.throttle=(uchar)P[p_throttle];
      Settings.delete_pending=(uchar)P[p_delete_pending];Settings.close_positions=(uchar)P[p_close_positions];
      Settings.before_minutes=(int)P[p_before_minutes];Settings.after_minutes=(int)P[p_after_minutes];
      State.initialization_notice=(uchar)P[p_initialization_notice];State.notice=(uchar)P[p_notice];State.blocked=(uchar)P[p_blocked];
      State.last_query=P[p_last_query];State.utc_reference=P[p_utc_reference];Events.nfp=P[p_nfp];Events.interest=7777;Events.cpi=8888;
      Execution.strategy_magic=42;Execution.magic_base=(int)FridayData[5];S_Inputs.symbol="XAUUSD";Execution.tick.bid=Number((ulong)WideData[8]);Execution.tick.ask=Number((ulong)WideData[7]);
      Execution.threshold_a=Number((ulong)LevelData[13]);Execution.gap=Number((ulong)WideData[9]);Execution.last_ticket=(ulong)0x1122334455667788;Execution.deviation=99;Execution.options.async_mode=(uchar)P[p_async_mode];
      PanelShow=(uchar)ActiveData[0];
      PanelTester=(uchar)ActiveData[1];
      PanelMode=(int)ActiveData[2];
      DaySwitch=(uchar)ActiveData[3];
      ChangePercent=Number((ulong)ActiveData[4]);
      PreviousBalance=Number((ulong)ActiveData[5]);
      BlockFlags=(int)ActiveData[6];
      TradeAllowed=(int)ActiveData[7];
      PanelTradeRisk=Number((ulong)ActiveData[8]);
      PanelBalanceStep=(int)ActiveData[9];
      VolumeState.mode=(uint)ActiveData[10];
      ArrayResize(PrefixState.management.open_tickets,0);ZeroMemory(Prefix);ZeroMemory(PrefixState);ZeroMemory(Display);HistorySelected=-1;ManagerTimeCalls=0;
      Prefix.inputs.symbol="DETACHED";Prefix.inputs.native_6a428="XAUUSD";
      Prefix.inputs.native_6a3b4=(uchar)PrefixData[0];Prefix.management_timeframe=(int)PrefixData[9];
      for(int i=0;i<8;i++) PrefixState.management_times[i]=PrefixData[10];
      Prefix.management.finish.mode=(int)PrefixData[14];PrefixState.management.table.guard=(uchar)PrefixData[15];
      if(PrefixData[6]!=1) return 14;
      Prefix.license_valid=(uchar)PrefixData[6];Prefix.tick_management=(uchar)PrefixData[7];Prefix.bar_override=(uchar)PrefixData[8];Prefix.incoming_changed=PrefixData[13]!=0;
      DoubleCast(casts,CurrentSpread);DoubleCast(casts,Execution.tick.ask-Execution.tick.bid);TicketCast(casts,(ulong)WideData[13]);TicketCast(casts,999);TicketCast(casts,(ulong)0x1122334455667788);SignedCast(casts,0);SignedCast(casts,3);SignedCast(casts,132);SignedCast(casts,999);SignedCast(casts,5);SignedCast(casts,PanelBalanceStep);DoubleCast(casts,PanelTradeRisk);DoubleCast(casts,VolumeSettings.strategy_risk);DoubleCast(casts,ChangePercent);DateCast(casts,(datetime)Events.nfp);DateCast(casts,(datetime)Events.interest);DateCast(casts,(datetime)Events.cpi);DoubleCast(casts,-Restore.sl_distance*S_Preparation.unit);DoubleCast(casts,Restore.sl_distance*S_Preparation.unit);DoubleCast(casts,0.0);DoubleCast(casts,Execution.tick.bid);DoubleCast(casts,Execution.tick.ask);if(!CastProofOk) return 9;
      string name=folder+"tape-"+IntegerToString(id)+".bin";TapeFile=FileOpen(name,FILE_WRITE|FILE_BIN);if(TapeFile==INVALID_HANDLE) return 5;
      Print("EVALUATION_CASE:",id);      if(RouteConfigured!=0 && LoopMask!=0) {
      S_Sample=2000.0+S_SetupId*.5;S_CheckPoint=S_SetupId%2!=0 ? .001 : .01;S_CheckDigits=S_SetupId%2!=0 ? 3 : 2;S_Bid=2600.0;S_Ask=2600.25;S_Now=1792713600;S_Stops=30;S_Freeze=20;S_SampleCount=2+S_SetupId%2;
      ZeroMemory(S_Inputs);S_Inputs.symbol="XAUUSD";S_Inputs.comment="case"+IntegerToString(S_SetupId);S_Inputs.variable_distances=1;S_Inputs.adjust_lots=1;S_Inputs.max_spread=500.;S_Inputs.feature_flag=1;S_Inputs.freeze_buffer_flag=1;S_Inputs.virtual_expiration=(uchar)(S_SetupId%2);S_Inputs.min_change=.1;
      S_Inputs.native_62218=S_ExtraDouble(S_SetupId,0);
      S_Inputs.native_62220=(uchar)((S_SetupId+1)%256);
      S_Inputs.native_62228=S_ExtraDouble(S_SetupId,2);
      S_Inputs.native_62230=S_ExtraDouble(S_SetupId,3);
      S_Inputs.native_62238=S_ExtraDouble(S_SetupId,4);
      S_Inputs.native_62240=(uchar)((S_SetupId+5)%256);
      S_Inputs.native_6a5d8=S_ExtraInt(S_SetupId,6);
      S_Inputs.omit_real_sl_tp=(uchar)((S_SetupId+7)%256);
      S_Inputs.virtual_stops=(uchar)((S_SetupId+8)%256);
      S_Inputs.native_6a608=S_ExtraInt(S_SetupId,9);
      S_Inputs.check_free_margin=(uchar)((S_SetupId+10)%256);
      S_Inputs.native_62268=(uchar)((S_SetupId+11)%256);
      S_Inputs.native_622a8=(uchar)((S_SetupId+12)%256);
      S_Inputs.native_622ec=S_ExtraInt(S_SetupId,13);
      S_Inputs.native_622f0=(uchar)((S_SetupId+14)%256);
      S_Inputs.native_62390=S_ExtraDouble(S_SetupId,15);
      S_Inputs.native_62398=(uchar)((S_SetupId+16)%256);
      S_Inputs.native_623a8=S_ExtraDouble(S_SetupId,17);
      S_Inputs.native_6a740=S_ExtraDouble(S_SetupId,18);
      S_Inputs.native_623b0=S_ExtraDouble(S_SetupId,19);
      S_Inputs.native_6a748=S_ExtraInt(S_SetupId,20);
      S_Inputs.native_6a750=S_ExtraDouble(S_SetupId,21);
      S_Inputs.native_6a768=S_ExtraInt(S_SetupId,22);
      ZeroMemory(S_Profile);S_Profile.random_seed=S_SetupSeed;S_Profile.native_62360=70001;
      ZeroMemory(S_Preparation);S_OrderHash=(ulong)0xcbf29ce484222325;S_ATRFrame=0;S_ATRPeriod=0;S_ATRSymbolHash=0;
      ZeroMemory(S_ContextInputs);
      int control=S_SetupId/8;uchar keep[]={0,1,255};int magics[]={-2147483648,0,2147483647};
      S_ContextInputs.keep_comment=keep[(S_SetupId+2*control)%3];S_ContextInputs.base_magic=magics[(S_SetupId/3+control)%3];
      S_ContextInputs.comment_prefix=S_SetupId%2!=0 ? "Vàng 🚀" : "";S_ContextInputs.symbol_suffix=S_SetupId%2!=0 ? ".a" : "";
      ZeroMemory(S_Context);S_Context.order_comment="cũ"+IntegerToString(S_SetupId);S_Context.converted_value=-987.5;
      string currencies[]={"USD","EUR","JPY","CHF","VND"};S_FXCurrency=currencies[(S_SetupId/5+S_SetupIndex)%5];S_FXAccountReads=0;S_FXPriceReads=0;
      S_CombinedHash=(ulong)0xcbf29ce484222325;S_FXServiceHash=(ulong)0xcbf29ce484222325;S_FXPriceHash=(ulong)0xcbf29ce484222325;

S_Inputs.native_62268=1;S_Inputs.omit_real_sl_tp=(uchar)(S_SetupId%2);S_Inputs.virtual_stops=(uchar)(S_SetupId%2);      PanelMode=(int)S_Inputs.native_6a748;PanelTradeRisk=S_Inputs.native_6a750;PanelBalanceStep=(int)S_Inputs.native_6a768;SignedCast(casts,PanelBalanceStep);DoubleCast(casts,PanelTradeRisk);
} else {S_ContextInputs.base_magic=Execution.magic_base;SignedCast(casts,PanelBalanceStep);DoubleCast(casts,PanelTradeRisk);}
ResetLastError();
      RecordFinal=false;EndErrorOverride=-1;CallerIndex=(uint)S_SetupIndex;Decision=0;LoopCalls=0;LoopHistoryCalls=0;HistoryActive=false;TailTimeCalls=0;TailCalls=0;TailOpenBodies=0;TailClosedBodies=0;
      ZeroMemory(LoopFlags);ZeroMemory(LoopCache);ArrayResize(LoopCache.positions,0);ArrayResize(LoopCache.magics,0);ArraySetAsSeries(LoopCache.positions,(LoopSeries&1)!=0);ArraySetAsSeries(LoopCache.magics,(LoopSeries&2)!=0);LoopCache.total=-1;
      for(int i=0;i<8;i++){LoopClosed[i]=10+i;LoopTotals[i]=10.25+i;LoopAverages[i]=-300.5-i;}
LoopFlags.run_strategy_a=(LoopMask&1)!=0;LoopFlags.run_strategy_b=(LoopMask&2)!=0;LoopFlags.run_strategy_c=(LoopMask&4)!=0;LoopFlags.run_strategy_d=(LoopMask&8)!=0;LoopFlags.run_strategy_e=(LoopMask&16)!=0;LoopFlags.run_strategy_f=(LoopMask&32)!=0;LoopFlags.run_strategy_g=(LoopMask&64)!=0;LoopFlags.run_strategy_h=(LoopMask&128)!=0;S_Inputs.virtual_stops=RouteVirtual;
if(RouteConfigured!=0 && LoopMask!=0)
{
 S_Context.magic=Execution.strategy_magic;
 S_Inputs.entry.confirmation_frame=RouteConfirmation;
 Bot1ProjectPreparationToEvaluation(S_Inputs,S_Preparation,S_Context,S_ContextInputs.base_magic,Execution,Restore,LoopSettings,LevelSettings);
 Bot1ProjectEvaluationControls(S_SetupHl!=0,S_Profile,S_Context,S_Preparation,SpreadSettings,VolumeSettings,VolumeState,Prefix);
 Cached=S_Preparation.calendar;Friday.hour=S_Preparation.native_62414;ChangePercent=S_Preparation.native_62528;CurrentSpread=S_Preparation.spread;CurrentIndex=S_Preparation.strategy_index;
}
PrefixState.management.table.rows[0][0]=21.;PrefixState.management.table.rows[0][1]=2500.;PrefixState.management.table.rows[0][2]=100.;
PrefixState.management.table.rows[1][0]=999.;PrefixState.management.table.rows[1][1]=2500.;PrefixState.management.table.rows[1][2]=100.;
PrefixState.management.table.rows[499][0]=1234.;PrefixState.management.table.rows[499][1]=2500.;PrefixState.management.table.rows[499][2]=100.;
SyntheticError=-1;ResetLastError();if(Clock_InitialError>=65536)SetUserError((ushort)(Clock_InitialError-65536));
VolumeSettings.use_equity=AccountUseEquity;VolumeSettings.only_up=AccountOnlyUp;VolumeSettings.manual_balance=AccountManual;VolumeState.highest_balance=AccountPeak;VolumeLastCheck=AccountLastCheck;VolumeLastDeal=AccountLastDeal;VolumePeak=AccountPeakKey;VolumeTime=AccountTimeKey;for(int j=0;j<2;j++){Prefix.management.candle_enabled[j]=AccountFlags[j];Prefix.management.candle_timeframe[j]=AccountFrames[j];}
if(Bot1RunAccountTickTradeFlow(AccountMode,ClockInputs,ClockState,Percent,Daily,RouteChart,RouteVirtual,TailRowsReady,TailPreviousM5,TailBalanceCalls,LoopFlags,(S_SetupHl!=0),S_Adjustments,S_Inputs,S_ContextInputs,S_Profile,S_Context,S_Preparation,Execution,Settings,State,InterestSettings,InterestState,CpiSettings,CpiState,Events,Cached,History,History,History,Selection,Friday,FridayClosed,SpreadSettings,CurrentSpread,Queue,Restore,LevelSettings,CurrentIndex,BarTimes,CachedUpper,CachedLower,LoopSettings,LoopState,VolumeSettings,VolumeState,AccountReset,VolumePeak,VolumeTime,VolumeLastCheck,VolumeLastDeal,VolumeSuffix,Volumes,PanelShow,PanelTester,PanelMode,PanelTradeRisk,PanelBalanceStep,DaySwitch,ChangePercent,PreviousBalance,Prefix,PrefixState,Display,PreviousHour,LoopClosed,LoopCache,LoopTotals,LoopAverages)!=(DailyExpectedBlocked!=0 ? -1 : (RouteConfigured!=0 ? 1 : 0)))return 71;int final_error=SourceError();FileClose(TapeFile);
      int part=FileOpen(name,FILE_READ|FILE_BIN);if(part==INVALID_HANDLE) return 6;
      int size=(int)FileSize(part);uchar bytes[];ArrayResize(bytes,size);if(size>0) FileReadArray(part,bytes,0,size);FileClose(part);
      FileWriteInteger(tapes,id);FileWriteInteger(tapes,size);if(size>0) FileWriteArray(tapes,bytes,0,size);
      FileWriteInteger(output,id);TapeFile=output;EndErrorOverride=final_error;RecordFinal=true;Begin();
   }
   FileClose(file);FileClose(output);FileClose(tapes);FileClose(Clock_FixtureFile);FileClose(Clock_ResultFile);FileClose(casts);int status=FileOpen(folder+"script-status.bin",FILE_WRITE|FILE_BIN);
   if(status==INVALID_HANDLE) return 7;FileWriteInteger(status,0);FileWriteInteger(status,count);FileClose(status);return 0;
}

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
{ TailOpenBodies++;Bot1UpdateOpenStatusPanelFields(show,show_tester,seed,symbol,balance,first_volume,mode,trade_risk,strategy_risk,balance_step,events,nfp_enabled,nfp_after,interest_enabled,interest_after,cpi_enabled,cpi_after,selection,last_ticket); }
void TailClosed(const uchar &show,const uchar &show_tester,const int &seed,const string &symbol,double &wins,double &losses)
{ TailClosedBodies++;Bot1UpdateClosedStatusPanel(show,show_tester,seed,symbol,wins,losses); }

datetime HourBar(const string symbol,const ENUM_TIMEFRAMES frame,const int shift)
{
   Begin();long value=HourReplies[HourCalls<2?HourCalls:1];HourCalls++;
   End(70,(ulong)frame,(ulong)(long)shift,(ulong)value,0,symbol);
   if(HourEffect!=0 && HourCalls==1) S_Inputs.symbol="hour-mutated-symbol";
   return (datetime)value;
}

int ReplyInt(const long &items[],const int count,int &pos)
{
   if(count<=0) return 0;
   const int index=pos<count ? pos : count-1;pos++;return (int)items[index];
}
ulong ReplyBits(const long &items[],const int count,int &pos)
{
   if(count<=0) return 0;
   const int index=pos<count ? pos : count-1;pos++;return (ulong)items[index];
}
int DealIndex(const ulong ticket)
{
   if(SelectedDeal>=0 && SelectedDeal<DealCount && (ticket==0 || (ulong)DealTicket[SelectedDeal]==ticket)) return SelectedDeal;
   return -1;
}
void DailyEffect(const int api)
{
   const int n=(api>=0 && api<64) ? ++ApiN[api] : 0;
   for(int i=0;i<EffectCount;i++)
   {
      if((int)EffectApi[i]!=api || (int)EffectN[i]!=n) continue;
      if(EffectField[i]==1) { NumberBits bits;bits.bits=(ulong)EffectValue[i];Percent=bits.value; }
      else if(EffectField[i]==2) { NumberBits bits;bits.bits=(ulong)EffectValue[i];Daily.peak=bits.value; }
      else if(EffectField[i]==3) Daily.blocked=(uchar)EffectValue[i];
      else if(EffectField[i]==4) Daily.bars=(int)EffectValue[i];
   }
}
int DailyBars(const string symbol,const ENUM_TIMEFRAMES period)
{ Begin();const int value=ReplyInt(BarsReplies,BarsReplyCount,BarsReplyPos);DailyEffect(32);End(80,(ulong)period,(ulong)(long)value,0,0,symbol);return value; }
double DailyAccountInfoDouble(const ENUM_ACCOUNT_INFO_DOUBLE property)
{ Begin();const ulong bits=property==ACCOUNT_EQUITY ? ReplyBits(EquityReplies,EquityReplyCount,EquityReplyPos) : ReplyBits(BalanceReplies,BalanceReplyCount,BalanceReplyPos);NumberBits n;n.bits=bits;DailyEffect(33);End(81,(ulong)property,bits,0,0);return n.value; }
bool DailyHistorySelect(const datetime from,const datetime to)
{ Begin();const bool value=HistorySelectReply!=0;DailyEffect(34);End(82,(ulong)from,(ulong)to,(ulong)value,0);return value; }
int DailyHistoryDealsTotal()
{ Begin();const int value=(int)HistoryDealsTotalReply;DailyEffect(35);End(83,(ulong)(long)value,0,0,0);return value; }
ulong DailyHistoryDealGetTicket(const int index)
{ Begin();SelectedDeal=index>=0 && index<DealCount ? index : -1;const ulong value=SelectedDeal>=0 ? (ulong)DealTicket[SelectedDeal] : 0;DailyEffect(36);End(84,(ulong)(long)index,value,0,0);return value; }
long DailyHistoryDealGetInteger(const ulong ticket,const ENUM_DEAL_PROPERTY_INTEGER property)
{ Begin();const int i=DealIndex(ticket);long value=0;if(i>=0) value=property==DEAL_TIME ? DealTime[i] : property==DEAL_ENTRY ? DealEntry[i] : 0;DailyEffect(37);End(85,ticket,(ulong)property,(ulong)value,0);return value; }
double DailyHistoryDealGetDouble(const ulong ticket,const ENUM_DEAL_PROPERTY_DOUBLE property)
{ Begin();const int i=DealIndex(ticket);ulong bits=0;if(i>=0) bits=(ulong)(property==DEAL_PROFIT ? DealProfit[i] : property==DEAL_COMMISSION ? DealCommission[i] : property==DEAL_SWAP ? DealSwap[i] : 0);NumberBits n;n.bits=bits;DailyEffect(39);End(87,ticket,(ulong)property,bits,0);return n.value; }
datetime DailyITime(const string symbol,const ENUM_TIMEFRAMES period,const int shift)
{ Begin();const long value=(long)ReplyBits(TimeReplies,TimeReplyCount,TimeReplyPos);DailyEffect(38);End(86,(ulong)period,(ulong)(long)shift,(ulong)value,0,symbol);return (datetime)value; }
