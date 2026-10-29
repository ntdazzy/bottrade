// Order-limit gate from native bot2 RVA 0x3d640.
#ifndef BOT2_ORDER_LIMIT_MQH
#define BOT2_ORDER_LIMIT_MQH

bool Bot2OrderLimitAvailable()
{
   int limit=(int)AccountInfoInteger(ACCOUNT_LIMIT_ORDERS);
   if(limit!=0)
      return OrdersTotal()<limit;
   return true;
}

#endif
