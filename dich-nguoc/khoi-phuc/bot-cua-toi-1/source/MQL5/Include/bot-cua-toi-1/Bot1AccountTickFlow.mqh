#ifndef BOT1_ACCOUNT_TICK_FLOW_MQH
#define BOT1_ACCOUNT_TICK_FLOW_MQH
#include "Bot1AccountPrefix.mqh"
#include "Bot1TimedTickFlow.mqh"

int Bot1RunAccountTickTradeFlow(const uint candle_mode,const Bot1BrokerTimeInputs &clock_inputs,Bot1BrokerTimeState &clock_state,const double &daily_percent,Bot1DailyLossState &daily_state,const string &chart_symbol,const uchar &virtual_flag,const uchar &rows_ready,long &previous_m5,int &balance_calls,
                           const Bot1StrategySelectionInput &settings,const bool use_hl,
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
                                            Bot1NewsSelection &selection,Bot1FridaySettings &friday,uchar &friday_closed,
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
                                            const uchar &day_switch_filter,double &balance_change_percent,
                                            double &previous_balance,Bot1EvaluationPrefixSettings &prefix,
                                            Bot1EvaluationPrefixState &state,Bot1DisplayState &display,
                                            long &previous_hour,int &closed_trades[],
                                            Bot1StrategyHistoryCache &history_cache,
                                            double &strategy_totals[],double &strategy_average[])
{
   Bot1RefreshAccountPrefix(volume_settings,volume_state,reset_on_withdrawal,peak_key,time_key,last_check,last_deal_time,candle_mode,prefix.management.candle_enabled[0],prefix.management.candle_enabled[1]);
   return Bot1RunTimedTickTradeFlow(clock_inputs,clock_state,daily_percent,daily_state,chart_symbol,virtual_flag,rows_ready,previous_m5,balance_calls,settings,use_hl,adjustments,inputs,context_inputs,profile_state,context_state,preparation,execution,nfp_settings,nfp,interest_settings,interest,cpi_settings,cpi,events,cached_calendar,nfp_history,interest_history,cpi_history,selection,friday,friday_closed,spread_settings,spread,queue,restore,level_settings,current_index,bar_times,upper,lower,loop_settings,loop_state,volume_settings,volume_state,reset_on_withdrawal,peak_key,time_key,last_check,last_deal_time,suffix,volumes,panel_show,panel_tester,panel_mode,panel_trade_risk,panel_balance_step,day_switch_filter,balance_change_percent,previous_balance,prefix,state,display,previous_hour,closed_trades,history_cache,strategy_totals,strategy_average);
}
#endif
