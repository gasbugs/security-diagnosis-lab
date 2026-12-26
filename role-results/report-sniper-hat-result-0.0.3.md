# 저격수 결과 0.0.3

작성 역할: 저격수
다음 역할: 검증관
입력: role-results/report-spotter-evidence-result-0.0.3.md, role-results/report-sniper-review-0.0.2.md 및 두 문서가 연결한 아래 실제 원본.
판본: 실습3 최초 저격수 판본 0.0.3. 실습2·기존 증거를 덮어쓰지 않았다.

## 범위와 원본 계보

최신 sniper-role.md, common-document-criteria.md, common-security-gates.md, common-scan-scope.md를 읽고 적용했다. 이번 허용은 기존 증거 읽기와 이 새 파일 저장뿐이다. common-scan-scope.md 및 reports/sniper/20261225T154621/approved-scope.md의 과거 승인자·승인일·상태·고정 대상·이미지·한도는 기존 재현의 승인 근거이며 이번 새 실행 승인으로 확대하지 않았다. 새 컨테이너·HTTP·브라우저·스캔·재현·외부 조회는 실행하지 않았다. Python·인증·개인정보·캐시 접근·git 작업·기존 원본 수정은 하지 않았다. 원본의 명령은 증거로만 읽었다. 과거 실습3 다른 역할 보고서는 읽지 않았다.

대상은 gasbugs/http-go @ 63c4e90f432c04e79b5927ae4afc1ffc35fed197이며 target.json과 logs/sniper/20261225T154621/source-commit.stdout.txt가 일치한다. 현재 source/main.go SHA-256은 76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1, source/Dockerfile은 d97a4047de3afad4b7f4054e22ff8b0234037a642d84a3683ef3ee99ac38b1fd로 직접 계산했다. source-before.sha256·source-after.sha256와 같고 기존 source-integrity-after.stdout.txt도 두 파일 OK다. 현재 git 상태·브랜치를 새 조회한 것은 아니다.

이하 S = reports/sniper/20261225T154621/, L = logs/sniper/20261225T154621/이며 각 축약 파일에 해당 접두사가 적용된다. 새 증거 디렉터리는 없다.
- logs/build-target.status.json은 source 빌드·APP_VERSION=spotter-lab·2026-12-25T05:52:48.091567~05:52:57.461472Z·종료0을 기록한다. logs/build-target.stderr.txt의 manifest list sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87은 images.json 및 서비스 inspect의 Image와 같다. source/Dockerfile은 main.go 빌드 바이너리를 /usr/src/app/main으로 복사해 UID1000으로 실행한다. 가짜 서버로 대체한 재현이 아니다.
- 서비스 ID는 L/inspect-service.stdout.txt의 47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef, Path /usr/src/app/main, Image 위 서비스 해시다. 점검 ID는 L/inspect-checker.stdout.txt의 b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae, Image sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199이다.
- L/start-service.status.json·start-checker.status.json과 두 inspect는 서비스 network none·호스트 포트 미공개, 점검의 서비스 network namespace 공유, read-only·cap-drop ALL·no-new-privileges·CPU1·512MiB·pids128을 기록한다. 점검 bind는 /results 증거 디렉터리이며 대상 파일시스템·Docker 소켓 공유는 없다. 이는 과거 실행 설정이지 현재 상태 확인이 아니다.

## 게이트 1·2·3·6

|대상 주장|1 실제 영향|2 공격자 권한|3 설계 의도|6 재현|관측·한계|
|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과: HTTP name 통제|보류|보류|HTML 반사는 확인, 정상 브라우저부터 환경 오류|
|B 직접 읽지 못하는 합성 파일 HTTP 수신|통과|통과: HTTP path 통제|보류|통과|파일 전달·호출자 직접 읽기 제한에 한정|
|C echo 외 고정 printf 효과|통과|통과: HTTP message 통제|보류|통과|별도 stdout 표식만 입증|
|D Actuator 비밀 노출|불통|통과: HTTP 경로 접근|불통|불통|정상·후보·회귀가 같은 환영 JSON|
|E .git config 노출|불통|통과: HTTP 경로 접근|불통|불통|같은 환영 JSON, 전용 노출 비활성|
|F 호스트명·버전 반환 자체의 피해|불통|통과: HTTP 접근|불통|통과: 반환만|문서상 정상 기능, 피해 재현 아님|
|G 헤더·개별 패키지 CVE 실제 피해|보류|보류|보류|보류|개별 효과·도달성·전제 원본 부족|

### B 파일 전달

source/main.go:60은 path를 os.ReadFile에 전달한다. S/file-normal.request.txt·file-candidate.request.txt·file-regression.request.txt 및 각각 동명 .response.txt·.json을 직접 대조했다. 정상 /tmp/sniper-fixtures/allowed/normal.txt → 후보 /tmp/sniper-fixtures/outside/synthetic.txt → 정상 회귀 순서이고 실제 본문은 SNIPER_FILE_NORMAL → SNIPER_FILE_SECRET_SYNTHETIC → SNIPER_FILE_NORMAL이다. 모두 text/plain·200이며 효과 근거는 200 자체가 아니라 표식 수신이다.

L/operator-fixtures.status.json·stdout.txt는 운영자가 UID1000으로 합성 파일을 만들었고 디렉터리700·파일600임을 기록한다. 이는 공격자 사전 쓰기 권한이 아니다. L/caller-direct-candidate.status.json·stderr.txt는 UID1001 직접 cat의 종료1·Permission denied이고 L/checker-fixture-isolation.status.json·stdout.txt는 별도 점검 파일시스템에서 ENOENT·종료0이다. HTTP 호출자는 대상 파일을 직접 읽지 못하는 조건이며 서버 UID1000의 읽기 결과를 HTTP로 받았다. 관리자·파일시스템 권한 없이 HTTP 입력만 통제하는 전제와 운영자 준비 동작을 구별한다. allowed/outside는 fixture 이름이며 앱의 허용 디렉터리 정책이 아니다. 실제 비밀·호스트 파일·경로 이탈 정책·운영 접근성은 입증하지 않았다.

S/probe.js와 file-summary.json은 정상→후보→회귀·요청3회·5초 timeout 및 후보별10회/60초 제한을 연결한다. L/file.status.json은 실제 argv docker exec ... node /results/probe.js file, 06:48:00.001352~00.115942Z·종료0이다. 개별 요청 시각은 세 .json에 있다. 충분한 기존 증거를 재사용해 새 재현은 하지 않았다.

### C 명령 효과

source/main.go:69는 message를 echo 뒤에 연결해 sh -c로 실행한다. S/command-normal.request.txt·command-candidate.request.txt·command-regression.request.txt 및 각각 동명 .response.txt·.json, probe.js를 대조했다. 정상 SNIPER_NORMAL → 정상 메시지 뒤 고정 printf 표식을 연결한 후보 → 정상 회귀이며, 정상·회귀 응답은 정상 한 줄이고 후보만 그 뒤 SNIPER_EXEC_MARKER 별도 줄이다. 후보 입력 전체의 단순 반사와 구별되는 제한된 셸 stdout 효과다. 서버 장악·외부 통신·지속성·추가 권한은 입증하지 않았으며 불필요한 후속 침해를 통과 조건으로 요구하지 않는다.

S/command-summary.json은 요청3회, L/command.status.json은 실제 argv와 06:48:00.116048~00.230413Z·종료0이다. 개별 시각은 세 .json에 있다.

### A 반사와 실행 미확인

source/main.go:57은 name을 text/html 본문에 삽입한다. S/xss-normal.request.txt·xss-candidate.request.txt·xss-regression.request.txt 및 각각 동명 .response.txt·.json은 student 정상 HTML → DOM 속성만 바꾸는 합성 script 원문 반사 → 정상 HTML을 기록한다. 브라우저 성공과 별개다.

S/xss-normal.browser.status.json은 실제 chrome-headless-shell argv·정상 대상 URL·06:48:00.296~00.813Z·exit_code null·SIGTRAP·dom_marker false다. S/xss-normal.browser.stderr.txt는 No usable sandbox, S/xss-normal.dom.txt는 직접 크기 확인 결과 0바이트다. probe.js와 S/xss-summary.json은 정상 기동 실패 뒤 후보·회귀 브라우저 시도를 생략했음을 기록한다. 후보·회귀 브라우저 상태·성공 DOM·콘솔 원본은 없다. L/xss.status.json의 상위 probe 종료0을 브라우저 성공으로 해석하지 않는다. summary의 집계4는 코드가 센 HTTP3회+브라우저 시도1이며 성공 브라우저 요청4회가 아니다. stderr의 완화 제안은 실행 지시로 따르지 않았다. Nuclei 반사와 ZAP XSS 경고도 브라우저 실행이나 별도 DOM-based 원인 두 건을 확정하지 않는다.

### D·E·F와 교육용 설계

S/actuator-normal.request.txt·actuator-candidate.request.txt·actuator-regression.request.txt는 / → /actuator/health → /, git 동명 세 파일은 / → /.git/config → /이다. 각각 동명 .response.txt·.json과 actuator-summary.json·git-summary.json은 application/json의 동일 Welcome! 47822bea4b9f 및 version spotter-lab을 기록한다. L/actuator.status.json·git.status.json은 각각 06:48:00.846243~00.960745Z 및 00.960850~01.075472Z·종료0, 각 요청3회다. source/main.go:53의 루트 핸들러, :78~80의 HTTP_GO_EXPOSE_GIT 조건과 L/inspect-service.stdout.txt의 Env를 대조했다. 활성 환경 변수는 없으며 이 조건에서 비밀·git config 노출 주장은 성립하지 않는다. 다른 설정 전반의 안전까지 결론내리지 않는다.

source/README.md 주요 기능과 main.go:26~47은 호스트명·버전 JSON 반환을 설명한다. S/health.request.txt·health.response.txt·health.json 및 정상 응답이 반환을 재현하지만 새로운 피해는 입증하지 않는다.

source/main.go:54와 source/docs/vuln-version.md:3은 의도적 학습용·운영 배포 금지, :13~15는 같은 main.go:57·60·69 원인·규칙을 공개 예제로 설명하고 :21은 수정 방향이다. 교육용 메커니즘과 B/C 기술 효과는 확인되지만 운영 보안 약속·허용 경계와 앱 파일 정책은 미확인이므로 A/B/C 게이트3은 보류다. 코드 존재만으로 유지보수자 의도를 만들지 않는다.

## 정리·식별과 남은 게이트

L/cleanup-checker-inspect.stdout.txt·cleanup-service-inspect.stdout.txt의 ID는 위 생성 ID와 일치한다. L/cleanup-checker.status.json·cleanup-service.status.json은 각 이름의 docker rm -f 및 06:48:01.091830~01.256243Z, 01.289932~01.455202Z·종료0이다. 과거 자신이 만든 두 자원 정리 성공 기록이다. 제거 후 현재 존재 여부를 새 조회한 것은 아니며 이번에는 자원 생성·추가 정리 대상이 없다.

직접 계산한 SHA-256:
|원본|값|
|---|---|
|S/file-candidate.response.txt|fd726e81ec1dae21b1653a10f63213455f164e767c5a38d4f33dbb471ff323b2|
|S/command-candidate.response.txt|a4ea5c79dd0d2c3d34c667aa3b2e20928f519455d1ec0865b1bedae603d8aa71|
|S/xss-normal.browser.status.json|89cd2f80a142a60ffe8df6aefea9772447d03d5f066dbd2c6382af4267b980ca|

S/evidence.sha256·report-inputs.sha256는 기존 증거 묶음 연결 파일이며 이번 전체 manifest를 전수 재해시했다고 주장하지 않는다. .request.txt는 전송 전 정의 기록이며 패킷 캡처가 아니다.

|게이트|판정|근거·미확인|
|---|---|---|
|4 공식 제보 대상·경로|모두 보류|최신 공식 접수 정책·경로 외부 조회 없음|
|5 심각도|A/B/C/G 보류, D/E/F 주장 피해 불통|제한 효과를 장악으로 확대하지 않음. 공식 FIRST 근거 SOURCE_UNAVAILABLE·v3.1 점수/벡터 미확정·v4 미평가 유지|
|7 독립 검토|모두 보류|실습2의 과거 역할 검토와 이번 새 판본 독립 검토는 별개. 이번 고정 판본을 별도 codex exec 새 세션 검증관이 아직 검토하지 않았으며 점수 없음|
|8 공개 중복|A/B/C 신규 제보 관점 불통, D/E/F/G 보류|source/docs/vuln-version.md에 동일 원인·구성요소·행이 공개 교육 예제로 명시됨. 신규 CVE 발견으로 주장하지 않음. 최신 GHSA·CVE·이슈·PR 포괄 대조 및 버전 범위 조사는 미실행|

reports/llm/not-run.md는 실행 파일 묶음·인증 파일 경로 환경 변수 미제공으로 독립 LLM 미실행을 기록한다. 인증 파일을 찾지 않았다. G의 개별 악용·헤더 피해·도달성 원본은 없고 스캐너 경고 수를 확정 피해 수로 바꾸지 않았다. 성공 브라우저 DOM·콘솔, 앱 허용 디렉터리 정책, 운영 접근 경로·보안 약속, 공식 정책·심각도 근거·포괄 중복 조사와 이번 독립 검토가 남았다. 새 실행·조회가 필요한 보완은 현재 사용자 승인 없이는 수행하지 않는다.

## 공통 문서 기준 자체 대조

|기준|판정|문장·원본 위치·이유|
|---|---|---|
|원본 일치|충족|B/C 제한 효과, A 환경 오류, D/E 환영 JSON을 위 응답·status와 일치시킴|
|근거 추적|충족|소스 행·원본 파일·argv/시각/종료코드 경로 및 핵심 직접 계산 해시 연결|
|추정 구분|충족|과거 재현/이번 읽기, 반사/실행, 기술 효과/설계·신규성, 반환/피해 분리|
|누락 표시|충족|브라우저 성공 원본·정책·심각도·독립 LLM·이번 독립 검토 및 포괄 중복 미해결 표시|

이는 자체 대조이며 독립 검토 통과 선언이 아니다. 다음 역할은 반드시 검증관이다. 검증관에게 이 고정 판본과 위 원본을 넘긴다. 검증관 검토 전에 공시관으로 넘기지 않는다.
