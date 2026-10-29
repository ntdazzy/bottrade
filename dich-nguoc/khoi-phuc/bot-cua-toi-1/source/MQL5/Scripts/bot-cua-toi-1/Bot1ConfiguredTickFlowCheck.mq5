#property strict
#include "../../Include/bot-cua-toi-1/Bot1TickSymbolRouting.mqh"
#include "../../Include/bot-cua-toi-1/Bot1StrategyCycle.mqh"
#include "../../Include/bot-cua-toi-1/Bot1StrategySelection.mqh"
input string CheckRun="";
#include "../../Include/bot-cua-toi-1/Bot1PanelCreation.mqh"
#include "../../Include/bot-cua-toi-1/Bot1StartupTail.mqh"
#include "../../Include/bot-cua-toi-1/Bot1ClosedStatusPanel.mqh"
void MockCreate(Bot1PanelCreationState &p,const Bot1NewsEvents &events,const Bot1NewsWindows &windows,Bot1NewsSelection &selection);
void MockOpen(const uchar &show,const uchar &tester,const int &seed,const string &symbol,const double &balance,const double &volume,
              const int &mode,const double &risk,const double &strategy_risk,const int &step,const Bot1NewsEvents &events,
              const Bot1NewsWindows &windows,Bot1NewsSelection &selection,ulong &ticket);
void MockClosed(const uchar &show,const uchar &tester,const int &seed,const string &symbol,double &wins,double &losses);
long MockSymbol(const string symbol,const ENUM_SYMBOL_INFO_INTEGER prop);int MockInfo(const ENUM_MQL_INFO_INTEGER prop);
bool MockSelect(const datetime from,const datetime to);int MockTotal();ulong MockTicket(const int index);
datetime MockTime();long MockDealInteger(const ulong ticket,const ENUM_DEAL_PROPERTY_INTEGER prop);
double MockDealDouble(const ulong ticket,const ENUM_DEAL_PROPERTY_DOUBLE prop);
#define Bot1CreateInfoPanel MockCreate
#define Bot1UpdateOpenStatusPanel MockOpen
#define Bot1UpdateClosedStatusPanel MockClosed
#define SymbolInfoInteger MockSymbol
#define MQLInfoInteger MockInfo
#define HistorySelect MockSelect
#define HistoryDealsTotal MockTotal
#define HistoryDealGetTicket MockTicket
#define TimeCurrent MockTime
#define HistoryDealGetInteger MockDealInteger
#define HistoryDealGetDouble MockDealDouble
void MockOpenFields(const uchar &show,const uchar &tester,const int &seed,const string &symbol,const double &balance,const double &volume,
   const int &mode,const double &risk,const double &strategy_risk,const int &step,const Bot1NewsEvents &events,
   const uchar &nfp_enabled,const int &nfp_after,const uchar &ir_enabled,const int &ir_after,const uchar &cpi_enabled,const int &cpi_after,
   Bot1NewsSelection &selection,ulong &ticket);
datetime TailBar(const string symbol,const ENUM_TIMEFRAMES frame,const int shift);
double TailBalance(const ENUM_ACCOUNT_INFO_DOUBLE property);
string TailDouble(const double value,const int digits=8);
string TailInteger(const long value,const int width=0,const ushort fill=32);
bool TailObject(const long chart,const string name,const ENUM_OBJECT_PROPERTY_STRING property,const string value);
#define iTime TailBar
#define AccountInfoDouble TailBalance
#define DoubleToString TailDouble
#define IntegerToString TailInteger
#define ObjectSetString TailObject
#define Bot1UpdateOpenStatusPanelFields MockOpenFields
#include "../../Include/bot-cua-toi-1/Bot1DispatchTail.mqh"
#undef Bot1UpdateOpenStatusPanelFields
#undef iTime
#undef AccountInfoDouble
#undef DoubleToString
#undef IntegerToString
#undef ObjectSetString
#undef Bot1CreateInfoPanel
#undef Bot1UpdateOpenStatusPanel
#undef Bot1UpdateClosedStatusPanel
#undef SymbolInfoInteger
#undef MQLInfoInteger
#undef HistorySelect
#undef HistoryDealsTotal
#undef HistoryDealGetTicket
#undef TimeCurrent
#undef HistoryDealGetInteger
#undef HistoryDealGetDouble
Bot1StrategySelectionInput Join_settings;
Bot1ProfileAdjustments Join_adjustments;
Bot1PreparationInputs Join_inputs;
Bot1StrategyContextInputs Join_context_inputs;
Bot1ProfileRuntimeState Join_profile_state;
Bot1StrategyContextState Join_context_state;
Bot1PreparationState Join_preparation;
Bot1NfpExecution Join_execution;
Bot1NfpFilterSettings Join_nfp_settings;
Bot1NfpFilterState Join_nfp;
Bot1ReleaseFilterSettings Join_interest_settings;
Bot1ReleaseFilterState Join_interest;
Bot1ReleaseFilterSettings Join_cpi_settings;
Bot1ReleaseFilterState Join_cpi;
long Join_nfp_history[300];
long Join_interest_history[300];
long Join_cpi_history[300];
Bot1FridaySettings Join_friday;
uchar Join_friday_closed;
Bot1SpreadSettings Join_spread_settings;
double Join_spread;
Bot1PendingQueue Join_queue;
Bot1PendingRestoreSettings Join_restore;
Bot1LevelCacheSettings Join_level_settings;
double Join_upper[8];
double Join_lower[8];
Bot1EntryLoopSettings Join_loop_settings;
Bot1EntryLoopState Join_loop_state;
Bot1VolumeSettings Join_volume_settings;
Bot1VolumeState Join_volume_state;
bool Join_reset_on_withdrawal;
string Join_peak_key;
string Join_time_key;
long Join_last_check;
long Join_last_deal_time;
string Join_suffix;
double Join_volumes[8];
uchar Join_day_switch_filter;
double Join_balance_change_percent;
Bot1EvaluationPrefixSettings Join_prefix;
Bot1EvaluationPrefixState Join_state;
Bot1DisplayState Join_display;
int Join_closed_trades[8];
Bot1StrategyHistoryCache Join_history_cache;
double Join_strategy_totals[8];
double Join_strategy_average[8];
Bot1PanelCreationState P;Bot1NewsEvents Events;Bot1NewsWindows Windows;Bot1NewsSelection Selection;Bot1StartupTailState State;
MqlDateTime Calendar;uint Index;double StartLots;int LastHour,Magic;uchar Show,Tester,HistoryWindow;
string TradeComment;long BarTimes[8];
union Number{double value;ulong word;};
ulong Bits(const double v){Number n;n.value=v;return n.word;}double Value(const ulong v){Number n;n.word=v;return n.value;}
long PreviousM5;int BalanceCalls;double CachedBalance,BankReply;int ObjectReply,ObjectError;uint LogicalError;
int Tape,ErrorOverride=-1,Counts[29],InfoReply,SelectReply,TotalReply,DealCount,Selected,EffectCount,Result;
ulong Deals[32][4],Effects[32][4];long Times[8];bool Final=false;
void Word(const ulong v){FileWriteLong(Tape,(long)v);}
void Text(const string v){int n=v==NULL ? -1 : StringLen(v);FileWriteInteger(Tape,n);if(n>0)FileWriteString(Tape,v,n);}
string ReadText(const int file){int n=FileReadInteger(file);return n<0 ? NULL : (n==0 ? "" : FileReadString(file,n));}
void Snapshot(){Word((ulong)(long)P.font);
Word(Bits(P.scale));
Word((ulong)(long)P.color_flag);
Word((ulong)(long)P.mode);
Word(Bits(Join_volume_settings.strategy_risk));
Word(Bits(P.trade_risk));
Word((ulong)(long)P.balance_step);
Word(Bits(P.cell_x));
Word(Bits(P.cell_y));
Word((ulong)(long)P.cell_font_flag);
Word((ulong)(long)P.closed_star);
Word((ulong)(long)P.rows_ready);
Word(Bits(Join_strategy_totals[0]));
Word(Bits(Join_strategy_totals[1]));
Word(Bits(Join_strategy_totals[2]));
Word(Bits(Join_strategy_totals[3]));
Word(Bits(Join_strategy_totals[4]));
Word(Bits(Join_strategy_totals[5]));
Word(Bits(Join_strategy_totals[6]));
Word(Bits(Join_strategy_totals[7]));
Word(Bits(Join_strategy_average[0]));
Word(Bits(Join_strategy_average[1]));
Word(Bits(Join_strategy_average[2]));
Word(Bits(Join_strategy_average[3]));
Word(Bits(Join_strategy_average[4]));
Word(Bits(Join_strategy_average[5]));
Word(Bits(Join_strategy_average[6]));
Word(Bits(Join_strategy_average[7]));
Word(Bits(Join_volumes[0]));
Word(Bits(Join_volumes[1]));
Word(Bits(Join_volumes[2]));
Word(Bits(Join_volumes[3]));
Word(Bits(Join_volumes[4]));
Word(Bits(Join_volumes[5]));
Word(Bits(Join_volumes[6]));
Word(Bits(Join_volumes[7]));
Word((ulong)(long)Events.nfp);
Word((ulong)(long)Events.interest);
Word((ulong)(long)Events.cpi);
Word((ulong)(long)Join_nfp_settings.enabled);
Word((ulong)(long)Join_interest_settings.enabled);
Word((ulong)(long)Join_cpi_settings.enabled);
Word((ulong)(long)Join_nfp_settings.after_minutes);
Word((ulong)(long)Join_interest_settings.after_minutes);
Word((ulong)(long)Join_cpi_settings.after_minutes);
Word((ulong)(long)Selection.block_time);
Text(Selection.label);
Word((ulong)(long)Index);
Word(Bits(StartLots));
Word((ulong)(long)Calendar.hour);
Word((ulong)(long)LastHour);
Word((ulong)(long)Show);
Word((ulong)(long)Tester);
Word((ulong)(long)HistoryWindow);
Word((ulong)(long)Magic);
Word((ulong)(long)Join_context_inputs.base_magic);
Word(Bits(Join_volume_state.effective_balance));
Word((ulong)(long)Join_execution.last_ticket);
Word(Bits(Join_display.wins));
Word(Bits(Join_display.losses));
Text(TradeComment);
Text(Join_inputs.symbol);
Text(State.buy_first);
Text(State.buy_second);
Text(State.sell_first);
Text(State.sell_second);
Word((ulong)(long)BarTimes[0]);
Word((ulong)(long)BarTimes[1]);
Word((ulong)(long)BarTimes[2]);
Word((ulong)(long)BarTimes[3]);
Word((ulong)(long)BarTimes[4]);
Word((ulong)(long)BarTimes[5]);
Word((ulong)(long)BarTimes[6]);
Word((ulong)(long)BarTimes[7]);
Word((ulong)(long)PreviousM5);
Word((ulong)(long)BalanceCalls);
Word(Bits(CachedBalance)); Word(ErrorOverride<0 ? LogicalError : (uint)ErrorOverride);if(Final)Word((ulong)(long)Result);}
void Begin(){ulong at=FileTell(Tape);FileWriteInteger(Tape,0);Snapshot();ulong end=FileTell(Tape);FileSeek(Tape,(long)at,SEEK_SET);FileWriteInteger(Tape,(int)(end-at-4));FileSeek(Tape,(long)end,SEEK_SET);}
void End(const int api,const ulong a=0,const ulong b=0,const ulong c=0,const string value=NULL){FileWriteInteger(Tape,api);Word(a);Word(b);Word(c);Text(value);FileWriteInteger(Tape,(int)LogicalError);}
void Effect(const int api){int n=++Counts[api];for(int i=0;i<EffectCount;i++){if((int)Effects[i][0]!=api || (int)Effects[i][1]!=n)continue;ulong v=Effects[i][3];switch((int)Effects[i][2]){case 0:P.font=(int)v;break;case 1:P.scale=Value(v);break;case 2:P.color_flag=(uchar)v;break;case 3:P.mode=(int)v;break;case 4:Join_volume_settings.strategy_risk=Value(v);break;case 5:P.trade_risk=Value(v);break;case 6:P.balance_step=(int)v;break;case 7:P.cell_x=Value(v);break;case 8:P.cell_y=Value(v);break;case 9:P.cell_font_flag=(uchar)v;break;case 10:P.closed_star=(uchar)v;break;case 11:P.rows_ready=(uchar)v;break;case 12:Join_strategy_totals[0]=Value(v);break;case 13:Join_strategy_totals[1]=Value(v);break;case 14:Join_strategy_totals[2]=Value(v);break;case 15:Join_strategy_totals[3]=Value(v);break;case 16:Join_strategy_totals[4]=Value(v);break;case 17:Join_strategy_totals[5]=Value(v);break;case 18:Join_strategy_totals[6]=Value(v);break;case 19:Join_strategy_totals[7]=Value(v);break;case 20:Join_strategy_average[0]=Value(v);break;case 21:Join_strategy_average[1]=Value(v);break;case 22:Join_strategy_average[2]=Value(v);break;case 23:Join_strategy_average[3]=Value(v);break;case 24:Join_strategy_average[4]=Value(v);break;case 25:Join_strategy_average[5]=Value(v);break;case 26:Join_strategy_average[6]=Value(v);break;case 27:Join_strategy_average[7]=Value(v);break;case 28:Join_volumes[0]=Value(v);break;case 29:Join_volumes[1]=Value(v);break;case 30:Join_volumes[2]=Value(v);break;case 31:Join_volumes[3]=Value(v);break;case 32:Join_volumes[4]=Value(v);break;case 33:Join_volumes[5]=Value(v);break;case 34:Join_volumes[6]=Value(v);break;case 35:Join_volumes[7]=Value(v);break;case 36:Events.nfp=(long)v;break;case 37:Events.interest=(long)v;break;case 38:Events.cpi=(long)v;break;case 39:Join_nfp_settings.enabled=(uchar)v;break;case 40:Join_interest_settings.enabled=(uchar)v;break;case 41:Join_cpi_settings.enabled=(uchar)v;break;case 42:Join_nfp_settings.after_minutes=(int)v;break;case 43:Join_interest_settings.after_minutes=(int)v;break;case 44:Join_cpi_settings.after_minutes=(int)v;break;case 45:Selection.block_time=(long)v;break;case 47:Index=(uint)v;break;case 48:StartLots=Value(v);break;case 49:Calendar.hour=(int)v;break;case 50:LastHour=(int)v;break;case 51:Show=(uchar)v;break;case 52:Tester=(uchar)v;break;case 53:HistoryWindow=(uchar)v;break;case 54:Magic=(int)v;break;case 55:Join_context_inputs.base_magic=(int)v;break;case 56:Join_volume_state.effective_balance=Value(v);break;case 57:Join_execution.last_ticket=v;break;case 58:Join_display.wins=Value(v);break;case 59:Join_display.losses=Value(v);break;case 66:BarTimes[0]=(long)v;break;case 67:BarTimes[1]=(long)v;break;case 68:BarTimes[2]=(long)v;break;case 69:BarTimes[3]=(long)v;break;case 70:BarTimes[4]=(long)v;break;case 71:BarTimes[5]=(long)v;break;case 72:BarTimes[6]=(long)v;break;case 73:BarTimes[7]=(long)v;break;case 74:PreviousM5=(long)v;break;case 75:BalanceCalls=(int)v;break;case 76:CachedBalance=Value(v);break;}}}
long MockSymbol(const string symbol,const ENUM_SYMBOL_INFO_INTEGER prop){Begin();End(1,(ulong)prop,2,0,symbol);Effect(1);return 2;}
int MockInfo(const ENUM_MQL_INFO_INTEGER prop){Begin();End(2,(ulong)prop,(ulong)(long)InfoReply);Effect(2);return InfoReply;}
bool MockSelect(const datetime from,const datetime to){Begin();End(3,(ulong)from,(ulong)to,(ulong)SelectReply);Effect(3);return SelectReply!=0;}
int MockTotal(){Begin();End(4,(ulong)(long)TotalReply);Effect(4);return TotalReply;}
ulong MockTicket(const int index){Begin();Selected=index;ulong v=index>=0 && index<DealCount ? Deals[index][0] : 0;End(5,(ulong)(long)index,v);Effect(5);return v;}
datetime MockTime(){Begin();long v=Times[Counts[6]%8];End(6,(ulong)v);Effect(6);return (datetime)v;}
long MockDealInteger(const ulong ticket,const ENUM_DEAL_PROPERTY_INTEGER prop){Begin();long v=Selected>=0 && Selected<DealCount ? (long)Deals[Selected][prop==2 ? 1 : 2] : 0;End(7,ticket,(ulong)prop,(ulong)v);Effect(7);return v;}
double MockDealDouble(const ulong ticket,const ENUM_DEAL_PROPERTY_DOUBLE prop){Begin();double v=Selected>=0 && Selected<DealCount ? Value(Deals[Selected][3]) : 0.;End(8,ticket,(ulong)prop,Bits(v));Effect(8);return v;}
void MockCreate(Bot1PanelCreationState &p,const Bot1NewsEvents &events,const Bot1NewsWindows &windows,Bot1NewsSelection &selection){Begin();End(20);Word((ulong)(long)p.font);
Word(Bits(p.scale));
Word((ulong)(long)p.color_flag);
Word((ulong)(long)p.mode);
Word(Bits(p.strategy_risk));
Word(Bits(p.trade_risk));
Word((ulong)(long)p.balance_step);
Word(Bits(p.cell_x));
Word(Bits(p.cell_y));
Word((ulong)(long)p.cell_font_flag);
Word((ulong)(long)p.closed_star);
Word((ulong)(long)p.rows_ready);
Word(Bits(p.closed[0]));
Word(Bits(p.closed[1]));
Word(Bits(p.closed[2]));
Word(Bits(p.closed[3]));
Word(Bits(p.closed[4]));
Word(Bits(p.closed[5]));
Word(Bits(p.closed[6]));
Word(Bits(p.closed[7]));
Word(Bits(p.per_trade[0]));
Word(Bits(p.per_trade[1]));
Word(Bits(p.per_trade[2]));
Word(Bits(p.per_trade[3]));
Word(Bits(p.per_trade[4]));
Word(Bits(p.per_trade[5]));
Word(Bits(p.per_trade[6]));
Word(Bits(p.per_trade[7]));
Word(Bits(p.lots[0]));
Word(Bits(p.lots[1]));
Word(Bits(p.lots[2]));
Word(Bits(p.lots[3]));
Word(Bits(p.lots[4]));
Word(Bits(p.lots[5]));
Word(Bits(p.lots[6]));
Word(Bits(p.lots[7]));
Word((ulong)(long)events.nfp);
Word((ulong)(long)events.interest);
Word((ulong)(long)events.cpi);
Word((ulong)(long)windows.nfp_enabled);
Word((ulong)(long)windows.interest_enabled);
Word((ulong)(long)windows.cpi_enabled);
Word((ulong)(long)windows.nfp_after);
Word((ulong)(long)windows.interest_after);
Word((ulong)(long)windows.cpi_after);
Word((ulong)(long)selection.block_time);
Text(selection.label); Effect(20);}
void MockOpen(const uchar &show,const uchar &tester,const int &seed,const string &symbol,const double &balance,const double &volume,
              const int &mode,const double &risk,const double &strategy_risk,const int &step,const Bot1NewsEvents &events,
              const Bot1NewsWindows &windows,Bot1NewsSelection &selection,ulong &ticket){Begin();End(21);Word((ulong)(long)show);
Word((ulong)(long)tester);
Word((ulong)(long)seed);
Text(symbol);
Word(Bits(balance));
Word(Bits(volume));
Word((ulong)(long)mode);
Word(Bits(risk));
Word(Bits(strategy_risk));
Word((ulong)(long)step);
Word((ulong)(long)events.nfp);
Word((ulong)(long)events.interest);
Word((ulong)(long)events.cpi);
Word((ulong)(long)windows.nfp_enabled);
Word((ulong)(long)windows.interest_enabled);
Word((ulong)(long)windows.cpi_enabled);
Word((ulong)(long)windows.nfp_after);
Word((ulong)(long)windows.interest_after);
Word((ulong)(long)windows.cpi_after);
Word((ulong)(long)selection.block_time);
Text(selection.label);
Word((ulong)(long)ticket); Effect(21);}
void MockClosed(const uchar &show,const uchar &tester,const int &seed,const string &symbol,double &wins,double &losses){Begin();End(22);Word((ulong)(long)show);
Word((ulong)(long)tester);
Word((ulong)(long)seed);
Text(symbol);
Word(Bits(wins));
Word(Bits(losses)); Effect(22);}
void MockOpenFields(const uchar &show,const uchar &tester,const int &seed,const string &symbol,const double &balance,const double &volume,
   const int &mode,const double &risk,const double &strategy_risk,const int &step,const Bot1NewsEvents &events,
   const uchar &nfp_enabled,const int &nfp_after,const uchar &ir_enabled,const int &ir_after,const uchar &cpi_enabled,const int &cpi_after,
   Bot1NewsSelection &selection,ulong &ticket)
{Bot1NewsWindows w;w.nfp_enabled=nfp_enabled;w.nfp_after=nfp_after;w.interest_enabled=ir_enabled;w.interest_after=ir_after;w.cpi_enabled=cpi_enabled;w.cpi_after=cpi_after;
 MockOpen(show,tester,seed,symbol,balance,volume,mode,risk,strategy_risk,step,events,w,selection,ticket);}
datetime TailBar(const string symbol,const ENUM_TIMEFRAMES frame,const int shift){Begin();long value=Times[Counts[23]%8];End(23,(ulong)frame,(ulong)(long)shift,(ulong)value,symbol);Effect(23);return (datetime)value;}
double TailBalance(const ENUM_ACCOUNT_INFO_DOUBLE property){Begin();double value=BankReply;End(24,(ulong)property,Bits(value));Effect(24);return value;}
string TailDouble(const double value,const int digits){Begin();string result=DoubleToString(value,digits);End(25,Bits(value),(ulong)(long)digits,0,result);Effect(25);return result;}
string TailInteger(const long value,const int width,const ushort fill){Begin();string result=IntegerToString(value,width,fill);End(26,(ulong)value,(ulong)(long)width,(ulong)fill,result);Effect(26);return result;}
bool TailObject(const long chart,const string name,const ENUM_OBJECT_PROPERTY_STRING property,const string value){Begin();LogicalError=(uint)ObjectError;End(27,(ulong)chart,(ulong)property,(ulong)ObjectReply,name);Text(value);Effect(27);return ObjectReply!=0;}

bool FlowRouteSymbol(const string &chart,string &working)
{bool result=Bot1PrepareTickSymbol(chart,working);LogicalError=GetLastError();return result;}
int ProbeCalls;
Bot1EntryLevelDecision FlowStrategyProbe(const uint index,const bool use_hl,
                                            const Bot1ProfileAdjustments &adjustments,
                                            Bot1PreparationInputs &inputs,
                                            const Bot1StrategyContextInputs &context_inputs,
                                            Bot1ProfileRuntimeState &profile_state,
                                            Bot1StrategyContextState &context_state,
                                            Bot1PreparationState &preparation,
                                            Bot1NfpExecution &execution,
                                            const Bot1NfpFilterSettings &nfp_settings,Bot1NfpFilterState &nfp,
                                            const Bot1ReleaseFilterSettings &interest_settings,Bot1ReleaseFilterState &interest,
                                            const Bot1ReleaseFilterSettings &cpi_settings,Bot1ReleaseFilterState &cpi,
                                            Bot1NewsEvents &events,MqlDateTime &cached_calendar,
                                            const long &nfp_history[],const long &interest_history[],const long &cpi_history[],
                                            Bot1NewsSelection &selection,const Bot1FridaySettings &friday,uchar &friday_closed,
                                            Bot1SpreadSettings &spread_settings,double &spread,
                                            Bot1PendingQueue &queue,Bot1PendingRestoreSettings &restore,
                                            Bot1LevelCacheSettings &level_settings,
                                            uint &current_index,long &bar_times[],double &upper[],double &lower[],
                                            Bot1EntryLoopSettings &loop_settings,Bot1EntryLoopState &loop_state,
                                            Bot1VolumeSettings &volume_settings,Bot1VolumeState &volume_state,
                                            const bool reset_on_withdrawal,const string &peak_key,const string &time_key,
                                            long &last_check,long &last_deal_time,const string &suffix,double &volumes[],
                                            const uchar &panel_show,const uchar &panel_tester,const int &panel_mode,
                                            const double &panel_trade_risk,const int &panel_balance_step,
                                            const uchar &day_switch_filter,const double &balance_change_percent,
                                            double &previous_balance,Bot1EvaluationPrefixSettings &prefix,
                                            Bot1EvaluationPrefixState &state,Bot1DisplayState &display,
                                            const bool hour_changed,int &closed_trades[],
                                            Bot1StrategyHistoryCache &history_cache,
                                            double &strategy_totals[],double &strategy_average[])
{
   Begin();End(28,index,0,0,NULL);ProbeCalls++;
   strategy_totals[index]=100.0+(double)index;strategy_average[index]=(double)index+0.125;volumes[index]=(double)index+0.015;
   volume_state.effective_balance=1000.0+(double)index;previous_balance=2000.0+(double)index;display.wins=(double)index+0.5;display.losses=(double)index+0.25;execution.last_ticket=(ulong)(900+index);current_index=index;
   inputs.symbol="XAUUSD.stage"+IntegerToString((long)index,0,32);return BOT1_LEVEL_STOP;
}

#define Bot1SetupEvaluateAndUpdateStatistics FlowStrategyProbe
#define Bot1PrepareTickSymbol FlowRouteSymbol
#include "../../Include/bot-cua-toi-1/Bot1ConfiguredTickFlow.mqh"
#undef Bot1PrepareTickSymbol
#undef Bot1SetupEvaluateAndUpdateStatistics
int OnStart()
{
   if(CheckRun=="")return 1;string folder="bot1-configured-tail\\"+CheckRun+"\\";
   int file=FileOpen(folder+"cases.bin",FILE_READ|FILE_BIN);if(file==INVALID_HANDLE)return 2;
   int magic=FileReadInteger(file),version=FileReadInteger(file),count=FileReadInteger(file);if(magic!=0x54414931 || version!=1 || count<1)return 3;
   int output=FileOpen(folder+"mql5-results.bin",FILE_WRITE|FILE_BIN),tapes=FileOpen(folder+"sdk-tape.bin",FILE_WRITE|FILE_BIN);if(output==INVALID_HANDLE || tapes==INVALID_HANDLE)return 4;
   FileWriteInteger(output,magic);FileWriteInteger(output,version);FileWriteInteger(output,count);FileWriteInteger(tapes,magic);FileWriteInteger(tapes,version);FileWriteInteger(tapes,count);
   for(int k=0;k<count;k++)
   {
      int id=FileReadInteger(file);P.font=(int)FileReadLong(file);
P.scale=Value((ulong)FileReadLong(file));
P.color_flag=(uchar)FileReadLong(file);
P.mode=(int)FileReadLong(file);
Join_volume_settings.strategy_risk=Value((ulong)FileReadLong(file));
P.trade_risk=Value((ulong)FileReadLong(file));
P.balance_step=(int)FileReadLong(file);
P.cell_x=Value((ulong)FileReadLong(file));
P.cell_y=Value((ulong)FileReadLong(file));
P.cell_font_flag=(uchar)FileReadLong(file);
P.closed_star=(uchar)FileReadLong(file);
P.rows_ready=(uchar)FileReadLong(file);
Join_strategy_totals[0]=Value((ulong)FileReadLong(file));
Join_strategy_totals[1]=Value((ulong)FileReadLong(file));
Join_strategy_totals[2]=Value((ulong)FileReadLong(file));
Join_strategy_totals[3]=Value((ulong)FileReadLong(file));
Join_strategy_totals[4]=Value((ulong)FileReadLong(file));
Join_strategy_totals[5]=Value((ulong)FileReadLong(file));
Join_strategy_totals[6]=Value((ulong)FileReadLong(file));
Join_strategy_totals[7]=Value((ulong)FileReadLong(file));
Join_strategy_average[0]=Value((ulong)FileReadLong(file));
Join_strategy_average[1]=Value((ulong)FileReadLong(file));
Join_strategy_average[2]=Value((ulong)FileReadLong(file));
Join_strategy_average[3]=Value((ulong)FileReadLong(file));
Join_strategy_average[4]=Value((ulong)FileReadLong(file));
Join_strategy_average[5]=Value((ulong)FileReadLong(file));
Join_strategy_average[6]=Value((ulong)FileReadLong(file));
Join_strategy_average[7]=Value((ulong)FileReadLong(file));
Join_volumes[0]=Value((ulong)FileReadLong(file));
Join_volumes[1]=Value((ulong)FileReadLong(file));
Join_volumes[2]=Value((ulong)FileReadLong(file));
Join_volumes[3]=Value((ulong)FileReadLong(file));
Join_volumes[4]=Value((ulong)FileReadLong(file));
Join_volumes[5]=Value((ulong)FileReadLong(file));
Join_volumes[6]=Value((ulong)FileReadLong(file));
Join_volumes[7]=Value((ulong)FileReadLong(file));
Events.nfp=FileReadLong(file);
Events.interest=FileReadLong(file);
Events.cpi=FileReadLong(file);
Join_nfp_settings.enabled=(uchar)FileReadLong(file);
Join_interest_settings.enabled=(uchar)FileReadLong(file);
Join_cpi_settings.enabled=(uchar)FileReadLong(file);
Join_nfp_settings.after_minutes=(int)FileReadLong(file);
Join_interest_settings.after_minutes=(int)FileReadLong(file);
Join_cpi_settings.after_minutes=(int)FileReadLong(file);
Selection.block_time=FileReadLong(file);
Selection.label=ReadText(file);
Index=(uint)FileReadLong(file);
StartLots=Value((ulong)FileReadLong(file));
Calendar.hour=(int)FileReadLong(file);
LastHour=(int)FileReadLong(file);
Show=(uchar)FileReadLong(file);
Tester=(uchar)FileReadLong(file);
HistoryWindow=(uchar)FileReadLong(file);
Magic=(int)FileReadLong(file);
Join_context_inputs.base_magic=(int)FileReadLong(file);
Join_volume_state.effective_balance=Value((ulong)FileReadLong(file));
Join_execution.last_ticket=(ulong)FileReadLong(file);
Join_display.wins=Value((ulong)FileReadLong(file));
Join_display.losses=Value((ulong)FileReadLong(file));
TradeComment=ReadText(file);
Join_inputs.symbol=ReadText(file);
State.buy_first=ReadText(file);
State.buy_second=ReadText(file);
State.sell_first=ReadText(file);
State.sell_second=ReadText(file);
BarTimes[0]=FileReadLong(file);
BarTimes[1]=FileReadLong(file);
BarTimes[2]=FileReadLong(file);
BarTimes[3]=FileReadLong(file);
BarTimes[4]=FileReadLong(file);
BarTimes[5]=FileReadLong(file);
BarTimes[6]=FileReadLong(file);
BarTimes[7]=FileReadLong(file);
PreviousM5=FileReadLong(file);
BalanceCalls=(int)FileReadLong(file);
CachedBalance=Value((ulong)FileReadLong(file));
      InfoReply=FileReadInteger(file);SelectReply=FileReadInteger(file);TotalReply=FileReadInteger(file);DealCount=FileReadInteger(file);if(DealCount<0 || DealCount>32)return 8;
      for(int i=0;i<DealCount;i++)for(int j=0;j<4;j++)Deals[i][j]=(ulong)FileReadLong(file);
      for(int i=0;i<8;i++)Times[i]=FileReadLong(file);EffectCount=FileReadInteger(file);if(EffectCount<0 || EffectCount>32)return 8;
      for(int i=0;i<EffectCount;i++)for(int j=0;j<4;j++)Effects[i][j]=(ulong)FileReadLong(file);
      BankReply=Value((ulong)FileReadLong(file));ObjectReply=FileReadInteger(file);ObjectError=FileReadInteger(file);LogicalError=0;int strategy_mask=FileReadInteger(file);string chart=ReadText(file);uchar zero_flag=0;ZeroMemory(Join_settings);
Join_inputs.symbol="stale working symbol";Join_execution.symbol="stale execution symbol";Join_execution.magic_base=-123456;
Join_volume_state.mode=-77;Join_volume_settings.manual_risk=-88.5;Join_volume_state.balance_step=-99;
ArrayInitialize(Counts,0);Selected=-1;ProbeCalls=0;Join_settings.run_strategy_a=((strategy_mask & 1)!=0);Join_settings.run_strategy_b=((strategy_mask & 2)!=0);Join_settings.run_strategy_c=((strategy_mask & 4)!=0);Join_settings.run_strategy_d=((strategy_mask & 8)!=0);Join_settings.run_strategy_e=((strategy_mask & 16)!=0);Join_settings.run_strategy_f=((strategy_mask & 32)!=0);Join_settings.run_strategy_g=((strategy_mask & 64)!=0);Join_settings.run_strategy_h=((strategy_mask & 128)!=0);string part=folder+"tape-"+IntegerToString(id)+".bin";Tape=FileOpen(part,FILE_WRITE|FILE_BIN);if(Tape==INVALID_HANDLE)return 5;
      ResetLastError();ErrorOverride=-1;Final=false;
      Result=(int)Bot1RunConfiguredTickFlow(chart,zero_flag,P.rows_ready,PreviousM5,BalanceCalls,Join_settings,false,Join_adjustments,Join_inputs,Join_context_inputs,Join_profile_state,Join_context_state,Join_preparation,Join_execution,Join_nfp_settings,Join_nfp,Join_interest_settings,Join_interest,Join_cpi_settings,Join_cpi,Events,Calendar,Join_nfp_history,Join_interest_history,Join_cpi_history,Selection,Join_friday,Join_friday_closed,Join_spread_settings,Join_spread,Join_queue,Join_restore,Join_level_settings,Index,BarTimes,Join_upper,Join_lower,Join_loop_settings,Join_loop_state,Join_volume_settings,Join_volume_state,Join_reset_on_withdrawal,Join_peak_key,Join_time_key,Join_last_check,Join_last_deal_time,Join_suffix,Join_volumes,Show,Tester,P.mode,P.trade_risk,P.balance_step,Join_day_switch_filter,Join_balance_change_percent,CachedBalance,Join_prefix,Join_state,Join_display,false,Join_closed_trades,Join_history_cache,Join_strategy_totals,Join_strategy_average);Result=(Result?1:0)+2*ProbeCalls;
      int error=(int)LogicalError;FileClose(Tape);int section=FileOpen(part,FILE_READ|FILE_BIN);if(section==INVALID_HANDLE)return 6;int size=(int)FileSize(section);uchar raw[];ArrayResize(raw,size);if(size>0)FileReadArray(section,raw);FileClose(section);
      FileWriteInteger(tapes,id);FileWriteInteger(tapes,size);if(size>0)FileWriteArray(tapes,raw);
      FileWriteInteger(output,id);Tape=output;ErrorOverride=error;Final=true;Begin();
   }
   if(FileTell(file)!=FileSize(file))return 9;FileClose(file);FileClose(output);FileClose(tapes);int status=FileOpen(folder+"script-status.bin",FILE_WRITE|FILE_BIN);if(status==INVALID_HANDLE)return 7;FileWriteInteger(status,0);FileWriteInteger(status,count);FileClose(status);return 0;
}
