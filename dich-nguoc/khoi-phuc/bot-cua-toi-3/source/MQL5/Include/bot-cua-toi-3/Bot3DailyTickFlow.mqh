#ifndef BOT3_DAILY_TICK_FLOW_MQH
#define BOT3_DAILY_TICK_FLOW_MQH
#include "Bot3DailyLossGuard.mqh"
#include "Bot3HourlyTickFlow.mqh"

// -1: daily limit blocked; 0: direct route; 1: configured route.
int Bot3RunDailyTickTradeFlow(const double &daily_percent,Bot3DailyLossState &daily_state,const string &chart_symbol,const string &additional_symbol,const uchar &virtual_flag,const uchar &rows_ready,
                              long &previous_m5,int &balance_calls,const uchar &strategy_flags[],uchar &retained_flags[],
                                            const Bot3ProfileAdjustments &adjustments,
                                            Bot3PreparationInputs &inputs,
                                            const Bot3StrategyContextInputs &context_inputs,
                                            Bot3ProfileRuntimeState &profile_state,
                                            Bot3StrategyContextState &context_state,
                                            Bot3PreparationState &preparation,
                                            Bot3NfpExecution &execution,
                                            const Bot3NfpFilterSettings &nfp_settings,Bot3NfpFilterState &nfp,
                                            const Bot3ReleaseFilterSettings &interest_settings,Bot3ReleaseFilterState &interest,
                                            const Bot3ReleaseFilterSettings &cpi_settings,Bot3ReleaseFilterState &cpi,
                                            Bot3NewsEvents &events,MqlDateTime &cached_calendar,
                                            const long &nfp_history[],const long &interest_history[],const long &cpi_history[],
                                            Bot3NewsSelection &selection,Bot3FridaySettings &friday,uchar &friday_closed,
                                            Bot3SpreadSettings &spread_settings,double &spread,
                                            Bot3PendingQueue &queue,Bot3PendingRestoreSettings &restore,
                                            Bot3LevelCacheSettings &level_settings,
                                            uint &current_index,long &bar_times[],double &upper[],double &lower[],
                                            Bot3EntryLoopSettings &loop_settings,Bot3EntryLoopState &loop_state,
                                            Bot3VolumeSettings &volume_settings,Bot3VolumeState &volume_state,
                                            const bool reset_on_withdrawal,const string &peak_key,const string &time_key,
                                            long &last_check,long &last_deal_time,const string &suffix,
                                            const double &weight_denominator,const uchar &enabled[],double &volumes[],
                                            const uchar &panel_show,const uchar &panel_tester,const double &panel_manual_lots,
                                            const uchar &day_switch_filter,double &balance_change_percent,
                                            double &previous_balance,Bot3EvaluationPrefixSettings &prefix,
                                            Bot3EvaluationPrefixState &state,Bot3DisplayState &display,
                                            long &previous_hour,int &closed_trades[],
                                            Bot3StrategyHistoryCache &history_cache,
                                            double &strategy_totals[],double &strategy_average[])
{
   execution.symbol=inputs.symbol;
   const bool blocked=Bot3ProcessDailyLoss(daily_percent,daily_state,execution);
   inputs.symbol=execution.symbol;
   if(blocked) return -1;
   return Bot3RunHourlyTickTradeFlow(chart_symbol,additional_symbol,virtual_flag,rows_ready,previous_m5,balance_calls,strategy_flags,retained_flags,adjustments,inputs,context_inputs,profile_state,context_state,preparation,execution,nfp_settings,nfp,interest_settings,interest,cpi_settings,cpi,events,cached_calendar,nfp_history,interest_history,cpi_history,selection,friday,friday_closed,spread_settings,spread,queue,restore,level_settings,current_index,bar_times,upper,lower,loop_settings,loop_state,volume_settings,volume_state,reset_on_withdrawal,peak_key,time_key,last_check,last_deal_time,suffix,weight_denominator,enabled,volumes,panel_show,panel_tester,panel_manual_lots,day_switch_filter,balance_change_percent,previous_balance,prefix,state,display,previous_hour,closed_trades,history_cache,strategy_totals,strategy_average) ? 1 : 0;
}
#endif
