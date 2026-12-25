#!/usr/bin/env bash
set -euo pipefail

REPO_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
NUCLEI_SCAN_DIR="/tmp/http-go-nuclei"
NUCLEI_IMAGE="projectdiscovery/nuclei:latest"
LAB_CONTAINER="http-go-nuclei-git-demo"
mkdir -p "$NUCLEI_SCAN_DIR/git-lab/public/.git" "$NUCLEI_SCAN_DIR/official-templates" "$NUCLEI_SCAN_DIR/nuclei-config"
cat > "$NUCLEI_SCAN_DIR/git-lab/public/.git/config" <<'CONFIG'
[core]
    repositoryformatversion = 0
    bare = false
[remote "origin"]
    url = https://example.invalid/training/demo.git
[lab]
    marker = nuclei-git-exposure-demo
CONFIG

# 이 스크립트가 사용하는 학습 컨테이너만 교체합니다.
if docker container inspect "$LAB_CONTAINER" >/dev/null 2>&1; then
  docker rm -f "$LAB_CONTAINER" >/dev/null
fi
cleanup() { docker stop "$LAB_CONTAINER" >/dev/null 2>&1 || true; }
trap cleanup EXIT

docker run --rm -d --name "$LAB_CONTAINER" \
  --mount "type=bind,source=$REPO_DIR,target=/workspace,readonly" \
  --mount "type=bind,source=$NUCLEI_SCAN_DIR/git-lab/public,target=/lab-public,readonly" \
  -w /workspace -e GO111MODULE=off -e HTTP_GO_EXPOSE_GIT=1 \
  golang:1.25-bookworm go run main.go >/dev/null

# 서버 빌드 완료와 실제 설정 파일 노출을 먼저 확인합니다.
docker run --rm -i --network "container:$LAB_CONTAINER" python:3.12-slim python - <<'PY'
import time
import urllib.request
for _ in range(90):
    try:
        with urllib.request.urlopen('http://127.0.0.1:8080/.git/config', timeout=2) as r:
            body = r.read().decode()
        if 'nuclei-git-exposure-demo' not in body:
            raise SystemExit('Git 설정 노출이 활성화되지 않았습니다. 최신 vuln-version 코드인지 확인하세요.')
        print('취약 환경 확인: 학습용 Git 설정 원문 노출')
        break
    except OSError:
        time.sleep(1)
else:
    raise SystemExit('서버 준비 시간 초과')
PY

docker run --rm \
  --mount "type=bind,source=$NUCLEI_SCAN_DIR,target=/data" \
  --mount "type=bind,source=$NUCLEI_SCAN_DIR/nuclei-config,target=/root/.config/nuclei" \
  "$NUCLEI_IMAGE" -ut -ud /data/official-templates

docker run --rm --network "container:$LAB_CONTAINER" \
  --mount "type=bind,source=$NUCLEI_SCAN_DIR,target=/data" \
  --mount "type=bind,source=$NUCLEI_SCAN_DIR/nuclei-config,target=/root/.config/nuclei" \
  "$NUCLEI_IMAGE" -u http://127.0.0.1:8080 \
  -ud /data/official-templates \
  -t /data/official-templates/http/exposures/configs/git-config.yaml \
  -duc -ni -rl 2 -c 1 -timeout 10 -retries 0 \
  -jsonl -o /data/official-git.jsonl

docker run --rm -i \
  --mount "type=bind,source=$NUCLEI_SCAN_DIR,target=/results,readonly" \
  python:3.12-slim python - <<'PY'
import json
from pathlib import Path
p = Path('/results/official-git.jsonl')
rows = [json.loads(x) for x in p.read_text().splitlines() if x.strip()]
print('결과 파일: official-git.jsonl')
print('탐지 결과 행 수:', len(rows))
for r in rows:
    print('템플릿:', r.get('template-id'))
    print('심각도:', r.get('info', {}).get('severity'))
    print('URL:', r.get('matched-at'))
if not any(r.get('template-id') == 'git-config' and
           'nuclei-git-exposure-demo' in r.get('response', '') for r in rows):
    raise SystemExit('검증 실패: 공식 git-config 탐지와 파일 원문을 확인하지 못했습니다.')
print('검증 성공: 공식 템플릿으로 Git 설정 정보 노출 확인')
PY
