#ifndef BOT1_TICK_TRADE_FLOW_MQH
#define BOT1_TICK_TRADE_FLOW_MQH
#include "Bot1ConfiguredTickFlow.mqh"

// Return value names the completed route, not whether a trade was accepted.
bool Bot1RunTickTradeFlow(const string &chart_symbol,const uchar &virtual_flag,const uchar &rows_ready,long &previous_m5,int &balance_calls,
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
                                            const bool hour_changed,int &closed_trades[],
                                            Bot1StrategyHistoryCache &history_cache,
                                            double &strategy_totals[],double &strategy_average[])
{
   prefix.inputs.native_6a428=chart_symbol;
   const bool configured=Bot1RunConfiguredTick(
      chart_symbol,virtual_flag,state.management.open_tickets,settings,use_hl,adjustments,
      inputs,context_inputs,profile_state,context_state,preparation,execution,
      nfp_settings,nfp,interest_settings,interest,cpi_settings,cpi,
      events,cached_calendar,nfp_history,interest_history,cpi_history,selection,
      friday,friday_closed,spread_settings,spread,queue,restore,
      level_settings,current_index,bar_times,upper,lower,loop_settings,
      loop_state,volume_settings,volume_state,reset_on_withdrawal,peak_key,time_key,
      last_check,last_deal_time,suffix,volumes,panel_show,panel_tester,
      panel_mode,panel_trade_risk,panel_balance_step,day_switch_filter,balance_change_percent,previous_balance,
      prefix,state,display,hour_changed,closed_trades,history_cache,
      strategy_totals,strategy_average);
   if(!configured)
   {
      // Native 0x12004 calls evaluator(0), without preparing a strategy.
      execution.symbol=inputs.symbol;
      Bot1EvaluateWithDisplay(nfp_settings,nfp,interest_settings,interest,cpi_settings,cpi,events,cached_calendar,nfp_history,interest_history,cpi_history,execution,selection,friday,friday_closed,spread_settings,preparation.unit,spread,queue,restore,preparation.native_62428,preparation.native_62458,level_settings,0,current_index,bar_times,upper,lower,loop_settings,loop_state,volume_settings,volume_state,reset_on_withdrawal,peak_key,time_key,last_check,last_deal_time,suffix,volumes,panel_show,panel_tester,panel_mode,panel_trade_risk,panel_balance_step,day_switch_filter,balance_change_percent,previous_balance,prefix,state,display);
      preparation.tick=execution.tick;
      preparation.stop_min_price=execution.threshold_a;
      preparation.freeze_min_price=execution.gap;
      preparation.stop_distance=restore.sl_distance;
      preparation.target_distance=restore.tp_distance;
      preparation.calendar=cached_calendar;
      preparation.native_62414=friday.hour;
      preparation.native_62490=prefix.tick_management;
      preparation.native_62528=balance_change_percent;
      preparation.spread=spread;
      preparation.strategy_index=current_index;
      preparation.expiration=(long)restore.expiration_base;
      preparation.native_62540=(int)volume_state.mode;
      preparation.native_62550=volume_state.balance_step;
      inputs.symbol=execution.symbol;
      inputs.virtual_expiration=restore.virtual_expiration;
      context_state.magic=execution.strategy_magic;
      context_state.order_comment=restore.comment;
      context_state.converted_value=volume_state.strategy_loss;
   }
   Bot1FinishDispatchFields(panel_show,panel_tester,context_inputs.base_magic,inputs.symbol,
      volume_state.effective_balance,panel_mode,panel_trade_risk,volume_settings.strategy_risk,
      panel_balance_step,rows_ready,strategy_totals,strategy_average,volumes,events,
      nfp_settings.enabled,nfp_settings.after_minutes,interest_settings.enabled,interest_settings.after_minutes,
      cpi_settings.enabled,cpi_settings.after_minutes,selection,execution.last_ticket,display.wins,display.losses,
      previous_m5,balance_calls,previous_balance);
   return configured;
}
#endif
