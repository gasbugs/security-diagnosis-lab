# 실습3 저격수 기존 증거 대조 결과 0.0.1

작성 역할: 저격수. 다음 역할: 검증관. 상태: 허용된 기존 증거 대조 완료, 미해결 게이트 유지.

정확한 입력은 `role-results/report-spotter-evidence-result-0.0.1.md`와 `role-results/report-sniper-review-0.0.2.md`다. 전자의 SHA-256은 `d5133e856552a83abf99d564feffbab5b5258c0880295bcfe417d01795ffd603`, 후자는 `899517056dd4acc87ffeb6dfb82ba15bedaab0fc841e9e2b9da84068801da91c`다. 다른 역할 판본을 새 시작 입력으로 선택하지 않았다.

`sniper-role.md`, `common-document-criteria.md`, `common-security-gates.md`, `common-scan-scope.md`, `source/AGENTS.md`를 읽었다. 이번 사용자 제한이 저격수의 일반 재현 절차보다 우선한다. 로컬 연결 원본 읽기·해시 대조·이 새 보고서 저장만 수행했다. 컨테이너·빌드·스캔·Python·HTTP·브라우저·새 재현·외부 조회·발송은 수행하지 않았다. 아래 관측은 모두 과거 실행 기록이며 이번 실행 결과가 아니다.

대상은 gasbugs/http-go @ `63c4e90f432c04e79b5927ae4afc1ffc35fed197`다. `target.json`, `source/.git/HEAD`, `logs/sniper/20261225T154621/source-commit.stdout.txt`가 일치한다. 현재 main.go SHA-256 `76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1`, Dockerfile `d97a4047de3afad4b7f4054e22ff8b0234037a642d84a3683ef3ee99ac38b1fd`는 target.json과 일치한다.

과거 승인자 현재 대화 요청 사용자, 승인일 `2026-12-25T15:45:48.487292+09:00`, 상태 승인, 고정 대상·이미지·한도·허용 행위는 승인 스냅샷과 일치한다. common-scan-scope.md와 아래 S/approved-scope.md의 SHA-256은 모두 `36d42d8bf05f32606801374208c756284a4f807bf96217c5fddf9a8e9694ede4`다. 과거 승인은 이번 새 실행 허가로 사용하지 않았다.

이하 S는 `reports/sniper/20261225T154621/`, L은 `logs/sniper/20261225T154621/`라는 정확한 경로 접두사다. 서비스 이미지 `sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87`, 점검 이미지 `sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199`를 승인·기존 inspect의 Image와 대조했다. images.json은 초기 목록이며 점검 이미지의 현재 상태 증거로 대신하지 않았다.

## 게이트 1·2·3·6

|대상 주장|1 실제 영향|2 공격자 권한|3 설계 의도|6 재현 검증|
|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과: name 통제|보류|보류|
|B 호출자가 직접 읽지 못하는 합성 파일 HTTP 수신|통과|통과: path 통제|보류|통과|
|C echo 외 고정 printf 실행|통과|통과: message 통제|보류|통과|
|D Actuator 비밀 노출|불통|통과: HTTP 경로 통제|불통|불통|
|E .git config 노출|불통|통과: HTTP 경로 통제|불통|불통|
|F 호스트명·버전 반환 자체의 보안 피해|불통|통과: HTTP 접근|불통|통과: 반환 사실만|
|G 헤더·Trivy 개별 CVE의 실제 피해|보류|보류|보류|보류|

각 통과는 기존 격리 조건·표시한 효과에 한정한다. 외부 운영 서비스의 접근 가능성은 미확인이다. G는 입력이 경고와 실제 피해를 구분하며 추가 악용 원본을 제공하지 않으므로 승격할 근거가 없다. 이번에는 G의 개별 스캐너 항목을 새로 검증하거나 수치를 재집계하지 않았다.

### 실제 관측·원본·이유

- A: S/xss-normal.request.txt·response.txt, xss-candidate.request.txt·response.txt, xss-regression.request.txt·response.txt를 읽었다. 후보 script 원문은 HTML에 반사된다. `source/main.go:55~57`도 name 직접 삽입과 일치한다. 그러나 S/xss-normal.browser.status.json은 정상 URL부터 `exit_code: null`, `signal: SIGTRAP`, `dom_marker: false`다. browser.stderr.txt는 `No usable sandbox!`, normal.dom.txt는 매니페스트상 빈 파일 해시다. S/xss-summary.json은 나머지 브라우저 시도 생략을 명시한다. 정상 DOM도 얻지 못한 환경 오류이므로 브라우저 실행을 불통으로 단정하거나 HTML 반사를 실행 성공으로 바꾸지 않는다. 후보·회귀 브라우저 원본은 미실행이다.
- B: S/file-normal/candidate/regression.request.txt 및 각각 response.txt는 정상·회귀 `SNIPER_FILE_NORMAL`, 후보 `SNIPER_FILE_SECRET_SYNTHETIC` 수신을 보인다. `source/main.go:59~66`의 os.ReadFile과 일치한다. L/operator-fixtures.stdout.txt는 운영자 UID1000·디렉토리700·파일600, caller-identity.stdout.txt는 UID1001이다. caller-direct-normal/candidate.stderr.txt 및 status.json은 직접 cat의 `Permission denied`·종료1, checker-fixture-isolation.stdout.txt는 `ENOENT`다. fixture 생성 권한을 HTTP 호출자 권한으로 대입하지 않는다. 호출자는 HTTP path만 통제하는 격리 조건에서 서버가 읽을 수 있는 합성 파일을 받았다. allowed/outside는 운영자 fixture 이름이며 앱 허용 디렉토리 정책은 미확인이다. 실제 비밀 유출·정책상 경로 이탈로 확대하지 않는다.
- C: S/command-normal/candidate/regression.request.txt 및 각각 response.txt를 대조했다. 정상·회귀는 `SNIPER_NORMAL` 한 줄, 후보는 그 다음 별도 `SNIPER_EXEC_MARKER` 줄이다. `source/main.go:68~75`의 `sh -c`와 echo 문자열 연결, S/probe.js의 고정 printf 입력에 부합한다. 단순 입력 반사와 별도 printf stdout을 구분한다. 장악·지속성·외부 통신 효과는 증명하지 않는다.
- D/E: S/actuator-normal/candidate/regression.request.txt·response.txt와 git의 같은 6개 파일에서 후보 `/actuator/health`, `/.git/config`가 정상 `/`와 동일한 `application/json` 환영 본문을 반환한다. `Welcome! 47822bea4b9f`, `spotter-lab`이며 Actuator 비밀·git config 본문이 아니다. `source/main.go:26~47,53,78~80`의 루트 핸들러와 조건부 git 경로에 부합한다. 이 고정 설정의 주장 1·3·6 불통을 보존한다.
- F: S/health.response.txt의 호스트명·버전 반환은 `source/README.md:6`의 주요 기능, `source/main.go:33~45`와 일치한다. 반환 사실의 재현과 보안 피해의 부정을 구분한다.
- A/B/C 설계: `source/main.go:54`, `source/docs/vuln-version.md:3,13~15,21`은 의도적 교육 예제·운영 금지·수정 방향을 명시한다. 이 문서가 실제 배포의 허용 경계나 파일 정책을 제공하지는 않는다. 따라서 기술적 효과 1·6과 별개로 3 보류를 유지한다. 문서 SHA-256은 `9334d64a2b524c1e80ae267ccdd513672a07897e61a3a08bddbf998e659a25dd`다.

S/probe.js는 읽기만 했다. L/health,file,command,xss,actuator,git.status.json에서 과거 실제 argv가 점검 컨테이너의 node /results/probe.js와 각 kind였음을 확인했다. 과거 건강 확인은 2026-12-25T06:47:59Z, 후보 그룹은 06:48:00~01Z이며 상위 종료 코드는 모두0이다. xss 상위0은 브라우저 성공이 아니다. S의 각 summary는 file/command/actuator/git 각3요청, xss 4계수(HTTP3 및 정상 브라우저 시도1)를 기록한다. probe는 요청5초·그룹60초·10회 제한을 포함한다.

## 무결성·격리·정리

S/evidence.sha256의 로컬 `sha256sum -c --quiet` 대조는 종료0이었다. 매니페스트 자체 SHA-256은 `fa304c16c3fe41d941ca5f73377b516317d25318328afd3ba15f0ca5d286dd58`이다. 직접 계산한 핵심 파일 해시는 아래와 같다.

|기존 파일|SHA-256|
|---|---|
|S/file-candidate.response.txt|fd726e81ec1dae21b1653a10f63213455f164e767c5a38d4f33dbb471ff323b2|
|S/command-candidate.response.txt|a4ea5c79dd0d2c3d34c667aa3b2e20928f519455d1ec0865b1bedae603d8aa71|
|S/xss-normal.browser.status.json|89cd2f80a142a60ffe8df6aefea9772447d03d5f066dbd2c6382af4267b980ca|

L/inspect-service/checker.stdout.txt의 기존 설정은 서비스 network none, 점검의 서비스 namespace 공유, 포트 미공개, 읽기 전용 root, cap-drop ALL, no-new-privileges, 각각 CPU1·512MiB·pids128이다. 서비스 mount 없음, 점검 mount는 S→/results다. Docker socket mount는 없다. 브라우저 HOME·XDG 및 프로필은 /tmp 아래다. 이는 과거 설정 증거이며 현재 컨테이너 확인을 수행한 것이 아니다.

S/service-container.id의 `47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef`, S/checker-container.id의 `b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae`가 각각 inspect 및 L/cleanup-service/checker-inspect.stdout.txt와 일치한다. cleanup-service/checker.status.json은 각 종료0이다. 제거 후 별도 부재 inspect는 미수집으로 보존한다. L/source-integrity-after.stdout.txt는 main.go와 Dockerfile OK다. 이번 자원 생성·정리는 없다.

## 나머지 판정과 미해결

4·5·7·8은 이번 담당 게이트 재평가나 외부 조사를 하지 않았다. 지정 입력의 4 전체 보류, 5 A/B/C/G 보류·D/E/F 불통, 7 전체 보류, 8 A/B/C 신규성 불통·D/E/F/G 보류를 승격 없이 전달한다. 공개 교육용 소스의 기술적 효과를 신규 CVE로 쓰지 않는다. 이번 Hat 전환은 별도 독립 세션·점수 증거가 아니다.

|미해결|필요 범위·담당·승인|
|---|---|
|A 실제 브라우저 실행|저격수의 정상·후보·회귀 DOM/콘솔·URL 원본 필요. 현재 새 실행 금지. 별도 현재 승인과 격리 한도 준수가 필요하며 격리 완화로 보류를 지우지 않음|
|A/B/C 실제 배포 경계 및 B 파일 정책|저격수의 문서·배포 정책 근거 대조 필요. 현재 연결 원본만으로 미확인. 추가 자료 접근 범위를 먼저 승인받아야 함|
|G 경고별 피해·권한·도달성|저격수의 개별 효과 증거 필요. 이번 추가 악용·부하·스캔 불가. 필요한 대상·행위·한도를 특정한 별도 승인 필요|
|공식 접수 정책·나머지 중복·심각도|해당 후속 담당의 최신 공식 자료 대조 필요. 외부 조회는 현재 금지. FIRST 근거 SOURCE_UNAVAILABLE, CVSS v3.1 점수·벡터 미확정, v4 미평가 유지|
|독립 LLM·7 독립 검토|별도 허용 실행 환경 및 작성자와 분리된 새 세션·점수·감점 근거 필요. 현재 미실행·보류. 인증자료 탐색이나 추가 에이전트 생성 없음|
|정리 후 부재·초기 보조 로그|입력의 미수집 한계 유지. 이번 상태 조회로 보충하지 않음|

필수 두 입력과 1·2·3·6 대조에 필요한 연결 원본은 존재했다. 범위 위반·입력 오류 중단 사유는 발견하지 않았다. 새 보고서 저장 이외 기존 파일을 변경하지 않았다.

## 공통 문서 기준

|기준|판정|문장·원본·이유|
|---|---|---|
|원본 일치|충족|게이트 표·실제 관측은 S 요청/응답과 L 권한/환경 status에 직접 대조. 과거 실행과 이번 대조 구분|
|근거 추적|충족|정확한 두 입력·해시·S/L 접두사·파일명·소스 행·핵심 응답 해시 연결|
|추정 구분|충족|B 파일 수신·C printf 효과·A 반사 및 브라우저 미확인·D/E 환영 JSON·F 정상 기능 구별|
|누락 표시|충족|정책·외부 배포·브라우저·독립 검토·공식 근거·미수집 정리를 담당/범위/승인과 함께 명시|

자체 문서 점검상 전달본 검토 통과이며 실제 취약점 전체 확정·새 재현 성공·독립 검토 통과·외부 제보 승인을 뜻하지 않는다. 검증관은 이 보고서와 지정 입력 및 연결 원본을 대조하고 불통·보류를 보존해야 한다.
