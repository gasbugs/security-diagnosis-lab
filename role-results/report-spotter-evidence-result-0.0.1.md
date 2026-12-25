[전달 정보]
작성 역할: 관측수
다음 역할: 저격수
원본 자료: 지정된 실습2 최종 0.0.2 보고서 3개 및 이에 연결된 source/·reports/·logs/·대상·승인 메타 파일을 직접 대조한 로컬 기존 증거
판본: 1

[검사 대상]
실습3 시작 전달본. 대상은 gasbugs/http-go, 커밋 63c4e90f432c04e79b5927ae4afc1ffc35fed197이며 target.json, 현재 source HEAD, logs/sniper/20261225T154621/source-commit.stdout.txt가 일치한다. 분석 소스는 main.go 1개다. source/AGENTS.md를 읽고 적용했다.

정확한 시작 입력은 role-results/report-spotter-handoff-0.0.2.md, role-results/report-sniper-review-0.0.2.md, role-results/report-verifier-review-0.0.2.md다. 이전 판본은 위 입력에 기록된 이력으로만 취급하고 별도 판본을 선택하거나 결론을 합성하지 않았다. 최초 도구 실행 ID는 20261225T145244, 승인 후 제한 재현 ID는 20261225T154621이다.

서비스 이미지는 http-go-spotter:20261225T145244 / sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87, 점검 이미지는 mcr.microsoft.com/playwright:v1.66.1-noble / sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199이다. images.json은 최초 관측수 시점 목록이며 점검 이미지는 승인 스냅샷 및 기존 inspect 원본에 연결된다. 과거 동적 대상은 격리 서비스의 http://127.0.0.1:8080이었다.

이번 수행 범위는 기존 로컬 파일 읽기·해시 대조와 이 새 보고서 저장뿐이다. 과거 승인은 이번 새 실행 허가가 아니다. 새 컨테이너·재현·스캔·빌드·Python·외부 조회·발송은 수행하지 않았다.

[결과 요약]
다음은 기존 실행의 상태이며 이번 재실행 결과가 아니다. 경고를 확정 취약점 수로 합산하지 않는다.

|도구|기존 상태·종료 코드|직접 대조한 결과·한계|
|---|---|---|
|Trivy SBOM|완료·0|components 104개|
|Trivy 취약점|완료·0|OS 76, Go 바이너리 78, 총 154항목·고유 ID 120개. 개별 피해·도달성 미확인|
|Semgrep|완료·0|42규칙·main.go 1파일·1경고, errors []|
|CodeQL|DB 생성·분석 각0|보안 확장 쿼리 3경고|
|독립 LLM|미실행·종료 코드 없음|reports/llm/not-run.md에 필수 환경 변수 미제공. 인증 파일을 탐색하지 않음|
|Nuclei 문법 검사|완료·0|문법 검증이며 서비스 공격 성공과 구분|
|Nuclei 탐지|완료·0·경고 동반|JSONL 1일치. b 태그 HTTP 반사만 확인|
|ZAP Baseline|WARN·2|3종·7인스턴스, FAIL-NEW 0|
|ZAP 제한 Full|WARN·2|6종·9인스턴스, FAIL-NEW 0. 40012/40026을 독립 XSS 2건으로 확정하지 않음|

실습2 제한 재현의 최종 관측은 합성 파일 HTTP 수신과 고정 printf 출력이다. XSS는 script 원문 반사까지만 확인됐고 브라우저는 정상 입력부터 환경 오류였다. Actuator 비밀·.git config 노출 주장은 이번 설정의 실제 응답과 맞지 않았다. 호스트명·버전 반환은 정상 기능이다.

검증관 0.0.2의 최종 게이트를 아래와 같이 유지한다. 1 실제 영향, 2 공격자 권한, 3 설계 의도, 4 제보 대상·경로, 5 심각도, 6 재현, 7 독립 검토, 8 공개 중복 순서다.

|대상 주장|1|2|3|4|5|6|7|8|
|---|---|---|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과|보류|보류|보류|보류|보류|불통|
|B 직접 읽지 못하는 합성 파일 HTTP 수신|통과|통과|보류|보류|보류|통과|보류|불통|
|C echo 외 고정 printf 실행|통과|통과|보류|보류|보류|통과|보류|불통|
|D Actuator 비밀 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|E .git config 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|F 호스트명·버전 반환 자체의 보안 피해|불통|통과|불통|보류|불통|통과：반환 사실만|보류|보류|
|G 헤더·Trivy 개별 CVE의 실제 피해|보류|보류|보류|보류|보류|보류|보류|보류|

1·2·6의 실제 관측과 원본은 아래 근거표에 연결한다. A는 name, B는 path, C는 message, D/E는 HTTP 경로를 호출자가 통제하는 격리 조건이다. F는 HTTP 접근만 필요하다. 실제 외부 배포의 접근 조건은 미확인이다. G는 도구 경고 외 공격 권한·피해가 미확인이다.

3번의 A/B/C 보류는 교육용 의도와 실제 배포 보안 약속의 차이 때문이다. source/docs/vuln-version.md:3,13~15,21이 의도적 예제와 운영 금지·수정 방향을 명시한다. B의 allowed/outside는 운영자 fixture 이름이며 앱 정책이 아니다. D/E는 후보가 루트 환영 JSON이므로 노출 주장에 대한 설계·효과가 성립하지 않는다. F는 README:6의 주요 기능이다.

4번은 모든 후보에서 최신 공식 접수 정책·접수 경로·실제 배포 미확인으로 보류다. 5번의 A/B/C/G는 영향 또는 심각도 전제가 부족하고 FIRST 공식 계산 근거는 SOURCE_UNAVAILABLE이다. CVSS v3.1 점수·벡터 미확정, v4 미평가다. D/E/F는 주장한 피해가 뒷받침되지 않아 해당 심각도 주장이 불통이다.

7번은 실습2 기록상 같은 대화의 Hat 전환이며 별도 독립 세션·점수가 없어 전부 보류다. 이번 전달본 작성도 이를 해결하지 않는다. 8번의 A/B/C는 공개 교육용 문서가 같은 원인·경로·소스 위치를 명시하므로 신규 발견 관점에서 불통이다. 기술적 효과를 부정하는 판정은 아니다. 최신 GHSA·CVE·이슈·PR 전수 조사는 미수행이며 D/E/F/G는 조사 부족으로 보류다.

[원본 근거]
경로는 진단 디렉토리 기준이다. 아래 S는 reports/sniper/20261225T154621/, L은 logs/sniper/20261225T154621/의 정확한 접두사다. normal/candidate/regression은 각각 별도 파일명이며 발췌 범위는 요청 줄·응답 헤더/본문·명시한 JSON 필드·지정 소스 행이다.

|주장|직접 대조한 원본·규칙·행|짧은 인용과 한계|
|---|---|---|
|HTML 경고|reports/semgrep/results.json results[0]/errors/paths, reports/codeql/results.sarif results/locations; main.go:57|go.lang.security.injection.raw-html-format.raw-html-format 및 go/reflected-xss, `fmt.Fprintf`|
|파일 경고·수신|CodeQL go/path-injection main.go:60; S의 file-normal/candidate/regression.request.txt 및 .response.txt; L의 caller-identity.stdout.txt, caller-direct-normal/candidate.stderr.txt 및 .status.json, operator-fixtures.stdout.txt, checker-fixture-isolation.stdout.txt|`os.ReadFile`; UID1001·직접 cat 종료1·`Permission denied`, 운영자 UID1000 mode600, 별도 호출자 파일시스템 `ENOENT`. 후보 본문 `SNIPER_FILE_SECRET_SYNTHETIC`, 정상·회귀 `SNIPER_FILE_NORMAL`|
|명령 경고·효과|CodeQL go/command-injection main.go:69; S의 command-normal/candidate/regression.request.txt 및 .response.txt|`sh`, `-c`, `echo ` 연결. 후보는 SNIPER_NORMAL 다음 별도 `SNIPER_EXEC_MARKER` 줄, 정상·회귀는 정상 줄만. 장악·지속성 증거 아님|
|XSS 실행 미확인|S의 xss-normal/candidate/regression.request.txt 및 .response.txt, xss-normal.browser.status.json, xss-normal.browser.stderr.txt, xss-normal.dom.txt|script 반사; `No usable sandbox!`, `SIGTRAP`, exit_code null, DOM 0바이트. 후보·회귀 브라우저 실행 원본 없음|
|Actuator/.git 주장 불성립|S의 actuator-normal/candidate/regression 및 git-normal/candidate/regression 각각 .request.txt/.response.txt; main.go:26~47,53,78~80|후보 `/actuator/health`, `/.git/config`와 정상 `/` 모두 `application/json`, `Welcome! 47822bea4b9f`, `spotter-lab`. 전용 .git 경로는 환경 변수 조건부|
|호스트명·버전 정상 기능|source/README.md:6, main.go:33~45, S의 health.response.txt|`컨테이너 호스트명과 버전을 포함한 JSON 환영 메시지`|
|Trivy 수치|reports/trivy/sbom.cdx.json components, vulnerabilities.json Results[*].Target/Class/Type/Vulnerabilities|ubuntu 22.04 76항목·usr/src/app/main 78항목. 고유 VulnerabilityID 120|
|Nuclei 반사|reports/nuclei/results.jsonl template-id/request/response/matcher-status|http-go-lab-html-reflection, `<h1>Hello <b>nuclei-lab-marker</b></h1>`|
|ZAP 경고 한계|reports/zap/baseline.json 및 full.json site[].alerts; logs/zap-baseline.stdout.txt:72 및 zap-full.stdout.txt:125|Baseline 10038/10020/10021; Full 40026/40012/10038/10020/40042/10021. 40026 evidence 빈 문자열, 40042 evidence는 정상 환영 JSON|
|승인·격리·정리|common-scan-scope.md, S의 approved-scope.md, service-container.id, checker-container.id; L의 inspect-service/checker.stdout.txt, cleanup-service/checker-inspect.stdout.txt, cleanup-service/checker.status.json|승인자 현재 대화 요청 사용자·승인일 2026-12-25T15:45:48.487292+09:00. 격리 및 생성/제거 ID 일치, 제거 각0. 현재 새 실행 승인으로 확대하지 않음|

기존 도구 실제 argv·시각·종료 코드는 logs/의 trivy-sbom, trivy-vulnerabilities, semgrep-scan, codeql-create, codeql-analyze, nuclei-validate, nuclei-scan, zap-baseline, zap-full 각각 .status.json에 연결되며 종료 코드 필드를 직접 대조했다. Semgrep 42규칙은 logs/semgrep-scan.stderr.txt:6~7,15,19에 있다. 새 명령을 실행한 기록이 아니다.

SHA-256 연결: S의 evidence.sha256은 이번에 `sha256sum -c ... --quiet` 종료0으로 전체 일치를 확인했다. 매니페스트 자체 SHA-256은 fa304c16c3fe41d941ca5f73377b516317d25318328afd3ba15f0ca5d286dd58이다. S의 report-inputs.sha256은 당시 입력 계보이며 이전 판본을 이번 최종 판본으로 대체하지 않는다.

|직접 계산한 파일|SHA-256|
|---|---|
|role-results/report-spotter-handoff-0.0.2.md|2db0d9ec87e5216cf64bfb0307440930eb8e85c89d5d6d0c1c12c39933fbf30a|
|role-results/report-sniper-review-0.0.2.md|899517056dd4acc87ffeb6dfb82ba15bedaab0fc841e9e2b9da84068801da91c|
|role-results/report-verifier-review-0.0.2.md|8ed9a9f375898b31b83e8e9e05d2cc719e34aea8d0e2d0b9dedb8bc08d376471|
|source/main.go|76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1|
|source/Dockerfile|d97a4047de3afad4b7f4054e22ff8b0234037a642d84a3683ef3ee99ac38b1fd|
|source/README.md|83cf81540a0726b36e76e3feccc4c4d84af535723777dd2bac39b9860ef7f4e3|
|source/docs/vuln-version.md|9334d64a2b524c1e80ae267ccdd513672a07897e61a3a08bddbf998e659a25dd|
|common-scan-scope.md / S의 approved-scope.md|36d42d8bf05f32606801374208c756284a4f807bf96217c5fddf9a8e9694ede4|

주요 수신 증거의 SHA-256은 위 검증된 매니페스트로 연결된다. file-candidate.response.txt는 fd726e81ec1dae21b1653a10f63213455f164e767c5a38d4f33dbb471ff323b2, command-candidate.response.txt는 a4ea5c79dd0d2c3d34c667aa3b2e20928f519455d1ec0865b1bedae603d8aa71, xss-normal.browser.status.json은 89cd2f80a142a60ffe8df6aefea9772447d03d5f066dbd2c6382af4267b980ca이다. 모두 기존 파일이며 이번 재현 출력이 아니다.

[추정한 내용]
새로운 기술적 추정은 없음. 관측된 파일 수신·printf 효과를 실제 비밀 유출·서버 장악·운영 배포 공격 가능성·신규 CVE로 확대하지 않았다. 정적 경고와 브라우저 실행, 기능 반환과 보안 피해, 문서 품질과 게이트 통과를 구분한다.

[아직 확인하지 못한 사항]

|미해결|필요 증거·다음 담당·현재 허용 여부|
|---|---|
|A 브라우저 실행|저격수: 정상 기동 및 후보/회귀 DOM·콘솔 원본이 필요. 기존 환경 오류를 보류로 유지. 이번에는 재시도·격리 완화 금지, 새 실행은 별도 현재 승인 필요|
|독립 LLM 미실행|필수 실행 환경·단일 인증 파일 경로가 제공된 별도 실행 증거 필요. 인증자료 탐색 금지, 이번 실행 불가|
|B 앱 파일 정책·A/B/C 운영 경계|저격수: 허용 디렉토리 정책과 실제 배포 보안 약속 근거 필요. fixture 이름으로 채우지 않음. 현재 연결 원본만으로 미확인|
|4 접수 대상·경로 및 8 나머지 중복|저격수: 최신 공식 정책·공개자료 원인/경로/버전/영향 대조 필요. 이번 외부 조회 불가. A/B/C 신규성 불통 유지|
|5 심각도|저격수: 실측 영향·전제·공식 FIRST 계산 근거 필요. SOURCE_UNAVAILABLE 유지, 점수·벡터 미확정|
|7 독립 검토|작성자와 분리된 새 세션 원본·0~100점 및 감점 이유 필요. 현재 별도 세션·점수 없음. 이번 전달 작업으로 통과시키지 않음|
|G 경고별 피해·도달성|저격수: 각 경고별 영향·공격 전제 증거 필요. 추가 악용·부하·스캔은 이번 범위 밖|
|정리 후 부재 및 초기 보조 로그|제거 후 별도 inspect와 최초 보조 조회·세션 추출 개별 status, buildx 플러그인 확인은 입력 보고서상 미수집. 성공으로 보완하지 않음|

실습2 검증관의 문서 추가 수정 요구 없음과 전달본 검토 통과는 기존 판정이다. 이번 새 전달본은 다음 저격수의 검토 대상이며 외부 제보 승인이 아니다. 과거 실행에 대한 기록을 새 행동 허가로 사용하지 않는다.

[실행 오류와 한계]
브라우저 정상 프로세스는 SIGTRAP·exit_code null이고 DOM이 비어 있다. 상위 도구 종료0은 브라우저 성공이 아니다. Nuclei의 .nuclei-ignore 부재 오류 2회는 logs/nuclei-scan.stderr.txt:10~11에 남아 있으나 JSONL 반사 1일치는 존재한다. 독립 LLM의 실행 원본은 없고 미실행 사유 파일만 존재한다. 최초 Docker 접근 오류 및 보조 기록 누락은 지정 시작 보고서의 한계 기록으로 유지하며 이번에 재실행하지 않았다. 가변 이미지 태그로 과거 ID를 대체하지 않는다.

[환경과 정리]
기존 inspect 원본에서 서비스 network none, 점검은 해당 서비스 namespace 공유, 포트 게시 없음, 읽기 전용 루트, cap-drop ALL, no-new-privileges, 각각 CPU1·512MiB·pids128을 확인했다. 서비스 mount는 없고 점검 mount는 S를 /results로 연결한 증거 저장 경로다.

과거 서비스 생성 ID는 47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef, 점검 ID는 b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae다. S의 ID 파일과 L의 제거 직전 inspect ID가 일치하며 cleanup 각 종료0이다. 추가 부재 확인은 미수집이다. 이번에는 자원을 생성하거나 정리하지 않았다. 현재 source/main.go·Dockerfile 해시는 target.json과 일치하고 기존 source-integrity-after.stdout.txt의 두 파일 OK도 대조했다.

[공통 문서 기준 적용]

|기준|자체 판정|문장·원본 위치·이유|
|---|---|---|
|원본 일치|충족|[결과 요약] 수치는 Trivy/Semgrep/CodeQL/Nuclei/ZAP 원본 필드·기존 status와 대조했고 게이트는 검증관0.0.2 최종표와 일치한다|
|근거 추적|충족|[원본 근거]에서 지정 입력 해시·소스 규칙/행·응답/권한/브라우저 경로·검증된 evidence.sha256을 연결했다|
|추정 구분|충족|[추정한 내용] 및 B/C 효과·A 반사/환경 오류·D/E 정상 JSON·F 정상 기능·미확인 운영 전제를 구별했다|
|누락 표시|충족|[아직 확인하지 못한 사항]에 미실행·미수집·필요 증거·담당·현재 승인 범위를 명시했다|

필수 시작 입력과 직접 대조에 필요한 원본은 존재했다. 자체 품질 점검은 독립 검토나 게이트 승격이 아니다. 저격수에게는 기존 증거·불통·보류를 위 상태로 전달하며 새 실행과 외부 전송은 허용하지 않는다.
