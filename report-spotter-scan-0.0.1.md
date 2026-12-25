# 관측수 실제 진단 요약 0.0.1

이번 세션의 실행 ID는 20261225T145244다. 현재 디렉토리의 실제 실행 원본만 사용해 작성했으며, [2]에서 진단을 다시 실행하지 않았다. 부분 완료: 지정 스캐너는 실행했지만 독립 LLM 분석은 필수 경로 환경 변수 부재로 미실행이다.

대상: https://github.com/gasbugs/http-go, 커밋 `63c4e90f432c04e79b5927ae4afc1ffc35fed197`, detached HEAD, Go 소스 `main.go` 1개. 교육용 도구 비교이며 신규 CVE 발견으로 주장하지 않는다. 대상 원본·해시: `target.json`, `source/main.go`, `source/Dockerfile`, `source-before.sha256`, `source-after.sha256`. main.go SHA-256: `76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1`.

|도구/단계|상태·종료 코드|결과|원본 경로|
|---|---|---|---|
|Daybreak|확인|gpt-6.1-sol / daybreak_blue / 현재 cwd 일치|daybreak-verification.json|
|Docker|기본 권한 1, 승인 후 0|기본 socket permission denied 이후 별도 승인으로 접근 성공|logs/preflight-docker-version.*, logs/preflight-docker-version-approved.*|
|실행 이미지|기존 이미지 재사용, 검사 0|security-spotter:local의 bwrap·jq 확인, 재빌드 없음|logs/image-codeql-inspect.*, logs/image-spotter-inspect.*, logs/image-spotter-required-binaries.*|
|소스·빌드|완료 / 0|clone·고정 커밋·Go 목록 대조, 원래 Dockerfile로 서비스 이미지 빌드|logs/source-*, logs/build-target.*|
|Trivy SBOM|완료 / 0|구성요소 104개|reports/trivy/sbom.cdx.json, logs/trivy-sbom.*|
|Trivy 취약점 스캔|완료 / 0|OS 76항목 + Go 바이너리 78항목 = 경고 항목 154개, 고유 ID 120개|reports/trivy/vulnerabilities.json, logs/trivy-vulnerabilities.*|
|Semgrep|완료 / 0|공식 p/golang 42규칙·1파일·1경고·errors []|reports/semgrep/results.json, results.sarif, logs/semgrep-scan.*|
|CodeQL|DB 생성·분석 각 0|3경고: go/path-injection、go/reflected-xss、go/command-injection|reports/codeql/results.sarif, reports/codeql/db/, logs/codeql-create.*, logs/codeql-analyze.*|
|독립 LLM|미실행 / 코드 없음|SPOTTER_CODEX_BIN_DIR・SPOTTER_AUTH_FILE 미제공|reports/llm/not-run.md, llm-input.md|
|기동·격리·정상 응답|각 0|network none、포트 게시 없음、동일 네트워크 공간의 HTTP 200|logs/start-service.*, logs/isolation-service.*, logs/health-service.*, lab-container.id|
|Nuclei 문법 검사|완료 / 0|템플릿 검증 성공|templates/http-go-html-reflection.yaml, logs/nuclei-validate.*|
|Nuclei 탐지|완료 / 0, 경고 동반|HTML 원문 반사 1일치|reports/nuclei/results.jsonl, logs/nuclei-scan.*|
|ZAP Baseline|완료、WARN / 2|경고 3종·인스턴스 7개|reports/zap/baseline.json, baseline.html, baseline.md, logs/zap-baseline.*|
|ZAP 제한 Full|완료、WARN / 2|경고 6종·인스턴스 9개|reports/zap/full.json, full.html, full.md, logs/zap-full.*|
|소스 무변경·정리|각 0|전후 SHA-256 일치、생성 ID 대조 후 이번 서비스만 제거|logs/source-integrity.*, logs/cleanup-inspect.*, logs/cleanup-service.*|

실제 명령의 전체 argv·시작/종료 UTC·종료 코드는 `logs/<단계>.status.json`, stdout·stderr는 같은 접두사의 `.stdout.txt`·`.stderr.txt`에 보존했다. 실행 순서·모든 명령·이미지별 ID 표는 `runtime-provenance.md`, 수치 산정 범위·규칙·짧은 발췌는 `tool-evidence.md`, 원본 SHA-256 목록은 `evidence-sha256.txt`다. 주요 실행 명령은 다음과 같다.

- `git clone https://github.com/gasbugs/http-go /home/gasbugs/security-diagnosis-lab/source` 후 `git -C /home/gasbugs/security-diagnosis-lab/source checkout --detach 63c4e90f432c04e79b5927ae4afc1ffc35fed197`.
- `/home/gasbugs/security-diagnosis-lab/cache/docker-buildx build --load --build-arg APP_VERSION=spotter-lab -t http-go-spotter:20261225T145244 /home/gasbugs/security-diagnosis-lab/source`.
- Trivy `image --format cyclonedx`와 `image --scanners vuln --format json`, Semgrep `scan --config p/golang --metrics=off`, CodeQL `database create` 및 `database analyze ...go-security-extended.qls`. Docker 인자와 출력 절대 경로는 각각의 status.json 원본을 따른다.
- `docker run -d --name http-go-spotter-20261225T145244 --network none http-go-spotter:20261225T145244`.
- Nuclei `-validate` 후 `-u http://127.0.0.1:8080 -t /rules/http-go-html-reflection.yaml -duc -ni -rl 2 -c 1 -timeout 10 -retries 0`.
- ZAP `zap-baseline.py` 및 `zap-full-scan.py`, 시작 URL `http://127.0.0.1:8080/lab/hello?name=student`, `-m 1 -T 5`, Full 활성 검사 한도 2분·호스트당 2스레드.

도구 버전: Trivy 0.77.0, Semgrep 1.189.0, CodeQL 2.27.7, 분석 Go go1.25.14, go-queries 1.6.16, go-all 9.0.1, Nuclei 3.11.1, ZAP 2.17.1. 빌드 Dockerfile의 Go 1.21과 분석 Go 버전을 구분한다. 서비스 이미지 ID는 `sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87`이며 모든 이미지 원본은 `images.json`이다. latest·stable 태그만으로 재현성이 고정되었다고 주장하지 않는다.

실제 HTTP 관측은 Nuclei의 상태 200·text/html·이스케이프되지 않은 b 태그 반사다. 별도 브라우저 DOM 표식 실행을 확인한 것은 아니다. Semgrep 규칙 `go.lang.security.injection.raw-html-format.raw-html-format`은 main.go 57행, CodeQL 경고는 57·60·69행에 대응한다. 파일 수신과 호출자 직접 읽기 권한 대조, 고정 printf 표식 실행, 정상→후보→정상 회귀는 미실행이다.

ZAP 40012·40026은 스캐너 판정이다. 별도 DOM 원인이 입증되지 않아 독립된 두 XSS로 합산하지 않는다. 40042의 실제 evidence는 `{"data":"Welcome! a0de58adf81c","version":"spotter-lab"}`로 루트 환영 JSON과 맞으며 Actuator 비밀 노출을 확정하지 않는다. Baseline 10038·10020·10021과 Full의 같은 헤더 경고도 별도 영향이 미입증이다. 경고 합계는 확정 취약점 수가 아니다.

오류·누락: Nuclei는 `/tmp/.config/nuclei/.nuclei-ignore` 없음 오류 2회를 출력했지만 실제 한 템플릿·한 대상·한 연결의 탐지 결과는 보존됐다. ZAP의 코드 2는 WARN에 따른 결과이며 보고서 저장 실패가 아니다. 독립 LLM의 후보·이벤트·별도 Daybreak 세션은 없다. 초기 보조 조회·세션 추출에는 개별 status 로그가 없고, 기존 buildx 플러그인 유무 확인도 미수집이다. 공식 접수 정책·중복·CVSS·개별 CVE 악용은 조사하거나 확정하지 않았다.

정리: 생성 ID `a0de58adf81c4d5e95a9fbac0127e5d22498db7511013345fe2d67c5e408084c`를 현재 ID와 비교해 동일할 때만 제거했다. `docker rm -f http-go-spotter-20261225T145244` 종료 코드 0. 다른 컨테이너·이미지·캐시 삭제 없음. 원본 소스·보고서·로그 보존.

다음 역할 인계 자료: 본 보고서, `tool-evidence.md`, `runtime-provenance.md`, `evidence-sha256.txt`, `target.json`, `tool-scan-scope.md`, `images.json`, `lab.env`, 전후 소스 해시, `source/`, `reports/`, `logs/`. `common-scan-scope.md`가 없으므로 승인자·승인일·승인 상태·대상·이미지 ID 대조는 불가능하다. [4]에서 승인 정보를 만들거나 다른 승인으로 대체하지 말고 중단해야 한다.
