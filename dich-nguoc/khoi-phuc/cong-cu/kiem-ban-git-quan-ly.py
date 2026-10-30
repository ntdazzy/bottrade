"""Read-only publication check for exact management sources and scoped evidence.
From the workspace root: --manifest FILE --case-run BOT:RUN [--compile-only BOT:BUILD]
Use --clock-run BOT:RUN for the broker-time-offset function comparisons.
Use --controller-run BOT:RUN for the clock-selection controller comparisons.
Default checks the staged index; --ref HEAD checks the committed tree.
"""
import argparse,hashlib,importlib.util,json,re,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];WORK=ROOT.parents[1]
def require(ok,message):
    if not ok:raise ValueError(message)
def sha(raw):return hashlib.sha256(raw).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=WORK)
def read(path):return json.loads(path.read_text(encoding='utf-8-sig'))
def pair(value):
    require(re.fullmatch('[13]:[a-z0-9-]{1,64}',value),'BAD_BOT_RUN')
    bot,name=value.split(':');return int(bot),name
def closure(path,base):
    seen=set();pending=[path.resolve()]
    while pending:
        current=pending.pop()
        if current in seen:continue
        require(current.is_relative_to(base.resolve()),'INCLUDE_OUTSIDE_SOURCE')
        require(current.is_file(),'SOURCE_MISSING '+str(current));seen.add(current)
        pending.extend((current.parent/n).resolve() for n in re.findall(r'^\s*#include\s+"([^"]+)"',current.read_text(encoding='utf-8-sig'),re.M))
    return seen
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--manifest',type=Path,required=True);p.add_argument('--case-run',action='append',default=[]);p.add_argument('--clock-run',action='append',default=[]);p.add_argument('--controller-run',action='append',default=[]);p.add_argument('--compile-only',action='append',default=[]);p.add_argument('--ref',default='');a=p.parse_args()
    require(Path.cwd().resolve()==WORK.resolve(),'RUN_FROM_WORKSPACE_ROOT')
    count=0
    def exact(path,digest):
        nonlocal count
        relative=path.resolve().relative_to(WORK).as_posix()
        require(sha(path.read_bytes())==digest,'WORKSPACE_BYTES_DIFFER '+relative)
        require(sha(git('show',a.ref+':'+relative))==digest,'GIT_BYTES_DIFFER '+relative);count+=1
    results=[]
    for value in a.case_run:
        bot,name=pair(value);home=ROOT/('bot-cua-toi-'+str(bot));folder=home/'bang-chung/kiem-quan-ly-vi-the'/name;run=read(folder/'original-run.json');actual=read(folder/'mql5-run.json');report=read(folder/'comparison.json')
        require(report['failed']==0 and report['matched']==report['cases'] and report['cases']>0,'CASES_NOT_PASSING')
        require(not report['whole_bot_complete'] and not report['whole_manager_complete'],'SCOPE_NOT_PARTIAL')
        for key in ['sources_sha256','helpers_sha256']:
            for n,digest in run[key].items():exact(home/'source/MQL5'/n if key=='sources_sha256' else ROOT/n,digest)
        require(sha((folder/'original-results.bin').read_bytes())==run['result_sha256']==actual['result_sha256']==sha((folder/'mql5-results.bin').read_bytes()),'LOCAL_RESULTS_DIFFER')
        if report.get('clock_and_trading_same_memory'):
            require(sha((folder/'clock-api-fixtures.bin').read_bytes())==run['clock_fixtures_sha256']==actual['clock_fixtures_sha256'],'JOINED_CLOCK_FIXTURES_CHANGED')
            native_clock=(folder/'clock-original-results.bin').read_bytes();mql_clock=(folder/'clock-mql5-results.bin').read_bytes()
            require(sha(native_clock)==run['clock_result_sha256'] and sha(mql_clock)==actual['clock_result_sha256'] and native_clock==mql_clock,'JOINED_CLOCK_RESULTS_CHANGED')
            require(len(native_clock)==12+88*report['cases'] and native_clock[:12]==__import__('struct').pack('<3i',0x54434c31,1,report['cases']),'JOINED_CLOCK_RESULT_SHAPE')
        results.append(dict(bot=bot,run=name,cases=report['cases']))
    clocks=[]
    for value,controller in [(v,False) for v in a.clock_run]+[(v,True) for v in a.controller_run]:
        bot,name=pair(value);home=ROOT/f'bot-cua-toi-{bot}';file=f'kiem-chon-gio-bot-{bot}.py' if controller else 'kiem-gio-chuan-bot-1-3.py'
        spec=importlib.util.spec_from_file_location('clock_publication',ROOT/'cong-cu'/file);clock=importlib.util.module_from_spec(spec);spec.loader.exec_module(clock)
        folder=home/('bang-chung/kiem-chon-gio' if controller else 'bang-chung/kiem-gio-chuan')/name;identity=clock.identity() if controller else clock.identity(bot);rows=clock.cases();report=read(folder/'comparison.json');baseline=read(folder/'baseline.json')
        require(all(baseline[k]==v for k,v in identity.items()) and (folder/'cases.bin').read_bytes()==clock.encode(rows),'CLOCK_BASELINE_CHANGED')
        require(report['failed']==0 and report['matched']==report['cases']==len(rows)>0 and all(report[k]==v for k,v in clock.SCOPE.items()),'CLOCK_CASES_OR_SCOPE_CHANGED')
        for key in ['sources_sha256','helpers_sha256']:
            for n,digest in identity[key].items():exact(home/'source/MQL5'/n if key=='sources_sha256' else ROOT/n,digest)
        for side in ['original','mql5']:
            run=read(folder/(side+'-run.json'));require(all(run[k]==v for k,v in identity.items()) and all(run[k]==v for k,v in clock.SCOPE.items()),'CLOCK_RUN_CHANGED')
            require(run['result_sha256']==clock.sha(folder/(side+'-results.bin')) and run['fixtures_sha256']==clock.sha(folder/'api-fixtures.bin'),'CLOCK_OUTPUT_CHANGED')
        native,mql=[clock.results(folder/(side+'-results.bin'),len(rows)) for side in ['original','mql5']];require(native==mql,'CLOCK_RESULTS_DIFFER')
        actual=read(folder/'mql5-run.json');receipt=home/'bang-chung/bien-dich'/actual['build']/'bien-nhan.json';build=read(receipt)
        check='BrokerTimeControllerCheck' if controller else 'BrokerTimeOffsetCheck'
        require(clock.sha(receipt)==actual['build_receipt_sha256'] and build['errors']==build['warnings']==0 and build['target']==f'Scripts/bot-cua-toi-{bot}/Bot{bot}{check}.mq5','CLOCK_BUILD_CHANGED')
        require(all(build['sources_sha256'][n]==v for n,v in identity['sources_sha256'].items()) and clock.sha(receipt.parent/Path(build['target']).with_suffix('.ex5').name)==build['binary_sha256'],'CLOCK_BUILD_BYTES_CHANGED')
        if controller:clock.Native([])
        else:clock.Native(bot,[])
        clocks.append(dict(bot=bot,run=name,cases=len(rows),controller=controller))
    for value in a.compile_only:
        bot,name=pair(value);home=ROOT/('bot-cua-toi-'+str(bot));receipt=home/'bang-chung/bien-dich'/name/'bien-nhan.json';build=read(receipt)
        require(type(build['errors']) is int and build['errors']==build['warnings']==0,'BUILD_NOT_CLEAN')
        base=home/'source/MQL5'
        for path in closure(base/build['target'],base):exact(path,build['sources_sha256'][path.relative_to(base.resolve()).as_posix()])
        binary=receipt.parent/Path(build['target']).with_suffix('.ex5').name
        require(sha(binary.read_bytes())==build['binary_sha256'],'LOCAL_BINARY_DIFFERS')
    originals=[('820755052E4765D7D56E6DAAFBB28091','Gold Trade Pro MT5','a3b0de423a06e10ebedc279307b93d7cb9188ba2bb5de77131a913c865b0e922'),('D0E8209F77C8CF37AD8BF550E51FF075','The Gold Reaper MT5','ee063d3d87490afe24e2f4ce85f6b05659320e297b102efd70207f71ca2feb83')]
    for terminal,name,digest in originals:require(sha((Path.home()/'AppData/Roaming/MetaQuotes/Terminal'/terminal/'MQL5/Experts/Market'/(name+'.ex5')).read_bytes())==digest,'ORIGINAL_EX5_DIFFERS')
    wanted=set(a.manifest.read_text(encoding='utf-8').splitlines());args=['diff','--cached','--name-only','-z'] if not a.ref else ['diff-tree','--no-commit-id','--name-only','-r','-z',a.ref];actual=set(filter(None,git(*args).decode().split('\0')))
    require(actual==wanted,'PUBLISHED_PATHS_DIFFER')
    require(not any(Path(n).suffix.lower() in ['.ex5','.exe','.dll','.bin','.log','.png','.pyc'] for n in actual),'BINARY_OR_TEMP_STAGED')
    print(json.dumps(dict(ref=a.ref or 'index',exact_file_hashes=count,files=len(actual),case_runs=results,clock_runs=clocks,compile_only=a.compile_only,unchanged_originals=2,whole_eas_complete=0)))
if __name__=='__main__':main()
