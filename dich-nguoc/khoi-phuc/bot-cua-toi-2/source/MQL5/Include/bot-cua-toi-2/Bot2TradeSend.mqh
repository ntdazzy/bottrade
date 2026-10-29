// Native 0x950, including all message branches. Terminal send APIs are real here.
#ifndef BOT2_TRADE_SEND_MQH
#define BOT2_TRADE_SEND_MQH
#include "Bot2TradeMessages.mqh"
struct Bot2TradeSendOptions
{
   uchar async_mode;
   int log_level;
   int margin_mode;
};
bool Bot2SendTrade(const Bot2TradeSendOptions &options,const MqlTradeRequest &request,MqlTradeResult &result)
{
   bool accepted=options.async_mode!=0 ? OrderSendAsync(request,result) : OrderSend(request,result);
   if((accepted && options.log_level>1) || (!accepted && options.log_level>0))
   {
      string result_text=Bot2FormatTradeResult(request,result);
      string request_text=Bot2FormatTradeRequest(request,options.margin_mode);
      PrintFormat("CTrade::OrderSend: %s [%s]",request_text,result_text);
   }
   return accepted;
}
#endif
