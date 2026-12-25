# 저격수 검토 0.0.1 — 사용자 승인 후 재개

작성 역할: 저격수
다음 역할: 검증관
판본: 1, 재개 실행 20261225T154621
정상 검토 입력: role-results/report-spotter-handoff-0.0.1.md
기존 role-results/report-sniper-review-0.0.1.md는 승인 전 중단 기록으로 보존한다. 이번 재개 결과는 이 파일이며 검증관은 중단 기록을 이번 재현 결과로 사용하지 않는다. 기존 보고서를 덮어쓰지 않기 위해 -resumed 파일명을 사용했다.

## 승인·대상·실행 계보

현재 대화 사용자의 “승인”과 이어진 승인 기준 진행 확인을 근거로 common-scan-scope.md에 사용자 승인을 기록했다. 승인자는 “현재 대화의 요청 사용자(실명 미제공)”이며 실명이나 승인 의사를 만들어내지 않았다. 작성 시각은 파일의 승인일이다. 승인 전 양식은 role-results/common-scan-scope-before-user-approval-20261225.md에 보존했다. 승인 후 범위 스냅샷은 reports/sniper/20261225T154621/approved-scope.md이며 SHA-256은 36d42d8bf05f32606801374208c756284a4f807bf96217c5fddf9a8e9694ede4이다.

대상: gasbugs/http-go @ 63c4e90f432c04e79b5927ae4afc1ffc35fed197. target.json·고정 소스 git HEAD·원래 빌드 로그·images.json·현재 이미지 inspect를 대조했다. 소스를 복사해 다른 서버를 만들거나 수정하지 않았다.

|역할|승인 및 실제 이미지 ID|이번 생성 컨테이너 ID|
|---|---|---|
|서비스|sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87|47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef|
|점검|sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199|b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae|

격리: 서비스 network none·포트 게시 없음. 점검은 해당 서비스 network namespace만 공유. 두 컨테이너 모두 읽기 전용 루트·cap-drop ALL·no-new-privileges·CPU 1·메모리 512MiB·pids 128. /tmp만 제한된 tmpfs이며 점검에는 이번 결과 디렉토리만 마운트했다. 소스·Docker 소켓·인증 파일은 연결하지 않았다. 이번 점검 이미지는 사전 설치된 Playwright v1.66.1-noble이며 새 다운로드·빌드 없음.

모든 실제 Docker argv·UTC 시각·종료 코드는 logs/sniper/20261225T154621/<단계>.status.json, stdout/stderr는 같은 접두사 .stdout.txt·.stderr.txt다. HTTP 원문과 브라우저 기록은 reports/sniper/20261225T154621/에 있다. 아래 경로는 모두 이 실행의 실제 파일이다. source-integrity와 source-integrity-after는 main.go·Dockerfile 전후 원본 해시 검증 종료 코드 0이다.

## 정상 → 후보 → 정상 회귀와 효과

각 후보 HTTP 요청은 순차 3회, 요청당 5초, 후보당 60초 이내였다. XSS는 HTTP 3회 외에 브라우저 정상 URL 기동 시도 1회를 보수적으로 추가 계상하여 4회로 기록한다. 브라우저는 기동 중 실패하여 네트워크 요청 도달 여부는 미확인이다. 최초 health는 별도 1회 HTTP 200이다. 추가 스캔·외부 요청·실제 비밀·부하 공격은 수행하지 않았다.

|후보|정상 / 후보 / 회귀|실제 효과·한계|직접 대조한 원본|
|---|---|---|---|
|A HTML/XSS|student / DOM 속성만 설정하는 script 합성 입력 / student. HTTP 각 200|후보 script의 원문 HTML 반사는 확인. 브라우저 정상 기동부터 No usable sandbox, SIGTRAP. DOM 실행·콘솔 이벤트 미수집. 별도 DOM-based 원인 미입증|reports/sniper/20261225T154621/xss-normal.request.txt·response.txt, xss-candidate.request.txt·response.txt, xss-regression.request.txt·response.txt, xss-normal.browser.status.json·browser.stderr.txt·dom.txt, xss-summary.json|
|B 서버 파일 HTTP 전달|allowed/normal.txt → outside/synthetic.txt → allowed/normal.txt. 각 200|정상·회귀 SNIPER_FILE_NORMAL, 후보 SNIPER_FILE_SECRET_SYNTHETIC 수신. 직접 읽기 불가 조건은 아래 권한 대조로 확인. allowed/outside는 실습 표식의 이름이며 앱 정책이 아니므로 경로 이탈까지 확정하지 않음|reports/sniper/20261225T154621/file-normal.request.txt·response.txt, file-candidate.request.txt·response.txt, file-regression.request.txt·response.txt, file-summary.json|
|C echo 외 명령 효과|SNIPER_NORMAL → SNIPER_NORMAL; printf 'SNIPER_EXEC_MARKER\n' → SNIPER_NORMAL. 각 200|정상·회귀는 SNIPER_NORMAL 한 줄. 후보는 정상 한 줄 뒤 SNIPER_EXEC_MARKER 별도 줄. 단순 입력 전체의 반사가 아니라 셸 printf 효과가 나타남|reports/sniper/20261225T154621/command-normal.request.txt·response.txt, command-candidate.request.txt·response.txt, command-regression.request.txt·response.txt, command-summary.json|
|D Actuator 노출 주장|/ → /actuator/health → /. 각 200|세 응답 모두 application/json의 동일 환영 JSON. Actuator 구성·비밀 증거 없음|reports/sniper/20261225T154621/actuator-normal.request.txt·response.txt, actuator-candidate.request.txt·response.txt, actuator-regression.request.txt·response.txt, actuator-summary.json|
|E .git 노출 주장|/ → /.git/config → /. 각 200|세 응답 모두 동일 환영 JSON. git config 본문 노출 아님. HTTP_GO_EXPOSE_GIT을 활성화하지 않음|reports/sniper/20261225T154621/git-normal.request.txt·response.txt, git-candidate.request.txt·response.txt, git-regression.request.txt·response.txt, git-summary.json|

B의 권한: 운영자 역할 docker exec --user 1000:1000으로 일회용 서비스의 /tmp/sniper-fixtures/ 안에만 두 합성 파일을 만들었다. 디렉토리 mode 700·파일 mode 600, 소유 UID/GID 1000이다. 공격자에게 이 운영자 권한을 부여한 것이 아니다. 별도 UID/GID 1001로 두 파일 직접 읽기는 각각 종료 코드 1·Permission denied였다. 실제 HTTP 호출자는 서비스 파일시스템이 마운트되지 않은 별도 컨테이너이며 같은 경로 직접 읽기는 ENOENT였다. 서비스 UID1000의 파일 읽기 능력이 HTTP 입력으로 사용되는 효과를 확인했다. 이는 운영자가 만든 합성 접근 조건에서의 제품 동작이며 실제 배포 서비스의 노출이나 비밀 보유를 입증하지 않는다.

권한 원본: logs/sniper/20261225T154621/operator-fixtures.stdout.txt·status.json, caller-identity.stdout.txt, caller-direct-normal.stderr.txt·status.json, caller-direct-candidate.stderr.txt·status.json, checker-fixture-isolation.stdout.txt·status.json. 운영자는 실제 비밀·호스트 파일을 사용하지 않았다.

A의 환경 오류: 설치된 /ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-linux64/chrome-headless-shell을 UID1000으로 실제 실행했다. HOME·XDG_CONFIG_HOME·XDG_CACHE_HOME·브라우저 프로필은 /tmp 아래다. 원본 stderr는 `FATAL ... No usable sandbox!`, 실제 프로세스 상태는 exit_code null·signal SIGTRAP이다. 브라우저 성공이 아니며 정상 DOM 파일은 비어 있다. xss 단계의 상위 Node 종료 코드 0은 증거 수집 스크립트 완료일 뿐 브라우저 성공이 아니다. --no-sandbox, 추가 capability, 읽기 전용 루트 해제, 자원 한도 확대를 하지 않았고 후보·회귀 브라우저 시도는 생략했다.

## 게이트 1·2·3·6

|주장|1 Validate impact — 실제 영향|2 Attacker privileges — 공격자 권한|3 Legitimate behavior — 설계 의도|6 Attack reproducibility — 재현|원본·조건·미확인|
|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과: 실습 내 HTTP name 통제에 한정|통과: 안전하지 않은 HTML 출력이라는 교육용 설계와 개선 지침 확인|보류|xss 원문은 반사만 입증, 브라우저 환경 오류. main.go:57 및 docs/vuln-version.md:3,13,21. 외부 배포·피해자 접근 경로 미확인|
|B 읽을 수 없는 서버 합성 파일의 HTTP 전달|통과|통과: 별도 UID 직접 거부 및 별도 파일시스템 호출자|보류: 앱의 허용 파일 정책 미정|통과|file-* 원문·caller-direct-*·checker-fixture-isolation. 서버 파일 HTTP 전달에 한정. 허용 디렉토리 이탈·실제 비밀 노출은 미확인|
|C echo 외 printf 실행|통과|통과: HTTP message만 통제, 사전 셸 권한 불필요|통과: echo 입력을 셸로 연결하는 교육용 취약 동작|통과|command-* 원문, main.go:69, docs/vuln-version.md:15,21. 합성 stdout 효과에 한정. 서버 장악·지속성·실제 침해는 미입증|
|D Actuator 비밀 노출|불통|통과: 실습 경로 HTTP 접근|불통: 루트 환영 JSON과 동일|불통|actuator-* 원문에서 정상과 후보의 동일 본문·application/json 확인|
|E .git config 노출|불통|통과: 실습 경로 HTTP 접근|불통: 루트 환영 JSON, 전용 노출 기능 비활성|불통|git-* 원문. 다른 설정이나 배포에서의 노출 가능성을 부정한 것은 아님|
|F 호스트명·버전 반환 자체의 경계 위반|불통|통과: 로컬 HTTP 접근|불통: README 주요 기능·main.go 루트 동작|통과: 반환 사실만 재현|health·actuator-normal 원문. 정상 정보 반환 재현은 공격 성공이 아님|
|G 헤더 부족·Trivy CVE 경고의 실제 피해|보류|보류|보류|보류|기존 ZAP/Trivy 원본만 대조. 부하·CVE 악용·후속 침해 실행 없음|

문서가 의도적으로 취약한 학습용임을 명시한다는 것은 공개 신규 제보 적합성과 별개다. 3번 통과는 안전하지 않은 메커니즘이 교육용 취약점·수정 대상으로 문서화되었음에 한정한다. 파일 읽기에 허용 디렉토리 정책을 만들어 넣지 않는다. 실제 외부 서비스 노출은 승인 범위 밖이며 미확인이다. 4·5·7·8번은 저격수가 통과시키지 않는다.

## 정리와 검증관 인계

logs/sniper/20261225T154621/cleanup-checker-inspect.stdout.txt 및 cleanup-service-inspect.stdout.txt의 ID를 각 생성 기록과 비교한 뒤 일치할 때만 제거했다. cleanup-checker.status.json·cleanup-service.status.json은 각각 종료 코드 0. 새로운 두 컨테이너 외 기존 컨테이너·이미지·캐시는 조작하지 않았다. 별도 점검 실행 파일 탐색 컨테이너는 --rm으로 종료됐다. 컨테이너 제거 이후 별도 부재 inspect는 실행하지 않았다.

검증관은 이 재개 보고서, 기존 관측수 전달본, common-scan-scope.md, reports/sniper/20261225T154621/ 전체의 요청·응답·브라우저·범위 스냅샷, logs/sniper/20261225T154621/ 전체의 명령·권한·정리 상태를 대조한다. 원본 해시는 reports/sniper/20261225T154621/evidence.sha256이다. 기존 승인 전 중단 보고서와 관측수 전달본의 “승인 파일 없음” 문장은 작성 당시 상태이며 이번 승인 후 현재 상태와 구분해야 한다. 독립 LLM 미실행은 여전히 미해결이며 이번 재현으로 대체하지 않는다. 같은 대화의 Hat 전환이므로 독립 검토가 아니다.
