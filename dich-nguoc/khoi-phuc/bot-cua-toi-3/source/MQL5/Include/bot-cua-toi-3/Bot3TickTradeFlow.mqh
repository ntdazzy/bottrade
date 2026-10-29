#ifndef BOT3_TICK_TRADE_FLOW_MQH
#define BOT3_TICK_TRADE_FLOW_MQH
#include "Bot3ConfiguredTickFlow.mqh"

// Returns the chosen route (true: configured strategies; false: direct evaluation).
bool Bot3RunTickTradeFlow(const string &chart_symbol,const string &additional_symbol,const uchar &virtual_flag,const uchar &rows_ready,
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
   // This fallback is another view of the native chart-symbol field 0x1d6e28.
   prefix.inputs.native_1d6e28=chart_symbol;
   const bool configured=Bot3PrepareTickSymbol(chart_symbol,additional_symbol,inputs.symbol);
   if(configured)
   {
      if(virtual_flag!=0) Bot3DropClosedVirtualStops(state.management.table,state.management.open_tickets);
   Bot3RunSelectedStrategies(strategy_flags,retained_flags,adjustments,inputs,context_inputs,profile_state,context_state,preparation,execution,nfp_settings,nfp,interest_settings,interest,cpi_settings,cpi,events,cached_calendar,nfp_history,interest_history,cpi_history,selection,friday,friday_closed,spread_settings,spread,queue,restore,level_settings,current_index,bar_times,upper,lower,loop_settings,loop_state,volume_settings,volume_state,reset_on_withdrawal,peak_key,time_key,last_check,last_deal_time,suffix,weight_denominator,enabled,volumes,panel_show,panel_tester,panel_manual_lots,day_switch_filter,balance_change_percent,previous_balance,prefix,state,display,hour_changed,closed_trades,history_cache,strategy_totals,strategy_average);
   }
   else
   {
      // Native 0x19d03 calls evaluator(0,0), without preparation or history statistics.
      execution.symbol=inputs.symbol;
      prefix.caller_flag=0;
      Bot3EvaluateWithDisplay(nfp_settings,nfp,interest_settings,interest,cpi_settings,cpi,events,
         cached_calendar,nfp_history,interest_history,cpi_history,execution,selection,friday,friday_closed,
         spread_settings,preparation.unit,spread,queue,restore,preparation.native_6d520,preparation.native_6d550,
         level_settings,0,current_index,bar_times,upper,lower,loop_settings,loop_state,volume_settings,volume_state,
         reset_on_withdrawal,peak_key,time_key,last_check,last_deal_time,suffix,weight_denominator,enabled,volumes,
         panel_show,panel_tester,panel_manual_lots,day_switch_filter,balance_change_percent,previous_balance,
         prefix,state,display);
      preparation.tick=execution.tick;
      preparation.stop_min_price=execution.threshold_a;
      preparation.freeze_min_price=execution.gap;
      preparation.stop_distance=restore.sl_distance;
      preparation.target_distance=restore.tp_distance;
      preparation.calendar=cached_calendar;
      preparation.native_6d50c=friday.hour;
      preparation.native_6d618=balance_change_percent;
      preparation.spread=spread;
      preparation.strategy_index=current_index;
      preparation.expiration=(long)restore.expiration_base;
      preparation.native_6d630=(int)volume_state.mode;
      preparation.native_6d640=volume_state.balance_step;
      inputs.symbol=execution.symbol;
      inputs.virtual_expiration=restore.virtual_expiration;
      context_state.magic=execution.strategy_magic;
      context_state.order_comment=restore.comment;
      context_state.converted_value=volume_state.strategy_loss;
   }
   Bot3FinishDispatchFields(panel_show,panel_tester,context_inputs.base_magic,inputs.symbol,
      volume_state.effective_balance,volume_settings.frequency,volume_state.mode,panel_manual_lots,
      volume_settings.max_total_dd,volume_settings.strategy_risk,rows_ready,strategy_totals,strategy_average,
      volumes,events,nfp_settings.enabled,nfp_settings.after_minutes,interest_settings.enabled,
      interest_settings.after_minutes,cpi_settings.enabled,cpi_settings.after_minutes,selection,
      execution.last_ticket,display.wins,display.losses,previous_m5,balance_calls,previous_balance);
   return configured;
}
#endif
