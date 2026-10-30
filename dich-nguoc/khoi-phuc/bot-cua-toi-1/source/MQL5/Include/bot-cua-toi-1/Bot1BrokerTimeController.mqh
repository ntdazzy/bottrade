#ifndef BOT1_BROKER_TIME_CONTROLLER_MQH
#define BOT1_BROKER_TIME_CONTROLLER_MQH
#include "Bot1AmericanDST.mqh"
#include "Bot1BrokerTimeOffset.mqh"

struct Bot1BrokerTimeInputs
{
   uchar automatic;
   int winter_offset;
   int summer_offset;
};

struct Bot1BrokerTimeState
{
   uchar native_69f60;
   uchar native_69f61;
   uchar native_69f62;
   int native_69f64;
   int native_69f68;
   long utc_reference;
};

void Bot1RefreshBrokerTime(const string label,Bot1BrokerTimeState &state)
{
   state.native_69f68=Bot1DetectBrokerTimeOffset();
   if(state.native_69f68==999)
   {
      Print("GMT_Offset wrongly detected.  Trying againg!");
      Sleep(2000);
      state.native_69f68=Bot1DetectBrokerTimeOffset();
      if(state.native_69f68==999)
         Print("GMT_Offset still wrong.  Using VPS time for GMT detection!");
   }
   state.native_69f62=1;
   Print(label);
}

void Bot1UpdateBrokerTime(const Bot1BrokerTimeInputs &inputs,Bot1BrokerTimeState &state)
{
   const bool summer=Bot1AmericanDST();
   const uchar cached_auto=inputs.automatic;
   state.native_69f64=summer ? inputs.summer_offset : inputs.winter_offset;
   bool refreshed=false;
   const bool need_us=(summer ? ((state.native_69f60&state.native_69f62&1)==0) : (((~state.native_69f62|state.native_69f60)&1)!=0)) && cached_auto!=0;
   if(need_us)
   {
      state.native_69f60=summer ? 1 : 0;
      state.native_69f61=summer ? 1 : 0;
      Bot1RefreshBrokerTime(summer ? "DST_US on" : "DST_US off",state);
      refreshed=true;
   }

   MqlDateTime current,start_date,end_date;
   TimeToStruct(TimeCurrent(),current);
   const int year=current.year;
   string text=(string)year+".03.31 01:00";
   const datetime start=StringToTime(text);
   text=(string)year+".10.31 02:00";
   const datetime end=StringToTime(text);
   TimeToStruct(start,start_date);
   TimeToStruct(end,end_date);
   TimeToStruct(TimeCurrent(),current);
   int today=current.day_of_year;
   TimeToStruct(start-(datetime)(int)(start_date.day_of_week*86400),current);
   bool european=false;
   if(current.day_of_year<today)
   {
      TimeToStruct(TimeCurrent(),current);
      today=current.day_of_year;
      TimeToStruct(end-(datetime)(int)(end_date.day_of_week*86400),current);
      european=today<current.day_of_year;
   }

   if(!refreshed && cached_auto!=0 && (european ? ((state.native_69f61&state.native_69f62&1)==0) : ((~state.native_69f61&state.native_69f62&1)==0)))
   {
      state.native_69f61=european ? 1 : 0;
      Bot1RefreshBrokerTime(european ? "DST_EU on" : "DST_EU off",state);
   }

   if(cached_auto==0)
   {
      const int seconds=(int)(state.native_69f64*3600);
      state.utc_reference=(long)TimeCurrent()-(long)seconds;
   }
   else if(MQLInfoInteger(MQL_TESTER)==1)
   {
      const int seconds=(int)(state.native_69f64*3600);
      state.utc_reference=(long)TimeCurrent()-(long)seconds;
   }
   else if(state.native_69f68!=999)
      state.utc_reference=(long)TimeCurrent()-((long)state.native_69f68*3600);
   else
      state.utc_reference=TimeGMT();
}

#endif
