#ifndef BOT1_BROKER_TIME_OFFSET_MQH
#define BOT1_BROKER_TIME_OFFSET_MQH

int Bot1DetectBrokerTimeOffset()
{
   char data[];
   char result[];
   string headers;
   string response;
   ResetLastError();
   const int request_result=WebRequest("GET","https://www.worldtimeserver.com/time-zones/utc/",NULL,NULL,10000,data,0,result,headers);
   if(request_result==-1)
   {
      Print("Error when reading GMT URL. Error code  =",GetLastError());
      MessageBox("Add the address 'https://www.worldtimeserver.com/' in the list of allowed URLs on tab 'Expert Advisors'","Error",64);
      response="999";
   }
   else
      response=CharArrayToString(result,0,-1,0);

   if(response=="999") return 999;
   const string marker="\"serverTimeStamp\" value=";
   const long stamp=StringToInteger(StringSubstr(response,StringFind(response,marker)+25,10));
   Print("GMT time = ",(datetime)stamp);
   Print("Broker time = ",TimeCurrent());
   MqlDateTime date;
   date.hour=0; // Native 0x17e90 clears the reused frame slot before conversion.
   TimeToStruct(TimeCurrent(),date);
   const int current_hour=date.hour;
   TimeToStruct((datetime)stamp,date);
   const int server_hour=date.hour;
   int delta=(int)(current_hour-server_hour);
   if(delta<-12) delta+=24;
   if(delta>12) delta-=24;
   Print("GMT_Offset detected: "+(string)delta);
   if(delta<-12 || delta>12)
   {
      Print("Error in detecting GMT offset with URL");
      return 999;
   }
   if(stamp<(long)(TimeCurrent()-86400))
   {
      Print("Error in detecting GMT time with URL");
      return 999;
   }
   return delta;
}

#endif
