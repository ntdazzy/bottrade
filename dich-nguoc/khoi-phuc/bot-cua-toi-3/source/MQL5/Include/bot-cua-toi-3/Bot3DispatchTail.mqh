#ifndef BOT3_DISPATCH_TAIL_MQH
#define BOT3_DISPATCH_TAIL_MQH
#include "Bot3OpenStatusPanel.mqh"
#include "Bot3ClosedStatusPanel.mqh"
#include "Bot3PriceLevels.mqh"

void Bot3SetPanelCellText(const int index,const string &text)
{
   string name="info_ea"+IntegerToString((long)index,0,32);
   ObjectSetString(0,name,(ENUM_OBJECT_PROPERTY_STRING)6,text);
}

// Native 0x1f501..0x1fb78. These references share the strategy loop's storage.
void Bot3FinishDispatchFields(const uchar &show,const uchar &show_tester,const int &seed,
                              const string &symbol,const double &balance,const int &frequency,
                              const uint &mode,const double &manual_lots,const double &allowed_dd,
                              const double &strategy_risk,const uchar &rows_ready,
                              const double &closed[],const double &per_trade[],const double &lots[],
                              const Bot3NewsEvents &events,const uchar &nfp_enabled,const int &nfp_after,
                              const uchar &interest_enabled,const int &interest_after,
                              const uchar &cpi_enabled,const int &cpi_after,Bot3NewsSelection &selection,
                              ulong &last_ticket,double &wins,double &losses,
                              long &previous_m5,int &balance_calls,double &cached_balance)
{
   Bot3UpdateOpenStatusPanelFields(show,show_tester,seed,symbol,balance,frequency,mode,manual_lots,
      allowed_dd,strategy_risk,events,nfp_enabled,nfp_after,interest_enabled,interest_after,
      cpi_enabled,cpi_after,selection,last_ticket);
   const long observed=(long)iTime(NULL,PERIOD_M5,1);
   if(observed!=previous_m5)
   {
      previous_m5=(long)iTime(NULL,PERIOD_M5,1);
      if(show!=0 && (MQLInfoInteger((ENUM_MQL_INFO_INTEGER)6)!=1 || show_tester!=0))
      {
         int cell=(int)rows_ready*4;
         for(int row=0;row<9;row++,cell+=4)
         {
            string text="Strategy "+IntegerToString((long)(row+1),0,32);
            Bot3SetPanelCellText(cell,text);
            text=DoubleToString(Bot3RoundPrice(closed[row],2),2);
            Bot3SetPanelCellText(cell+1,text);
            text=DoubleToString(Bot3RoundPrice(per_trade[row],2),2);
            Bot3SetPanelCellText(cell+2,text);
            text=DoubleToString(Bot3RoundPrice(lots[row],2),2);
            Bot3SetPanelCellText(cell+3,text);
         }
      }
      Bot3UpdateClosedStatusPanel(show,show_tester,seed,symbol,wins,losses);
   }
   balance_calls=(int)((uint)balance_calls+1);
   if(balance_calls>=2)
   {
      double observed_balance=AccountInfoDouble(ACCOUNT_BALANCE);
      balance_calls=0;
      cached_balance=observed_balance;
   }
}
#endif
