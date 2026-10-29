#property strict
input string CheckRun="";

int account_calls=0,orders_calls=0;
long account_limit=0;
int orders_total=0;
uint account_error=0,orders_error=0;
bool api_error=false;
ulong call_hash=0;

void Trace(const ulong api,const ulong value,const ulong error)
{
   ulong words[3];words[0]=api;words[1]=value;words[2]=error;
   for(int n=0;n<3;n++) for(int b=0;b<8;b++)
   { call_hash^=(words[n]>>(8*b))&255;call_hash*=(ulong)0x100000001b3; }
}

long MockAccountInfoInteger(const ENUM_ACCOUNT_INFO_INTEGER property)
{
   if(property!=ACCOUNT_LIMIT_ORDERS) api_error=true;
   account_calls++;
   Trace(1,(ulong)account_limit,(ulong)account_error);
   if(account_error>=65536) SetUserError((ushort)(account_error-65536));
   return account_limit;
}

int MockOrdersTotal()
{
   orders_calls++;
   Trace(2,(ulong)(long)orders_total,(ulong)orders_error);
   if(orders_error>=65536) SetUserError((ushort)(orders_error-65536));
   return orders_total;
}

#define AccountInfoInteger MockAccountInfoInteger
#define OrdersTotal MockOrdersTotal
#include "../../Include/bot-cua-toi-2/Bot2OrderLimit.mqh"

int OnStart()
{
   if(CheckRun=="") return 1;
   string folder="bot2-order-limit\\"+CheckRun+"\\";
   int source=FileOpen(folder+"cases.bin",FILE_READ|FILE_BIN);
   if(source==INVALID_HANDLE) return 1;
   int magic=FileReadInteger(source),version=FileReadInteger(source),count=FileReadInteger(source);
   if(magic!=0x4f4c5432 || version!=2 || count<1 || FileSize(source)!=(ulong)12+(ulong)count*28)
   { FileClose(source);return 1; }
   int output=FileOpen(folder+"mql5-results.bin",FILE_WRITE|FILE_BIN);
   if(output==INVALID_HANDLE) { FileClose(source);return 1; }
   FileWriteInteger(output,magic);FileWriteInteger(output,version);FileWriteInteger(output,count);
   for(int i=0;i<count;i++)
   {
      int id=FileReadInteger(source);account_limit=FileReadLong(source);orders_total=FileReadInteger(source);
      uint initial_error=(uint)FileReadInteger(source);account_error=(uint)FileReadInteger(source);orders_error=(uint)FileReadInteger(source);
      account_calls=orders_calls=0;call_hash=(ulong)0xcbf29ce484222325;api_error=false;ResetLastError();
      if(initial_error>=65536) SetUserError((ushort)(initial_error-65536));
      bool accepted=Bot2OrderLimitAvailable();uint last_error=(uint)GetLastError();
      FileWriteInteger(output,id);FileWriteInteger(output,api_error ? -2 : (int)accepted);
      FileWriteInteger(output,account_calls);FileWriteInteger(output,orders_calls);FileWriteLong(output,(long)call_hash);FileWriteInteger(output,(int)last_error);
   }
   bool exact=FileTell(source)==FileSize(source);
   FileClose(source);FileClose(output);return exact ? 0 : 1;
}
