from pathlib import Path
import json,hashlib,subprocess

root=Path.cwd()
data={'자료 성격':'실제 도구 출력에서 기계적으로 추출한 증거 묶음. 새 스캔·취약점 확정이 아님.','원본 파일':{}}
def read(name):
    p=root/name
    if not p.is_file():
        data['원본 파일'][name]={'상태':'미수집'}
        return None
    raw=p.read_bytes()
    data['원본 파일'][name]={'상태':'수집','sha256':hashlib.sha256(raw).hexdigest()}
    return raw.decode('utf-8')
def obj(name):
    s=read(name)
    if s is None: return None
    try: return json.loads(s)
    except json.JSONDecodeError:
        data['원본 파일'][name]['상태']='JSON 해석 오류'
        return None
data['target']=obj('target.json')
data['scope']=read('tool-scan-scope.md')
data['관측수 실행 응답']=read('report-spotter-scan-0.0.1.md')
data['독립 LLM 응답']=read('reports/llm/candidates.md')
for name in ['daybreak-verification.json','llm-only-container-daybreak-verification.json','spotter-container-runtime-daybreak-verification.json','spotter-container-daybreak-verification.json']:
    if (root/name).exists(): data[name]=obj(name)
source=read('source/main.go')
if source is not None: data['main.go']=source
trivy=obj('reports/trivy/vulnerabilities.json')
if trivy is not None:
    rows=[{'Target':r.get('Target'),**{k:v.get(k) for k in ['VulnerabilityID','PkgName','InstalledVersion','FixedVersion','Severity']}} for r in trivy.get('Results',[]) for v in r.get('Vulnerabilities',[]) or []]
    data['Trivy']={'항목 수':len(rows),'고유 ID 수':len({x['VulnerabilityID'] for x in rows}),'원본 항목 발췌':rows,'발췌 범위':'모든 경고의 ID·패키지·판본·심각도. 도달 가능성·상세 권고는 원본 확인.'}
sem=obj('reports/semgrep/results.json')
if sem is not None: data['Semgrep']={k:sem.get(k) for k in ['version','paths','errors','results']}
ql=obj('reports/codeql/results.sarif')
if ql is not None: data['CodeQL']=[{'results':r.get('results',[])} for r in ql.get('runs',[])]
nuc=read('reports/nuclei/results.jsonl')
if nuc is not None:
    try: data['Nuclei']=[json.loads(l) for l in nuc.splitlines() if l.strip()]
    except json.JSONDecodeError: data['Nuclei']={'상태':'JSONL 해석 오류'}
for kind in ['baseline','full']:
    z=obj('reports/zap/'+kind+'.json')
    if z is not None: data['ZAP '+kind]=[{'name':s.get('@name'),'alerts':s.get('alerts',[])} for s in z.get('site',[])]
data['실행 이력']=[]
for p in sorted((root/'logs').glob('*.status.json')):
    x=json.loads(p.read_text())
    if x.get('args',[None])[0]=='docker':
        data['실행 이력'].append({'원본':str(p.relative_to(root)),**{k:x.get(k) for k in ['name','started_at','ended_at','exit_code','args']}})
git=subprocess.run(['git','-C',str(root/'source'),'ls-tree','-r','--name-only','HEAD'],capture_output=True,text=True)
data['고정 커밋 파일 목록']=git.stdout.splitlines() if git.returncode==0 else '확인 불가'
data['정책 확인 한계']='위 고정 커밋의 파일 목록만 확인했다. 최신 온라인 정책·공개 중복은 조사하지 않았다. SECURITY.md 부재를 제보 금지 또는 임의 접수 허용으로 해석하지 않는다.'
# This is a derived copy. The raw reports and logs remain unchanged.
text='# 실제 진단 증거 묶음\n\n선택 필드와 전체 경고 목록을 추출한 파생 자료입니다. 원본은 상대 경로와 SHA-256으로 연결합니다. 누락·해석 오류는 미수집으로 남깁니다.\n\n```json\n'+json.dumps(data,ensure_ascii=False,indent=2)+'\n```\n'
(root/'tool-evidence.md').write_text(text,encoding='utf-8')
print('tool-evidence.md 생성 완료')
