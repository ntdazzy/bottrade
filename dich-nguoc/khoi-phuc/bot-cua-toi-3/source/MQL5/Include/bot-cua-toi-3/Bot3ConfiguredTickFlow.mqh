#ifndef BOT3_CONFIGURED_TICK_FLOW_MQH
#define BOT3_CONFIGURED_TICK_FLOW_MQH
#include "Bot3StrategyDispatcher.mqh"
#include "Bot3DispatchTail.mqh"

// Native symbol searches at 0x19550, assignment at 0x1a64f/0x19cdf.
bool Bot3PrepareTickSymbol(const string &chart_symbol,const string &additional_symbol,string &working_symbol)
{
   const int first=StringFind(chart_symbol,"XAUUSD");
   bool configured=false;
   if(chart_symbol!=NULL)
      configured=first>=0 || StringFind(chart_symbol,"xauusd")>=0 ||
         StringFind(chart_symbol,"GOLD")>=0 || StringFind(chart_symbol,"gold")>=0 ||
         StringFind(chart_symbol,"Gold")>=0 || StringFind(chart_symbol,"XAU")>=0 ||
         StringFind(chart_symbol,"xau")>=0 || StringFind(chart_symbol,additional_symbol)>=0 ||
         StringFind(chart_symbol,"XAG")>=0 ||
         StringFind(chart_symbol,"xag")>=0 || StringFind(chart_symbol,"GC")>=0 ||
         StringFind(chart_symbol,"gc")>=0;
   working_symbol=chart_symbol;
   return configured;
}

// False leaves the direct evaluator branch to the caller; that path is separate.
bool Bot3RunConfiguredTickFlow(const string &chart_symbol,const string &additional_symbol,const uchar &virtual_flag,const uchar &rows_ready,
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
                                            const bool hour_changed,int &closed_trades[],
                                            Bot3StrategyHistoryCache &history_cache,
                                            double &strategy_totals[],double &strategy_average[])
{
   if(!Bot3PrepareTickSymbol(chart_symbol,additional_symbol,inputs.symbol)) return false;
   if(virtual_flag!=0) Bot3DropClosedVirtualStops(state.management.table,state.management.open_tickets);
   Bot3RunSelectedStrategies(strategy_flags,retained_flags,adjustments,inputs,context_inputs,profile_state,context_state,preparation,execution,nfp_settings,nfp,interest_settings,interest,cpi_settings,cpi,events,cached_calendar,nfp_history,interest_history,cpi_history,selection,friday,friday_closed,spread_settings,spread,queue,restore,level_settings,current_index,bar_times,upper,lower,loop_settings,loop_state,volume_settings,volume_state,reset_on_withdrawal,peak_key,time_key,last_check,last_deal_time,suffix,weight_denominator,enabled,volumes,panel_show,panel_tester,panel_manual_lots,day_switch_filter,balance_change_percent,previous_balance,prefix,state,display,hour_changed,closed_trades,history_cache,strategy_totals,strategy_average);
   Bot3FinishDispatchFields(panel_show,panel_tester,context_inputs.base_magic,inputs.symbol,
      volume_state.effective_balance,volume_settings.frequency,volume_state.mode,panel_manual_lots,
      volume_settings.max_total_dd,volume_settings.strategy_risk,rows_ready,strategy_totals,strategy_average,
      volumes,events,nfp_settings.enabled,nfp_settings.after_minutes,interest_settings.enabled,
      interest_settings.after_minutes,cpi_settings.enabled,cpi_settings.after_minutes,selection,
      execution.last_ticket,display.wins,display.losses,previous_m5,balance_calls,previous_balance);
   return true;
}
#endif
