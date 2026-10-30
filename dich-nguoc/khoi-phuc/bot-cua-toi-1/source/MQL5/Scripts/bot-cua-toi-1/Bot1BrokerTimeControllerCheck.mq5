#property strict

input string CheckRun="";
int TesterReply,AgainCode,HttpIndex;long GmtReply;
void WriteClockState(const int handle);
union ControllerBits { double value;ulong bits; };
long ControllerWord(const double value) { ControllerBits n;n.value=value;return (long)n.bits; }

const int MAGIC=0x54434c31;
int SourceFile,FixtureFile,ResultFile;
int CaseId,HttpCode,HttpError,DateMode,Hour0,Hour1,InitialError;
long NowValues[3];int NowIndex,TimeStructCalls,ApiCount,Fault;
char Body[];int BodyLength;

void WriteText(const string value)
{
   if(value==NULL){FileWriteInteger(FixtureFile,-1);return;}
   const int n=StringLen(value);FileWriteInteger(FixtureFile,n);if(n>0)FileWriteString(FixtureFile,value,n);
}
void BeginApi(const int api,const uint before)
{
   FileWriteInteger(FixtureFile,CaseId);FileWriteInteger(FixtureFile,api);FileWriteInteger(FixtureFile,(int)before);WriteClockState(FixtureFile);
}
void EndApi(const int api,const uint before,const uint after,const long a=0,const long b=0,const long c=0,const long d=0,
           const string t0=NULL,const string t1=NULL,const string t2=NULL,const string t3=NULL,const string t4=NULL)
{
   FileWriteLong(FixtureFile,a);FileWriteLong(FixtureFile,b);FileWriteLong(FixtureFile,c);FileWriteLong(FixtureFile,d);
   FileWriteInteger(FixtureFile,(int)after);WriteText(t0);WriteText(t1);WriteText(t2);WriteText(t3);WriteText(t4);
   FileWriteInteger(FixtureFile,0);ApiCount++;
}
void EndDateApi(const uint after,const long a,const long b,const long c,const long d,const MqlDateTime &date)
{
   FileWriteLong(FixtureFile,a);FileWriteLong(FixtureFile,b);FileWriteLong(FixtureFile,c);FileWriteLong(FixtureFile,d);
   FileWriteInteger(FixtureFile,(int)after);for(int i=0;i<5;i++)WriteText(NULL);FileWriteInteger(FixtureFile,32);
   FileWriteInteger(FixtureFile,date.year);FileWriteInteger(FixtureFile,date.mon);FileWriteInteger(FixtureFile,date.day);FileWriteInteger(FixtureFile,date.hour);
   FileWriteInteger(FixtureFile,date.min);FileWriteInteger(FixtureFile,date.sec);FileWriteInteger(FixtureFile,date.day_of_week);FileWriteInteger(FixtureFile,date.day_of_year);ApiCount++;
}

int MockWebRequest(const string method,const string url,const string cookie,const string referer,const int timeout,
                  const char &data[],const int data_size,char &result[],string &result_headers)
{
   const uint before=(uint)GetLastError();const int reply=HttpIndex++==0?HttpCode:AgainCode;BeginApi(1,before);ArrayResize(result,BodyLength);for(int i=0;i<BodyLength;i++)result[i]=Body[i];result_headers="test headers";
   if(HttpError>=65536)SetUserError((ushort)(HttpError-65536));const uint after=(uint)GetLastError();
   EndApi(1,before,after,timeout,data_size,reply,ArraySize(data),method,url,cookie,referer,result_headers);return reply;
}
string MockCharArrayToString(const char &array[],const int start,const int count,const uint codepage)
{
   const uint before=(uint)GetLastError();string value=CharArrayToString(array,start,count,codepage);const uint after=(uint)GetLastError();
   BeginApi(2,before);EndApi(2,before,after,start,count,codepage,ArraySize(array),value);return value;
}
long MockStringToInteger(const string value)
{
   const uint before=(uint)GetLastError();long result=StringToInteger(value);const uint after=(uint)GetLastError();
   BeginApi(3,before);EndApi(3,before,after,result,0,0,0,value);return result;
}
datetime MockTimeCurrent()
{
   const uint before=(uint)GetLastError();const int index=NowIndex++;const long value=NowValues[index<3?index:2];const uint after=(uint)GetLastError();
   BeginApi(4,before);EndApi(4,before,after,index,value);return (datetime)value;
}
bool MockTimeToStruct(const datetime value,MqlDateTime &date)
{
   const uint before=(uint)GetLastError();const int call=TimeStructCalls++;bool ok=true;
   if(DateMode==0)ok=TimeToStruct(value,date);
   else if(DateMode==1){ZeroMemory(date);date.hour=call==0?Hour0:Hour1;}
   else if(DateMode==2){if(call==0)ok=TimeToStruct(value,date);else ok=false;}
   else if(DateMode==3){if(call==0)ok=false;else ok=TimeToStruct(value,date);}
   else if(DateMode==4)ok=false;
   else Fault=2;
   const uint after=(uint)GetLastError();BeginApi(5,before);EndDateApi(after,value,ok,call,DateMode,date);return ok;
}
void MockPrint(const string value)
{
   const uint before=(uint)GetLastError();BeginApi(6,before);const uint after=(uint)GetLastError();EndApi(6,before,after,0,0,0,0,value);
}
void MockPrint(const string label,const int value)
{
   const uint before=(uint)GetLastError();BeginApi(7,before);const uint after=(uint)GetLastError();EndApi(7,before,after,value,0,0,0,label);
}
void MockPrint(const string label,const datetime value)
{
   const uint before=(uint)GetLastError();BeginApi(8,before);const uint after=(uint)GetLastError();EndApi(8,before,after,value,0,0,0,label);
}
int MockMessageBox(const string text,const string caption,const int flags)
{
   const uint before=(uint)GetLastError();BeginApi(9,before);const uint after=(uint)GetLastError();EndApi(9,before,after,flags,1,0,0,text,caption);return 1;
}

datetime ControllerParse(const string value)
{ uint before=(uint)GetLastError();datetime answer=StringToTime(value);uint after=(uint)GetLastError();BeginApi(10,before);EndApi(10,before,after,(long)answer,0,0,0,value);return answer; }
datetime ControllerGMT()
{ uint before=(uint)GetLastError();BeginApi(11,before);EndApi(11,before,before,GmtReply);return (datetime)GmtReply; }
int ControllerInfo(const ENUM_MQL_INFO_INTEGER property)
{ uint before=(uint)GetLastError();BeginApi(12,before);EndApi(12,before,before,(long)property,TesterReply);return TesterReply; }
void ControllerSleep(const int milliseconds)
{ uint before=(uint)GetLastError();BeginApi(13,before);EndApi(13,before,before,milliseconds); }
double ControllerMod(const double a,const double b)
{ uint before=(uint)GetLastError();double value=MathMod(a,b);uint after=(uint)GetLastError();BeginApi(14,before);EndApi(14,before,after,ControllerWord(a),ControllerWord(b),ControllerWord(value));return value; }
int ControllerConcat(string &target,const int year,const string suffix)
{ uint before=(uint)GetLastError();int reply=StringConcatenate(target,year,suffix);uint after=(uint)GetLastError();BeginApi(15,before);EndApi(15,before,after,year,reply,0,0,suffix,target);return reply; }

#define WebRequest MockWebRequest
#define CharArrayToString MockCharArrayToString
#define StringToInteger MockStringToInteger
#define TimeCurrent MockTimeCurrent
#define TimeToStruct MockTimeToStruct
#define Print MockPrint
#define MessageBox MockMessageBox
#define StringToTime ControllerParse
#define TimeGMT ControllerGMT
#define MQLInfoInteger ControllerInfo
#define Sleep ControllerSleep
#define MathMod ControllerMod
#define StringConcatenate ControllerConcat
#include "../../Include/bot-cua-toi-1/Bot1BrokerTimeController.mqh"
#undef StringToTime
#undef TimeGMT
#undef MQLInfoInteger
#undef Sleep
#undef MathMod
#undef StringConcatenate
#undef WebRequest
#undef CharArrayToString
#undef StringToInteger
#undef TimeCurrent
#undef TimeToStruct
#undef Print
#undef MessageBox

Bot1BrokerTimeInputs ClockInputs;Bot1BrokerTimeState ClockState;
void WriteClockState(const int handle)
{
 FileWriteLong(handle,(long)ClockInputs.automatic);
 FileWriteLong(handle,(long)ClockInputs.winter_offset);
 FileWriteLong(handle,(long)ClockInputs.summer_offset);
 FileWriteLong(handle,(long)ClockState.native_69f60);
 FileWriteLong(handle,(long)ClockState.native_69f61);
 FileWriteLong(handle,(long)ClockState.native_69f62);
 FileWriteLong(handle,(long)ClockState.native_69f64);
 FileWriteLong(handle,(long)ClockState.native_69f68);
 FileWriteLong(handle,(long)ClockState.utc_reference);
}

int OnStart()
{
   if(CheckRun=="")return 1;
   string folder="bot1-broker-time-controller\\"+CheckRun+"\\";
   SourceFile=FileOpen(folder+"cases.bin",FILE_READ|FILE_BIN);if(SourceFile==INVALID_HANDLE)return 2;
   const int magic=FileReadInteger(SourceFile),version=FileReadInteger(SourceFile),count=FileReadInteger(SourceFile);
   if(magic!=MAGIC || version!=1 || count<1){FileClose(SourceFile);return 3;}
   FixtureFile=FileOpen(folder+"api-fixtures.bin",FILE_WRITE|FILE_BIN);ResultFile=FileOpen(folder+"mql5-results.bin",FILE_WRITE|FILE_BIN);
   if(FixtureFile==INVALID_HANDLE || ResultFile==INVALID_HANDLE){FileClose(SourceFile);return 4;}
   FileWriteInteger(FixtureFile,magic);FileWriteInteger(FixtureFile,version);FileWriteInteger(FixtureFile,count);
   FileWriteInteger(ResultFile,magic);FileWriteInteger(ResultFile,version);FileWriteInteger(ResultFile,count);
   for(int row=0;row<count;row++)
   {
      CaseId=FileReadInteger(SourceFile);HttpCode=FileReadInteger(SourceFile);HttpError=FileReadInteger(SourceFile);DateMode=FileReadInteger(SourceFile);Hour0=FileReadInteger(SourceFile);Hour1=FileReadInteger(SourceFile);InitialError=FileReadInteger(SourceFile);
      for(int i=0;i<3;i++)NowValues[i]=FileReadLong(SourceFile);BodyLength=FileReadInteger(SourceFile);if(BodyLength<0 || BodyLength>1000000){Fault=3;break;}
      ArrayResize(Body,BodyLength);if(BodyLength>0)FileReadArray(SourceFile,Body,0,BodyLength);ClockInputs.automatic=(uchar)FileReadLong(SourceFile);ClockInputs.winter_offset=(int)FileReadLong(SourceFile);ClockInputs.summer_offset=(int)FileReadLong(SourceFile);ClockState.native_69f60=(uchar)FileReadLong(SourceFile);ClockState.native_69f61=(uchar)FileReadLong(SourceFile);ClockState.native_69f62=(uchar)FileReadLong(SourceFile);ClockState.native_69f64=(int)FileReadLong(SourceFile);ClockState.native_69f68=(int)FileReadLong(SourceFile);ClockState.utc_reference=(long)FileReadLong(SourceFile);TesterReply=FileReadInteger(SourceFile);GmtReply=FileReadLong(SourceFile);AgainCode=FileReadInteger(SourceFile);HttpIndex=0;NowIndex=0;TimeStructCalls=0;ApiCount=0;Fault=0;
      ResetLastError();if(InitialError>=65536)SetUserError((ushort)(InitialError-65536));Bot1UpdateBrokerTime(ClockInputs,ClockState);const int returned=0;const int last_error=GetLastError();
      FileWriteInteger(ResultFile,CaseId);FileWriteInteger(ResultFile,returned);FileWriteInteger(ResultFile,last_error);FileWriteInteger(ResultFile,ApiCount);WriteClockState(ResultFile);
      if(Fault!=0)return 5;
   }
   const bool complete=FileTell(SourceFile)==FileSize(SourceFile);FileClose(SourceFile);FileClose(FixtureFile);FileClose(ResultFile);if(!complete)return 6;
   int status=FileOpen(folder+"script-status.bin",FILE_WRITE|FILE_BIN);if(status==INVALID_HANDLE)return 7;FileWriteInteger(status,0);FileWriteInteger(status,count);FileClose(status);return 0;
}
