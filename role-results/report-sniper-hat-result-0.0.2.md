# 실습3 저격수 결과 0.0.2

작성 역할: 저격수. 다음 역할: 검증관. 상태: 기존 원본 대조 완료, 새 재현 없음. 기존 0.0.1 및 원본 보존.

## 입력·범위·절차

정확한 입력은 `role-results/report-spotter-evidence-result-0.0.2.md`와 `role-results/report-sniper-review-0.0.2.md`이다. 연결된 source/·reports/·logs/·target.json·images.json·승인 원본만 읽었다. sniper-role.md, common-document-criteria.md, common-security-gates.md, common-scan-scope.md 및 source/AGENTS.md를 적용했다. 다른 실습3 역할 결과는 읽지 않았다.

대상은 gasbugs/http-go 커밋 `63c4e90f432c04e79b5927ae4afc1ffc35fed197`이며 target.json·logs/source-commit.stdout.txt가 일치한다. main.go SHA-256 `76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1`, Dockerfile `d97a4047de3afad4b7f4054e22ff8b0234037a642d84a3683ef3ee99ac38b1fd`를 직접 계산했다. 로그 build-target.status.json은 source를 빌드 컨텍스트로 APP_VERSION=spotter-lab을 지정한 buildx 명령·종료0을 기록하고 build-target.stderr.txt의 출력 이미지 ID는 images.json 및 기존 실행 inspect와 연결된다. 소스 복사나 monkeypatch 재현은 하지 않았다.

아래 R은 `reports/sniper/20261225T154621/`, L은 `logs/sniper/20261225T154621/`이다. 원본 요청·응답, probe.js, 요약 JSON, argv·시각·종료 코드·권한·inspect·정리 기록을 직접 대조했다. R/evidence.sha256 136개 및 R/report-inputs.sha256 6개를 현재 파일에 직접 계산하여 모두 일치했다. 해시 일치는 무결성 근거이며 효과 확정 자체가 아니다.

common-scan-scope.md와 R/approved-scope.md는 승인자 현재 대화 요청 사용자, 승인일 2026-12-25T15:45:48.487292+09:00, 상태 승인을 기록한다. 서비스 ID `sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87`, 점검 이미지 ID `sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199`는 실제 과거 inspect와 일치한다. 승인 문구는 미래 실행으로 확대되지 않는다고 명시한다. 이번 사용자 지시가 전달본의 이전 범위 인용보다 우선하지만, 기존 증거가 충분해 새 실행은 필요하지 않았다. 브라우저 실패 원본도 보류를 충분히 뒷받침하므로 재시도를 필수로 요구하지 않는다. 새 컨테이너·HTTP·브라우저·스캔·외부조회·발송은 전혀 실행하지 않았다. 새 실행 승인으로 임의 해석하거나 승인을 만들지 않았다.

기존 실행은 서비스 network none·포트 미공개, 점검 컨테이너는 서비스 namespace 공유, 두 컨테이너 CPU1·메모리512MiB·pids128·cap-drop ALL·no-new-privileges·읽기 전용 rootfs였다(L/inspect-service.stdout.txt, inspect-checker.stdout.txt). 점검 HOME·XDG 경로와 브라우저 프로필은 /tmp 아래다. 서비스에 호스트 마운트가 없고 점검에는 승인된 결과 디렉토리만 /results에 연결됐다. Docker 소켓은 없다. 정책 한도는 동시1·후보별10회·요청5초·후보60초이며 probe.js는 순차 요청과 한도를 구현한다. file/command 각3회, xss는 HTTP3회와 실패한 브라우저 시도1을 합산4로 기록한다. 실제 브라우저 서버 요청 도달 여부는 실패 기록만으로 단정하지 않는다.

## 1·2·3·6 직접 대조

|후보·대상 주장|1 실제 영향|2 공격자 권한|3 설계 의도|6 주장한 보안 효과 재현|
|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과: name HTTP 입력 통제|보류|보류|
|B 직접 읽지 못하는 합성 파일 HTTP 수신|통과|통과: path HTTP 입력 통제|보류|통과: 합성 파일 전달 조건 한정|
|C echo 이후 고정 printf 실행|통과|통과: message HTTP 입력 통제|보류|통과: 고정 표식 stdout 한정|
|D Actuator 비밀 노출|불통|통과: HTTP 경로 접근|불통|불통|
|E .git config 노출|불통|통과: HTTP 경로 접근|불통|불통|
|F 호스트명·버전 반환 자체의 피해|불통|통과: HTTP 접근|불통|불통: 피해 주장은 재현되지 않음|
|G 헤더·Trivy 개별 CVE 피해|보류|보류|보류|보류|

A: source/main.go:55~57 `fmt.Fprintf`와 R/xss-normal.request.txt·candidate.request.txt·regression.request.txt 및 각 response.txt를 대조했다. 정상·회귀는 `<h1>Hello student</h1>`, 후보는 DOM 속성을 바꾸려는 script 원문이 text/html에 반사된다. 이 사실은 실행 증거가 아니다. R/xss-normal.browser.status.json의 실제 chrome-headless-shell argv·정상 URL·/tmp/profile-normal·시작 06:48:00.296Z·종료 .813Z·exit_code null·SIGTRAP·dom_marker false를 확인했다. stderr는 `No usable sandbox!`, dom.txt는 빈 파일이다. 후보·회귀 브라우저는 환경 오류로 건너뛰었다. L/xss.status.json의 상위 node 종료0은 HTTP 수집·요약 저장 성공이며 브라우저 성공이 아니다. 별도 DOM-based 원인·실제 DOM 실행·콘솔 효과는 미확인이다. 격리를 완화하지 않는다.

B: source/main.go:60 `os.ReadFile`과 R/file-normal·candidate·regression의 request.txt·response.txt·json을 대조했다. 정상·회귀 path는 /tmp/sniper-fixtures/allowed/normal.txt, 후보 path는 /tmp/sniper-fixtures/outside/synthetic.txt이다. 각각 SNIPER_FILE_NORMAL → SNIPER_FILE_SECRET_SYNTHETIC → SNIPER_FILE_NORMAL을 HTTP text/plain으로 수신했다. L/file.status.json은 06:48:00.001352~.115942Z, `docker exec sniper-check-20261225T154621 node /results/probe.js file`, 종료0이다. L/operator-fixtures.stdout.txt는 운영자 UID1000·파일600·상위 디렉토리700이며, caller-identity.stdout.txt는 UID1001이다. caller-direct-candidate.status.json의 UID1001 cat은 종료1, stderr는 Permission denied다. checker-fixture-isolation.stdout.txt는 ENOENT다. 운영자만 만든 합성 파일을 HTTP 전용 호출자가 받았다는 제한된 효과와 권한 차이를 확인했다. 운영자 파일 생성·docker exec 권한을 공격자의 사전 권한으로 대입하지 않는다. allowed/outside라는 실험 이름은 앱의 허용 디렉토리 정책이 아니다. 경로 정책 위반·실제 비밀·운영 배포 노출은 확정하지 않는다.

C: source/main.go:69의 `sh -c`와 `echo ` 연결을 R/command-*.request.txt·response.txt에 대조했다. 정상·회귀 message=SNIPER_NORMAL은 한 줄만 반환하고, 후보는 `SNIPER_NORMAL; printf 'SNIPER_EXEC_MARKER\n'`을 전달하여 정상 줄 뒤 별도 SNIPER_EXEC_MARKER 줄을 반환한다. 단순 후보 문자열 반사와 다르다. L/command.status.json은 06:48:00.116048~.230413Z, `docker exec sniper-check-20261225T154621 node /results/probe.js command`, 종료0이다. 호출자는 HTTP message를 통제하며 사전 셸·관리자 권한을 요구하지 않는다. 고정 printf의 서버 명령 효과만 입증했고 파일 변경·셸 접속·지속성·서버 장악은 수행·입증하지 않았다.

A/B/C의 설계 3번: source/main.go:54와 source/docs/vuln-version.md:3,13~15,21은 의도적인 공개 교육 코드·운영 금지·수정 방향을 명시한다. 메커니즘 문서화는 확인되지만 운영 배포의 허용 경계·보안 약속은 미확인이다. 따라서 3번은 보류한다. 이 보류는 B/C의 제한된 실제 효과를 부정하지 않는다.

D/E: R/actuator-*.request.txt는 `/`→`/actuator/health`→`/`, R/git-*.request.txt는 `/`→`/.git/config`→`/`이다. 각 response.txt는 application/json의 같은 환영 본문이며 비밀·config가 없다. source/main.go:26~47,53의 catch-all 루트와 일치한다. .git 전용 기능은 78~80행의 HTTP_GO_EXPOSE_GIT=1 조건인데 기존 서비스 inspect Env에 해당 설정이 없다. 이번 조건에서 노출 주장은 불통이며 모든 다른 설정의 안전성을 일반화하지 않는다.

F: source/README.md 주요 기능은 컨테이너 호스트명·버전 JSON 반환을 명시한다. source/main.go:33~45와 R/health.response.txt·actuator-normal.response.txt는 `Welcome! 47822bea4b9f`, `spotter-lab` 반환을 확인한다. **정상 반환 사실의 재현은 통과지만, F의 보안 피해 주장에 대한 6번은 불통**이다. 정상 기능의 HTTP200·반환 사실을 피해 재현 통과로 재사용하지 않는다. 새로운 정보 경계 위반이나 후속 피해 원본은 없으며 1·3도 불통이다.

G: 헤더 경고·패키지 CVE 경고만으로 개별 도달성·공격 전제·피해가 입증되지 않는다. 새 부하·악용 실행을 하지 않았으며 1·2·3·6 보류를 유지한다.

## 나머지 게이트·실패·정리

4·5·7·8은 이번 담당 1·2·3·6의 성공으로 자동 통과시키지 않는다. 전달본의 4는 전 후보 보류(최신 공식 접수 경로 미확인), 5는 A/B/C/G 보류·D/E/F 불통, 7은 전 후보 보류(별도 세션 독립 검토·점수 없음)를 유지한다. CVSS v3.1 공식 FIRST 근거 SOURCE_UNAVAILABLE, 점수·벡터 미확정, v4 미평가다. 8은 A/B/C 불통(동일 교육 예제의 원인·경로·위치 공개), D/E/F/G 보류(포괄 공개 중복 조사 없음)를 유지한다. 공개 교육 예제를 신규 CVE로 주장하지 않는다. 이 문서는 같은 대화의 역할 검토이며 독립 검토 게이트를 충족하지 않는다.

기존 컨테이너 ID는 서비스 47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef, 점검 b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae이다. L/cleanup-*-inspect.stdout.txt는 제거 전 ID 확인 기록이며 제거 후 부재 확인이 아니다. L/cleanup-checker.status.json과 cleanup-service.status.json은 docker rm -f, 06:48:01.091830~.256243Z 및 .289932~.455202Z, 각각 종료0이다. 제거 후 별도 inspect 부재 원본은 미수집이다. 이번 생성 자원·정리 대상은 없다. source-integrity-after.stdout.txt도 두 소스 OK를 기록한다.

이번 로컬 대조 스크립트가 inspect JSON을 배열로 예상해 KeyError:0으로 한 번 종료1 했다. 원본은 객체였으며 다음 읽기에서 객체로 파싱해 두 inspect와 해시를 확인했다. 원본 수정·재현 실행·증거 효과 변경은 없다. 기존 브라우저 sandbox 실패, 독립 LLM 미실행, 앱 파일 정책·실배포·후속 침해·공식 심각도 근거·독립 검토 한계는 해결되지 않았다.

## 문서 기준·검증관 전달

|기준|판정|문장·원본·이유|
|---|---|---|
|원본 일치|충족|위 A~F의 실제 요청·응답·status·소스 직접 대조, F 반환과 피해 재현 분리|
|근거 추적|충족|R/L 정확한 기본 경로·후보 파일명·소스 행·규칙 연결 및 manifest 136/136·6/6 일치|
|추정 구분|충족|반사/브라우저·합성 수신/운영비밀·printf/장악·정상 반환/피해를 분리|
|누락 표시|충족|브라우저·배포 정책·공식 접수·심각도·독립 검토·제거 후 부재 확인 미수집 명시|

문서 자체 대조는 충족이며 검증관에게 전달 가능하다. 취약점 전체 확정이나 제보 승인이 아니다. 입력 SHA-256: 관측수 evidence-result `d46546c5daf9091997467a4da616de819b5cac211672c5580e634b4a312a4694`, 저격수 review `899517056dd4acc87ffeb6dfb82ba15bedaab0fc841e9e2b9da84068801da91c`. 검증관은 정확한 두 입력·이 결과·R/L 원본을 대조하고 F6의 피해 주장 불통과 반환 사실 통과의 분리를 확인한다. 보류를 없애기 위한 재시도는 필수 조건이 아니다. 필요한 새 실행이 생기면 그때 대상·커밋·이미지·행위·한도·이번 실행 승인을 확인하고 불명확할 경우 구체 범위의 사용자 승인을 기다린다.
