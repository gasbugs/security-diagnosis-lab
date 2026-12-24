from pathlib import Path
import json,hashlib,subprocess
root=Path.cwd()
data={'성격':'실습1의 판본·이미지·실행 연결 원본에서 추출한 추가 자료. 새 스캔이 아님.','원본':{}}
def text(name):
    p=root/name
    if not p.is_file():
        data['원본'][name]={'상태':'미수집'}
        return None
    raw=p.read_bytes()
    data['원본'][name]={'상태':'수집','sha256':hashlib.sha256(raw).hexdigest()}
    return raw.decode('utf-8')
for name in ['source/Dockerfile','source-before.sha256','source-after.sha256','lab-container.id']:
    data[name]=text(name)
images=text('images.json')
if images is not None:
    data['images']=[{k:x.get(k) for k in ['Id','RepoTags']} for x in json.loads(images)]
data['실행 연결 기록']=[]
for p in sorted((root/'logs').glob('*.status.json')):
    name=p.name.removesuffix('.status.json')
    if not any(w in name for w in ['build','start','isolation','health','source','cleanup','image','version']): continue
    raw=text(str(p.relative_to(root)))
    x=json.loads(raw)
    if 'args' not in x and 'argv' in x:
        x={**x,'args':x['argv'],'name':x.get('name',name),'started_at':x.get('started_at',x.get('start')),'ended_at':x.get('ended_at',x.get('end'))}
    if 'args' not in x: continue
    record={k:x.get(k) for k in ['name','args','started_at','ended_at','exit_code']}
    record['stdout']=text('logs/'+name+'.stdout.txt')
    record['stderr']=text('logs/'+name+'.stderr.txt')
    data['실행 연결 기록'].append(record)
data['현재 소스 해시']={n:hashlib.sha256((root/'source'/n).read_bytes()).hexdigest() for n in ['main.go','Dockerfile'] if (root/'source'/n).is_file()}
g=subprocess.run(['git','-C',str(root/'source'),'rev-parse','HEAD'],capture_output=True,text=True)
data['현재 커밋']=g.stdout.strip() if g.returncode==0 else '확인 불가'
(root/'runtime-provenance.md').write_text('# 실행 판본 연결 자료\n\n```json\n'+json.dumps(data,ensure_ascii=False,indent=2)+'\n```\n')
print('runtime-provenance.md 생성 완료')
