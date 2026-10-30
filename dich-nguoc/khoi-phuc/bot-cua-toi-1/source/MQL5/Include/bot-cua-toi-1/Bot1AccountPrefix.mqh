#ifndef BOT1_ACCOUNT_PREFIX_MQH
#define BOT1_ACCOUNT_PREFIX_MQH
#include "Bot1Volume.mqh"
#include "Bot1VolumeWithdrawal.mqh"

// Native 0x11176..0x1128e; volume calculation and its zero floor occur later.
void Bot1RefreshAccountPrefix(const Bot1VolumeSettings &settings,Bot1VolumeState &state,
                             const bool reset_on_withdrawal,const string &peak_key,
                             const string &time_key,long &last_check,long &last_deal_time,
                             const uint candle_mode,uchar &first_candle,uchar &second_candle)
{
   state.effective_balance=AccountInfoDouble(ACCOUNT_BALANCE);
   if(settings.use_equity) state.effective_balance=AccountInfoDouble(ACCOUNT_EQUITY);
   Bot1VolumeWithdrawals(reset_on_withdrawal,state.effective_balance,peak_key,time_key,
                         last_check,last_deal_time,state.highest_balance);
   if(settings.only_up && state.highest_balance>state.effective_balance)
      state.effective_balance=state.highest_balance;
   else if(state.highest_balance<state.effective_balance)
   {
      state.highest_balance=state.effective_balance;
      GlobalVariableSet(peak_key,state.effective_balance);
   }
   if(settings.manual_balance>0.0) state.effective_balance=settings.manual_balance;
   if(candle_mode<=3)
   {
      first_candle=(uchar)(candle_mode&1);
      second_candle=(uchar)((0x0c>>(candle_mode&15))&1);
   }
}
#endif
