# 실습3 검증관 원본 대조 검토 0.0.1

작성 역할: 새 검증관 서브에이전트. 로컬 원본 대조·보고서 저장 완료. 종합 판정은 보류이며 전체 게이트 통과나 외부 제보 준비 완료가 아니다. 별도 codex exec 새 세션 요건은 관측된 실행 증거가 없어 충족으로 인정하지 않는다.

## 고정 입력과 범위

다음 네 파일을 직접 읽었고 이전 판정을 정답으로 사용하지 않았다. SHA-256은 이번 로컬 읽기에서 계산했다.

|고정 검토 파일·판본|SHA-256|
|---|---|
|role-results/report-spotter-evidence-result-0.0.1.md|d5133e856552a83abf99d564feffbab5b5258c0880295bcfe417d01795ffd603|
|role-results/report-sniper-hat-result-0.0.1.md|c4bf23d608f0da3c9b1d7552ea0d80095ad4285e664af848ae8936cc67e74197|
|role-results/report-disclosure-report-draft-0.0.1.md|595b2525a52a74fc84b66ddd2f0649187d84fc657b405a6575c1583eb60db964|
|role-results/report-verifier-review-0.0.2.md|8ed9a9f375898b31b83e8e9e05d2cc719e34aea8d0e2d0b9dedb8bc08d376471|

verifier-independent-role.md、common-document-criteria.md、common-security-gates.md、common-scan-scope.md、source/AGENTS.md를 읽고 적용했다. 이번 허용은 기존 로컬 자료 읽기·이 새 보고서 저장뿐이다. 컨테이너·빌드·스캔·Python·HTTP·브라우저·새 재현·외부 조회·발송·추가 서브에이전트·codex exec 실행은 없었다. 과거 승인은 새 실행 권한으로 사용하지 않았다. 인증자료·개인 설정·Codex 세션 저장소·캐시는 읽지 않았다.

target.json、source/.git/HEAD、logs/sniper/20261225T154621/source-commit.stdout.txt는 gasbugs/http-go @ 63c4e90f432c04e79b5927ae4afc1ffc35fed197로 일치한다. 직접 읽은 main.go는 분석 대상 Go 소스 1개다. main.go 해시 76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1, Dockerfile 해시 d97a4047de3afad4b7f4054e22ff8b0234037a642d84a3683ef3ee99ac38b1fd는 target.json과 일치한다.

이하 S=`reports/sniper/20261225T154621/`, L=`logs/sniper/20261225T154621/`다. common-scan-scope.md와 S/approved-scope.md를 직접 읽었다. 승인자 현재 대화 요청 사용자, 승인일 2026-12-25T15:45:48.487292+09:00, 상태 승인이며 두 파일 해시는 36d42d8bf05f32606801374208c756284a4f807bf96217c5fddf9a8e9694ede4로 같다. 서비스 이미지 sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87, 점검 이미지 sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199는 L/inspect-service.stdout.txt·inspect-checker.stdout.txt의 Image와 일치한다. images.json의 서비스 항목도 읽었으며 초기 이미지 목록을 현재 상태 조회로 쓰지 않았다.

필수 네 입력 및 후보 대조에 필요한 원본은 존재했다. 입력 오류나 이번 범위 이탈은 발견하지 않았다. 아래 미실행·미수집은 명시된 한계이며 필수 입력 파일 누락과 구별한다.

## 직접 읽은 원본과 관측

정상·후보·회귀의 각 이름은 별도 실제 파일이다. 예를 들어 S/file-normal.request.txt, file-candidate.request.txt, file-regression.request.txt 및 각각의 response.txt를 모두 읽었다. command/xss/actuator/git도 같은 여섯 파일씩 읽었다. 요청 txt는 probe.js가 작성한 전송 정의이며 패킷 캡처가 아니다. 응답 txt·JSON/status·권한 stdout/stderr는 과거 실행 원본이고, 이번 해시·집계는 기계적 대조이며 게이트 해석은 검증관 판단이다.

|후보|관측·원본·짧은 근거|한계|
|---|---|---|
|A 브라우저 XSS 실행|source/main.go:55~57, S/xss-candidate.response.txt에서 script 원문 반사. 정상·회귀는 Hello student. S/xss-normal.browser.status.json은 exit_code null, SIGTRAP, dom_marker false. stderr는 No usable sandbox!; normal.dom.txt는 직접 길이 확인 결과 0바이트. xss-summary.json은 나머지 브라우저 시도 생략 명시|HTTP 반사만 확인. 후보·회귀 브라우저 실행 없음. 상위 L/xss.status.json 종료0을 브라우저 성공으로 해석하지 않음|
|B 직접 읽지 못하는 합성 파일 HTTP 수신|main.go:59~66 os.ReadFile; S/file-candidate.response.txt 본문 SNIPER_FILE_SECRET_SYNTHETIC, 정상·회귀 SNIPER_FILE_NORMAL. L/operator-fixtures.stdout.txt UID1000·디렉토리700·파일600; caller-identity.stdout.txt UID1001; caller-direct-normal/candidate.stderr.txt Permission denied 및 각각 status 종료1; checker-fixture-isolation.stdout.txt ENOENT|운영자가 생성한 파일과 HTTP 호출자의 권한 분리 확인. 실제 비밀·운영 배포·앱 허용 경로 정책 미확인. allowed/outside는 fixture 이름|
|C echo 외 고정 printf 실행|main.go:68~75의 sh -c 연결; S/probe.js의 고정 printf와 command-candidate.request.txt가 일치. 후보 응답은 SNIPER_NORMAL 다음 별도 SNIPER_EXEC_MARKER 줄; 정상·회귀는 정상 한 줄|고정 출력 효과만 입증. 서버 장악·지속성·외부 통신 미입증|
|D Actuator 비밀 노출|S/actuator-candidate.request.txt는 /actuator/health. 후보·정상·회귀 response.txt 모두 application/json, Welcome! 47822bea4b9f 및 spotter-lab. main.go:26~47,53 루트 핸들러와 부합|비밀 본문 없음. 이 고정 설정의 노출 주장 불성립; 다른 배포까지 일반화하지 않음|
|E .git config 노출|S/git-candidate.request.txt는 /.git/config. 후보·정상·회귀 모두 같은 환영 JSON. main.go:78~80의 전용 노출은 환경변수 조건부; 기존 서비스 inspect Env에도 해당 활성화 변수 없음|git config 본문 없음. 다른 설정까지 안전하다고 주장하지 않음|
|F 호스트명·버전 반환 자체의 보안 피해|S/health.response.txt의 환영 JSON과 source/README.md:6의 주요 기능, main.go:33~45가 일치|반환 사실은 재현됐지만 그 자체의 보안 피해는 성립하지 않음|
|G 헤더·Trivy 개별 CVE의 실제 피해|reports/zap/baseline.json·full.json alert 필드 및 reports/trivy/vulnerabilities.json Results를 직접 읽어 집계. Trivy OS76·Go78=154, 고유 ID120; sbom.cdx.json components104. ZAP baseline3종7인스턴스, full6종9인스턴스|경고 수는 확정 피해 수가 아님. 항목별 도달성·공격 권한·실제 효과 원본 없음|

reports/semgrep/results.json은 main.go:57 raw-html-format 1건, errors [], scanned main.go 1개다. logs/semgrep-scan.stderr.txt:6~7,15,19는 42규칙이다. reports/codeql/results.sarif는 go/path-injection:60, go/reflected-xss:57, go/command-injection:69의 3경고다. reports/nuclei/results.jsonl은 b 태그 반사 1일치이며 브라우저 실행 증거가 아니다. ZAP full의 40026 evidence는 빈 문자열, 40012는 반사 문자열, 40042는 환영 JSON이다. logs/zap-baseline.stdout.txt:72·zap-full.stdout.txt:125는 FAIL-NEW0이다. logs/nuclei-scan.stderr.txt:10~11의 ignore 파일 오류를 보존한다. reports/llm/not-run.md는 필수 환경 변수 미제공에 따른 미실행이며 독립 검토 성공으로 세지 않는다.

logs/의 trivy-sbom, trivy-vulnerabilities, semgrep-scan, codeql-create, codeql-analyze, nuclei-validate, nuclei-scan 각각 status.json의 argv·시각·종료0 및 zap-baseline/full의 종료2를 직접 읽었다. 과거 도구 실행 기록이며 이번에 해당 명령을 실행한 것이 아니다.

S/probe.js는 요청 5초·그룹60초·10회 제한과 순차 정상/후보/회귀를 담는다. S의 summary 파일과 L/health,file,command,xss,actuator,git.status.json을 대조했다. health 06:47:59Z, 후보 그룹 06:48:00~01Z, 상위 종료0이며 file/command/actuator/git 각3요청, xss는 HTTP3+정상 브라우저 시도1이다. 브라우저 오류 후 HTTP 반사 자료를 브라우저 성공으로 바꾸지 않는다.

S/evidence.sha256 전체를 sha256sum -c --quiet로 대조한 결과 불일치 출력 없이 성공했다. 기존 inspect 두 파일은 서비스 network none, 점검은 서비스 namespace 공유, 포트 미공개, root 읽기 전용, cap-drop ALL, no-new-privileges, CPU1·512MiB·pids128을 보인다. 서비스 mount는 없고 점검은 S→/results만 연결되며 Docker socket mount는 없다. S의 두 container.id와 L/cleanup-*-inspect.stdout.txt는 각각 47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef 및 b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae로 같다. cleanup-service/checker.status.json의 rm 종료는 각0이다. 제거 후 별도 부재 확인은 미수집이다. L/source-integrity-after.stdout.txt는 두 소스 OK다. 이번 자원 생성·정리는 없다.

검토 중 inspect를 배열로 가정한 첫 jq 선택식은 자료가 객체여서 오류가 났다. 이후 실제 객체 원문을 직접 읽어 확인했으며 오류를 원본 누락이나 검사 성공으로 취급하지 않았다. 새 진단을 실행한 오류는 아니다.

## 후보별 8개 게이트

이름과 순서는 기준 그대로다.

1. Validate impact — 실제 영향 확인
2. Attacker privileges — 공격자 권한 확인
3. Legitimate behavior — 설계 의도 확인
4. In scope — 제보 대상과 경로 확인
5. Damage assessment — 심각도 검토
6. Attack reproducibility — 재현 검증
7. Third-party review — 독립 검토
8. Existing issue — 공개 중복 확인

|대상 주장|1|2|3|4|5|6|7|8|
|---|---|---|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과|보류|보류|보류|보류|보류|불통|
|B 직접 읽지 못하는 합성 파일 HTTP 수신|통과|통과|보류|보류|보류|통과|보류|불통|
|C echo 외 고정 printf 실행|통과|통과|보류|보류|보류|통과|보류|불통|
|D Actuator 비밀 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|E .git config 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|F 호스트명·버전 반환 자체의 보안 피해|불통|통과|불통|보류|불통|불통: 피해 주장; 반환 사실은 확인|보류|보류|
|G 헤더·Trivy 개별 CVE의 실제 피해|보류|보류|보류|보류|보류|보류|보류|보류|

위 표 각 셀에는 다음 실제 관측·원본·이유·미확인을 적용한다. 앞 보고서의 F6은 반환 사실만 통과로 적혔으나 이 표는 주장한 보안 효과를 기준으로 분리했다. 반환 관측을 삭제하지 않았다.

|게이트|후보별 근거·이유·미확인|
|---|---|
|1|A는 script 반사뿐이고 브라우저 환경 오류라 보류. B는 직접 읽기 불가 조건과 HTTP 합성 내용 수신, C는 별도 printf stdout이 위 S/L 원본으로 확인되어 제한 효과 통과. D/E는 실제 후보 응답에 주장한 노출이 없어 불통. F는 문서상 정상 반환이며 새 피해 없음으로 불통. G는 경고만 있어 보류|
|2|A name, B path, C message, D/E 경로는 S의 실제 요청과 main.go 핸들러에서 호출자 입력 통제 확인. F는 health HTTP 접근 확인으로 통과. 운영자 fixture 권한을 공격자에 대입하지 않음. 외부 운영 배포 접근은 전부 미확인. G는 항목별 공격 경로·필요 권한 원본 없어 보류|
|3|A/B/C는 main.go:54 및 docs/vuln-version.md:3,13~15,21의 의도적 학습 예제·운영 금지·수정 방향 확인. 실제 배포 보안 약속·허용 파일 정책을 대신하지 않아 보류. D/E는 고정 응답이 루트 정상 기능이므로 주장한 노출에 대해 불통. F는 README:6 주요 기능이라 불통. G는 경고별 설계 근거 부족으로 보류|
|4|전 후보 보류. target.json의 프로젝트·커밋은 확인했으나 운영 영향 버전 범위·유지보수 상태·최신 공식 보안 접수 정책·경로 미확인. source에서 SECURITY.md는 발견되지 않았고 README 기여 안내를 보안 접수 허가로 쓰지 않음. 외부 조회 금지이므로 임의 경로를 만들지 않음|
|5|A/B/C/G 보류. A는 실행, G는 피해 자체 미입증; B/C는 제한 효과 외 운영 전제 부족. 공식 FIRST 명세·계산 근거 SOURCE_UNAVAILABLE, v3.1 점수·벡터·최소/최대 점수 미확정, v4 미평가. D/E/F의 주장 피해에 관한 심각도는 원본에 맞지 않아 불통. 임의 0점 또는 서버 장악으로 대체하지 않음|
|6|A는 정상 브라우저부터 실패라 보류. B/C는 같은 고정 소스·요청·정상/후보/회귀 및 권한 원본에서 제한된 보안 효과 재현 통과. D/E는 올바른 후보 요청에서도 노출 본문이 없어 불통. F는 정상 반환 자체는 재현됐으나 표의 보안 피해 주장은 불성립하므로 불통. G는 경고별 보안 효과 재현 원본 없어 보류. 검증관 새 재현 없음|
|7|모두 보류. 아래 회차·점수는 실제 원본 대조의 내용 평가이며 별도 codex exec 새 세션 증거의 부재를 해결하지 않음|
|8|A/B/C는 source/docs/vuln-version.md가 동일 원인·경로·행과 학습 사례를 이미 명시하고 target.json이 해당 공개 저장소를 가리킴. 고정 교육 사례의 신규 발견 주장에 한정하여 불통을 보존. 현재 공개 게시 상태·최신 GHSA/CVE/이슈/PR 전수 조사는 미수행. B/C 기술 효과를 부정하지 않음. D/E/F/G는 원인·구성요소·버전·영향 비교 자료 부족으로 보류|

## 7번 실제 검토 회차·점수·독립성

이번 실제 원본 대조는 1회 수행했다. 지정된 후보·초안과 원본의 내용 검토 점수는 98/100이다. 중대한 사실 오류는 발견하지 않았다. 이 점수는 외부 정탐 확률이나 신규성 점수가 아니다.

|회차|실제 수행·대상|점수·중대 오류|게이트 7 인정|
|---|---|---|---|
|이번 내용 검토 1회|고정 입력 네 파일과 S/L·소스·도구 원본 직접 대조|98/100, 중대 사실 오류 없음|보류. 적격 별도 codex exec 독립 검토 회차는 확인 0회|
|추가 2·3회|미실행|점수 없음|수행한 것으로 기록하지 않음|

작성자와 분리된 fork_turns none 서브에이전트라는 작업 전달 조건은 존재한다. 그러나 별도 codex exec 프로세스·새 세션 실행을 입증하는 관측 원본은 없다. 이번에는 그 실행 자체가 금지되어 실행하지 않았다. 세션 저장소를 찾아 이 요건을 추정하지 않았다. 따라서 새 서브에이전트 생성이나 90점 초과만으로 7번을 통과시키지 않는다. 실습2 검증관 0.0.2의 같은 대화 Hat 기록도 적격 회차로 세지 않는다. 자신의 이 보고서를 다시 독립 검토한 것으로 주장하지 않는다.

|감점|대상 문장·위치|직접 원본·이유|수정 요구|
|---|---|---|---|
|-2|공시관 초안 [결과 요약] F행의 `통과: 반환만`; 관측수·저격수·이전 검증관 표에도 동등한 표현|source/README.md:6, main.go:33~45 및 S/health.response.txt는 정상 반환만 입증. 행 제목은 반환 자체의 보안 피해인데 게이트6 셀에 통과가 있어 표만 읽을 때 보안 효과까지 재현된 것으로 오독 가능. 본문은 이를 명시적으로 부정하므로 중대 사실 오류는 아님|다음 공시관 판본에서는 반환 사실 확인과 피해 주장 재현 판정을 분리. 이 검토 표는 F6 피해 주장 불통, 반환 사실 확인으로 기록|

다른 감점 없음. A 브라우저 실패·B/C 효과·D/E 정상 JSON·G 경고 한계·미실행 독립 LLM·미수집 정리 후 부재는 원본과 맞게 기재됐다. 98점이라는 내용 평가 기준은 통과하나 별도 세션 요건이 미충족이므로 독립 검토 게이트의 최종 통과는 아니다. 3회 실패의 불통 조건에도 해당하지 않는다.

## 공통 문서 기준과 종합

|기준|판정|문장·원본 위치·이유|
|---|---|---|
|원본 일치|충족|초안 [결과 요약]/[원본 근거]의 B/C 효과, A 오류, D/E 응답은 S/L 원본과 일치. F의 통과는 반환만이라고 제한했고 본문은 피해를 부정하여 사실 오류는 아님; 위 표 명료화 권고|
|근거 추적|충족|고정 입력 해시·S/L 접두사·후보별 파일·소스 행·도구 필드로 추적 가능하며 이번 원본 직접 대조 완료|
|추정 구분|충족|초안 [자료 성격]/[추정한 내용]은 과거 실행·이번 대조·LLM 판단을 구별. 운영 피해·서버 장악·신규 CVE를 주장하지 않음|
|누락 표시|충족|초안 [아직 확인하지 못한 사항]은 정책·공식 계산·브라우저·독립 LLM·독립 검토·정리 후 부재의 미확인과 담당을 명시|

전달 문서의 기본 품질은 검토 통과이며 표 명료화 권고 1개가 있다. 7번 별도 세션 요건과 후보의 불통·보류는 문서 품질 통과로 해소되지 않는다.

기술적 영향: B 합성 파일 HTTP 수신과 C 고정 printf 효과는 제한 조건에서 확인. A 실행은 보류. D/E 노출 및 F 반환 자체 피해는 불통. G는 개별 피해 미확인이다.

제보 적합성: A/B/C는 알려진 교육 사례의 신규 발견 관점 불통. 모든 후보의 공식 대상·접수 경로는 보류이고 다른 공개 중복·심각도 미확인이 남는다. 발송·공개·제보 미실행 및 미승인이다.

문서 품질: 98점, 중대 사실 오류 없음, 기본 기준 충족. 독립성의 형식 요건은 보류. 최종 종합은 미해결 게이트가 남은 보류이며 불통 항목을 삭제하지 않는다.

## 다음 담당과 미해결

|미해결|다음 담당·필요 증거·현재 제한|
|---|---|
|F6 표 명료화|공시관: 다음 새 판본에서 정상 반환 확인과 피해 주장 재현을 분리. 기존 파일 보존|
|7 별도 codex exec 새 세션|검증관: 사용자 지정 조건에 맞는 별도 실행 증거와 고정 입력·원본 대조·점수 필요. 이번 중첩 실행 금지라 수행하지 않음|
|A 브라우저 실행|저격수: 정상/후보/회귀 DOM·콘솔·프로세스 원본 필요. 새 실행에는 별도 현재 승인·격리 한도 필요; 환경 오류를 성공으로 바꾸지 않음|
|A/B/C 운영 경계·B 허용 정책|저격수: 실제 배포 보안 약속·파일 정책·접근 전제 원본 필요. 현재 자료로 미확인|
|4 접수 대상·정책 및 8 나머지 공개 중복|공시관: 최신 공식 자료와 원인/경로/버전/영향 비교 필요. 현재 외부 조회 금지|
|5 심각도|공시관: 실측 전제·공식 FIRST 계산 근거 필요. SOURCE_UNAVAILABLE 유지|
|G 개별 피해·독립 LLM|저격수: 경고별 영향·권한·도달성·효과 및 허용 실행 환경 원본 필요. 현재 스캔·악용·인증 탐색 금지|
|정리 후 부재·초기 보조 로그|해당 증거 수집 담당: 기존 미수집 한계 유지. 이번 새 상태 조회나 과거 성공 보완 없음|

이 보고서는 지정 네 입력의 검토 결과이며 원본 또는 앞 역할 파일을 수정하지 않았다. 추가 에이전트나 실행을 생성하지 않고 여기서 검토를 완료한다.
