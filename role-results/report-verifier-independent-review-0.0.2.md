# 실습3 검증관 원본 대조 결과 0.0.2

상태: 지정 원본 대조 완료. **저격수 보완 필요 없음. 최종판정은 보류이며, 독립 검토 게이트 통과가 아니다.** 이 작업은 새 서브에이전트에서 수행했으나 별도 `codex exec` 새 세션 실행 입증은 제공되지 않았다. 서브에이전트 분리만으로 7번을 통과시키지 않는다. 추가 서브에이전트·중첩 codex exec·재현·컨테이너·스캔·외부 조회·발송은 수행하지 않았다. 로컬 읽기·해시 대조와 이 새 보고서 저장만 수행했다. 기존 0.0.1 및 모든 입력·원본을 보존했다.

## 고정 입력과 범위

적용 기준은 verifier-independent-role.md, common-document-criteria.md, common-security-gates.md, common-scan-scope.md, source/AGENTS.md이다. 필수 입력과 연결 원본은 존재하며 출력 파일 부재를 확인한 후 새로 저장했다. 이전 실습3 결과를 읽거나 정답으로 사용하지 않았다.

|입력|직접 계산한 SHA-256|
|---|---|
|role-results/report-spotter-evidence-result-0.0.2.md|d46546c5daf9091997467a4da616de819b5cac211672c5580e634b4a312a4694|
|role-results/report-sniper-hat-result-0.0.2.md|c106f89dc6f1797677c87efc1874f0a92466c7fcd2884271cb188f5786516cc9|
|role-results/report-verifier-review-0.0.2.md|8ed9a9f375898b31b83e8e9e05d2cc719e34aea8d0e2d0b9dedb8bc08d376471|

target.json와 logs/source-commit.stdout.txt는 gasbugs/http-go @ 63c4e90f432c04e79b5927ae4afc1ffc35fed197을 기록한다. source/main.go와 Dockerfile의 직접 SHA-256은 각각 76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1, d97a4047de3afad4b7f4054e22ff8b0234037a642d84a3683ef3ee99ac38b1fd이며 target.json과 일치한다. logs/build-target.status.json은 source 빌드 컨텍스트·APP_VERSION=spotter-lab·종료0을 기록하고 stderr의 이미지917081b3…는 images.json과 재현 inspect에 연결된다.

이하 R=reports/sniper/20261225T154621/, L=logs/sniper/20261225T154621/이다. common-scan-scope.md와 R/approved-scope.md의 승인자·승인일 2026-12-25T15:45:48.487292+09:00·상태·고정 커밋·서비스 이미지917081b3…·점검 이미지6e51ecaf…가 일치한다. 실제 L/inspect-service.stdout.txt와 inspect-checker.stdout.txt는 서비스 network none·점검 서비스 namespace 공유·포트 게시 없음·CPU1·512MiB·pids128·cap-drop ALL·no-new-privileges·readonly rootfs를 기록한다. 서비스 호스트 마운트는 없고 점검에는 승인 결과 디렉토리 /results만 연결된다. 이번 읽기 범위에 이탈은 없으며 과거 승인으로 새 실행을 하지 않았다.

R/evidence.sha256 136행과 R/report-inputs.sha256 6행을 sha256sum -c --quiet로 대조해 오류 출력 없이 성공했다. 해시는 효과 입증과 별개다. 원본 source/main.go, docs/vuln-version.md, README.md, 요청·응답 전부와 probe.js·브라우저 status/stderr·권한·실행 status·inspect·정리 원본을 읽었다.

## 후보별 8개 게이트

아래 1~8은 이름과 순서를 기준 그대로 사용한다. 표의 각 판정은 이어지는 원본 대조 표의 같은 후보 및 공통 근거에 연결된다.

|후보·대상 주장|1. Validate impact — 실제 영향 확인|2. Attacker privileges — 공격자 권한 확인|3. Legitimate behavior — 설계 의도 확인|4. In scope — 제보 대상과 경로 확인|5. Damage assessment — 심각도 검토|6. Attack reproducibility — 재현 검증|7. Third-party review — 독립 검토|8. Existing issue — 공개 중복 확인|
|---|---|---|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과|보류|보류|보류|보류|보류|불통|
|B 직접 읽지 못하는 합성 파일 HTTP 수신|통과|통과|보류|보류|보류|통과|보류|불통|
|C echo 외 고정 printf 실행|통과|통과|보류|보류|보류|통과|보류|불통|
|D Actuator 비밀 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|E .git config 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|F 호스트명·버전 반환 자체의 보안 피해|불통|통과|불통|보류|불통|불통|보류|보류|
|G 헤더·Trivy 개별 CVE 피해|보류|보류|보류|보류|보류|보류|보류|보류|

|후보·게이트|실제 관측·원본·이유·미확인|
|---|---|
|A 1·2·6|source/main.go:55~57은 HTTP name을 HTML에 삽입한다. R/xss-normal/candidate/regression.request.txt와 각 response.txt에서 student→script 원문→student 반사를 확인했다. 입력 통제는 통과지만 실행 증거가 아니다. R/xss-normal.browser.status.json은 정상 URL·SIGTRAP·exit_code null·dom_marker false, browser.stderr.txt는 No usable sandbox!, dom.txt는 실제 0바이트다. probe.js는 이후 후보·회귀 브라우저를 건너뛴다. L/xss.status.json 종료0은 수집 스크립트 종료이며 브라우저 성공이 아니다. DOM 실행·콘솔·별도 DOM-based 원인은 미확인이다. 환경 실패를 이유로 재시도를 요구하지 않는다.|
|B 1·2·6|source/main.go:60 os.ReadFile, R/file-*.request.txt·response.txt에서 allowed/normal.txt→outside/synthetic.txt→normal.txt와 NORMAL→SECRET_SYNTHETIC→NORMAL 수신을 확인했다. L/operator-fixtures.stdout.txt UID1000·상위700·파일600, caller-identity.stdout.txt UID1001, caller-direct-candidate.status.json 종료1 및 stderr Permission denied, checker-fixture-isolation.stdout.txt ENOENT를 직접 읽었다. L/file.status.json 종료0과 요청/응답이 제한된 파일 전달 효과를 뒷받침한다. 운영자 fixture 생성·docker 권한은 공격자 전제가 아니다. 앱의 allowed 정책·실제 비밀·실배포 영향은 미확인이다.|
|C 1·2·6|source/main.go:69의 sh -c와 echo 연결, R/command-*.request.txt·response.txt에서 정상·회귀 NORMAL 한 줄, 후보에서 별도 EXEC_MARKER 줄을 확인했다. L/command.status.json 종료0이다. HTTP message 통제 외 사전 셸 권한이 필요하지 않다. 단순 전체 문자열 반사와 구분되는 고정 printf 효과만 입증하며 장악·파일 변경·지속성은 입증하지 않았다.|
|A/B/C 3·8|source/main.go:54와 source/docs/vuln-version.md:3,13~15,21은 의도적 교육 예제·운영 금지·각 규칙/경로/소스 행·수정 방향을 명시한다. 운영 배포의 보안 약속은 미확인이므로 3 보류다. 동일 공개 교육 예제의 신규 발견 주장에는 8 불통이며 기술 효과 부정이 아니다. 최신 GHSA/CVE 포괄 조사를 했다는 뜻도 아니다.|
|D/E 1·2·3·5·6|R/actuator-*.request/response.txt와 git-*.request/response.txt를 대조했다. 후보 /actuator/health와 /.git/config 모두 정상·회귀와 같은 application/json 환영 본문이며 비밀/config가 없다. source/main.go:26~47,53 catch-all 동작과 맞는다. E의 조건부 기능은 78~80행 HTTP_GO_EXPOSE_GIT=1인데 inspect Env에 설정이 없다. 경로 접근 통제는 확인되나 해당 실행의 노출·심각도·피해 재현 주장은 불통이다. 다른 설정의 안전성은 일반화하지 않는다.|
|F 1·2·3·5·6|source/README.md 주요 기능, main.go:33~45, R/health.response.txt와 actuator-normal.response.txt는 호스트명·spotter-lab 반환을 확인한다. 정상 기능의 재현 사실은 확인되지만 추가 정보 경계 위반이 없으므로 피해 주장에 대한 1·3·5·6은 불통이다. 저격수 최신 입력은 이를 정확히 분리했다.|
|G 1·2·3·5·6|reports/trivy/vulnerabilities.json 154경고/고유120, SBOM components104; reports/zap/baseline.json 3종/7인스턴스, full.json 6종/9인스턴스를 직접 집계했다. 경고는 개별 도달성·공격 전제·피해 증거가 아니므로 보류다. 새 악용·부하 실행은 없다.|
|전 후보 4|target.json의 대상 판본은 확인되나 최신 공식 보안 접수 정책·경로·실제 배포가 입력 원본으로 확인되지 않는다. 외부 조회 금지 범위이므로 보류한다.|
|A/B/C/G 5|제한된 효과 또는 미확인 효과만 있다. CVSS v3.1 공식 FIRST 계산 근거 SOURCE_UNAVAILABLE, 지표별 확정 점수·벡터 없음, v4 미평가를 유지한다. 임의 심각도 확정은 하지 않는다.|
|전 후보 7|이번 작업의 직접 대조는 수행했으나 별도 codex exec 새 세션 실행 원본은 입력에 없다. 서브에이전트 자체는 충족 근거가 아니므로 보류다.|
|D/E/F/G 8|최신 GHSA·CVE·권고·이슈·PR의 충분한 원인/버전/경로 비교 원본이 없어 보류다. 신규성이나 중복 부재를 선언하지 않는다.|

스캐너 대조: reports/semgrep/results.json은 main.go 한 파일·1경고·errors [], CodeQL SARIF는 main.go:60/57/69 세 규칙이다. Nuclei results.jsonl은 http-go-lab-html-reflection 1건이며 실행 증거가 아니다. reports/llm/not-run.md는 필수 환경 변수 부재로 미실행을 기록한다. logs의 각 도구 status는 Trivy/Semgrep/CodeQL/Nuclei 종료0, ZAP 둘 종료2와 일치한다. 도구 수치를 확정 취약점 수로 합산하지 않는다.

정리 대조: L/cleanup-checker.status.json·cleanup-service.status.json은 docker rm -f 각 종료0이다. 제거 전 inspect ID와 기존 서비스47822bea…·점검b42046c6…의 연결이 있으며, 제거 후 별도 부재 확인은 미수집이다. source-integrity-after.stdout.txt는 두 소스 OK다. 이번 생성 자원은 없다.

## 실제 검토 회차·점수와 보완 판단

이번 실행의 원본 대조 1회차만 수행했다. 2·3회차는 미수행이다. 별도 codex exec 독립 검토의 인정 회차는 0회이며 7번을 통과시키는 점수를 만들지 않는다. 아래 점수는 이번 실제 자료 대조의 전달 문서 품질 평가이며, 독립 세션 요건 충족 또는 정탐 보증이 아니다. 자기 보고서를 다시 검증한 회차로 세지 않았다.

저격수 고정 입력 검토 점수: **100/100, 감점 0, 중대한 사실 오류 없음**. 감점 문장·원본·이유: 해당 없음. A의 환경 실패, 3·4·5·7 보류, 8 불통, 제거 후 부재 원본 미수집을 숨기지 않았고, 정상/후보/회귀·권한·효과에 대한 설명이 직접 읽은 원본과 일치한다. 근거맞는 보류·불통 자체를 감점하거나 보완 대상으로 삼지 않는다. 90점 초과라는 수치는 별도 세션 요건을 대체하지 못한다.

입력 간 주의점 F6: 관측수 evidence-result의 [8개 게이트 최종 전달]과 과거 verifier-review의 F행은 피해 후보에 '통과(반환 사실)'를 넣는다. 실제 R/health.response.txt·source/README.md는 정상 반환만 뒷받침하며 피해 재현은 아니다. 저격수 hat-result의 [1·2·3·6 직접 대조] F행과 F 설명은 이미 '불통: 피해 주장은 재현되지 않음'으로 바로잡았다. 따라서 **저격수 보완 필요 없음**이며 상류 표현을 최신 판정으로 다시 가져오지 않는 것이 공시관 인계 조건이다. 검증관이 상류 파일을 고치지는 않았다. 새 재현 요구 없음.

## 문서 기준과 인계

|기준|판정|문장·원본 위치·이유|
|---|---|---|
|원본 일치|충족|저격수 A~F 설명과 위 요청/응답·status·소스 직접 대조가 일치하며 F6은 최신 입력에서 교정됨|
|근거 추적|충족|저격수 R/L 고정 경로, 규칙·소스 행, manifest136/136·6/6과 실제 파일 연결 확인|
|추정 구분|충족|반사/실행, 합성 수신/실비밀, printf/장악, 기능 반환/피해를 분리함|
|누락 표시|충족|브라우저·배포 정책·접수·공식 심각도·독립 세션·제거 후 확인의 미수집을 명시함|

전달 문서 품질 검토는 충족, 기술적 영향은 B/C의 합성·격리 효과만 확인, 제보 적합성은 불통·보류가 남는다. 종합은 **보류**, 외부 제보·공개 승인 없음이다.

공시관에 사실·판정·한계를 정리하는 내부 전달은 가능하다. 고정 관측수 경로는 role-results/report-spotter-evidence-result-0.0.2.md, 고정 저격수 경로는 role-results/report-sniper-hat-result-0.0.2.md이며 위 해시로 고정한다. 공시관은 B/C 제한 효과, A 브라우저 실패, D/E 노출 불성립, F 피해6 불통, G 미검증, A/B/C 공개 예제 중복, 모든 독립 검토7 보류를 그대로 넘긴다. 독립 검토 통과나 전체 취약점 확정으로 표현하면 안 된다.

미해결: 별도 codex exec 새 세션 입증은 다음 승인된 독립 검토 담당이 충족해야 하며 본 작업은 새 실행을 생성하지 않는다. 최신 접수/중복 정보·공식 심각도 근거·운영 정책은 필요한 경우 담당 조사 역할과 별도 범위에서 확인한다. A 재현 환경은 실패로 남기며 재시도는 이번 전달 완료 조건이 아니다. 저격수에게 반려할 재현·연결·판정 결함은 발견하지 못했다.
