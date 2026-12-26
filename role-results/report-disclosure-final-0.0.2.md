# 공시관 최종 교육용 보고서 0.0.2

## 작성 역할

공시관. 고정 전달본과 독립 검증관 검토를 이어받아 교육용 알려진 취약 코드의 도구 비교 결과를 정리했다. 새로운 취약점·영향·심각도·정책 판정을 추가하지 않았다.

## 다음 역할

사용자 최종 확인. 외부 발송·공개·제보는 대기이며 별도 사용자 승인 없이는 진행하지 않는다.

## 원본 자료

지정 입력은 role-results/report-verifier-independent-review-0.0.3.md, 해당 검토가 대조한 role-results/report-spotter-evidence-result-0.0.3.md 및 role-results/report-sniper-hat-result-0.0.3.md다. 연결 원본은 target.json, source/main.go·Dockerfile·README.md·docs/vuln-version.md, reports/llm/not-run.md와 아래 증거 경로다. 과거 공시관 보고서는 읽지 않았다.

이하 S는 reports/sniper/20261225T154621/, L은 logs/sniper/20261225T154621/다. 축약 경로마다 해당 접두사가 적용된다. 도구별 기존 원본은 reports/trivy/, reports/semgrep/results.json, reports/codeql/results.sarif, reports/nuclei/results.jsonl, reports/zap/ 및 logs/의 대응 status.json이다. 도구별 집계는 지정 관측수와 검증관이 원본을 직접 대조한 결과를 인용하며, 이번 공시관이 전체 스캐너 원본을 다시 전수 집계했다는 뜻은 아니다.

## 이번 자료 선택

검증관 문서의 명시적 문서 통과, 실제100/100, 중대한 사실 오류 없음, 미해결 필수 수정 없음과 고정 저격수 경로·판본을 확인한 뒤 작성했다. 이번 직접 계산 SHA-256은 다음과 같다.

|전달본|SHA-256|
|---|---|
|role-results/report-sniper-hat-result-0.0.3.md|024dfb79b410a449b477582cfe86a580d9061537c3ef970ada2706804552b288|
|role-results/report-spotter-evidence-result-0.0.3.md|7c8b902f4bc9e1f53776c04083748d8cfeb79a7830714583b540cdfd075a5fce|

검토문이 고정한 저격수와 정확히 일치한다. 입력 오류·문서 반려·미해결 필수 수정이 없어 공시관 인계 조건을 충족한다. 관측수·저격수 문서에서 아직 대기였던 독립 검토는 지정 최신 검증관 문서의 실제 검토 결과로 이어받았다. 다른 게이트는 상향하지 않았다.

## 참조 범위 문서

현재 disclosure-role.md, common-document-criteria.md, common-security-gates.md, common-scan-scope.md를 읽었다. 범위 문서에는 승인자(현재 대화 사용자), 승인일2026-12-25T15:45:48.487292+09:00, 승인 상태, 고정 커밋, 서비스/점검 이미지 식별자와 제한이 명시되어 있다. 이는 과거 격리 재현의 근거다. 이번 허용은 기존 로컬 자료 읽기와 지정 새 보고서 저장뿐이며 과거 승인을 새 실행 권한으로 확대하지 않았다.

## 판본

최종 교육용 보고서0.0.2. 대상은 gasbugs/http-go 커밋63c4e90f432c04e79b5927ae4afc1ffc35fed197이다. target.json과 L/source-commit.stdout.txt가 일치한다. 작업 브랜치는 요청에서 지정한 실습3-종료-후이며 git으로 새 조회하지 않았다.

현재 source/main.go SHA-256은76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1, source/Dockerfile은d97a4047de3afad4b7f4054e22ff8b0234037a642d84a3683ef3ee99ac38b1fd로 직접 계산해 검토문과 일치시켰다.

## 자료 성격

실제 도구 출력은 기존 JSON/SARIF/JSONL, HTTP 응답, 브라우저 상태·stderr, 실행 status.json이다. 기계적 발췌는 수치·규칙·소스 행·해시 연결이며 LLM 해석은 후보 분류·게이트 결론·한계 설명이다. 합성 표식은 격리 실습 데이터이며 실제 비밀 유출 사례가 아니다. 요청 정의 .request.txt는 전송 전 기록이지 패킷 캡처가 아니다. S/evidence.sha256·report-inputs.sha256 전체 manifest를 이번에 전수 검증했다고 주장하지 않는다.

## 실제 서비스 점검

기존 최초 진단20261225T145244와 승인된 제한 재현20261225T154621이 있었다. 검증관이 읽은 빌드 기록은 APP_VERSION=spotter-lab·종료0이며, source/Dockerfile은 실제 빌드 바이너리를 /usr/src/app/main으로 복사해 UID1000으로 실행한다. 가짜 서버·복제 핸들러가 주 증거가 아니다.

기존 서비스 이미지는 http-go-spotter:20261225T145244, sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87이고 점검 이미지는 mcr.microsoft.com/playwright:v1.66.1-noble, sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199이다. 검증관은 images.json·빌드·inspect 연결과 서비스 network none·포트 미공개, 점검의 동일 network namespace, read-only·cap-drop ALL·no-new-privileges·CPU1·512MiB·pids128, 대상 파일시스템·Docker 소켓 비공유를 대조했다. 본 보고서는 그 기존 검토를 인용한다.

L/cleanup-checker.status.json·cleanup-service.status.json의 기존 rm -f 종료0 기록을 읽었다. 과거 생성 자원 정리 성공 기록이며 현재 자원 부재를 새 조회한 것은 아니다. 이번에는 Python·컨테이너·HTTP·브라우저·스캔·새 재현·외부 조회·인증/개인설정/캐시 접근·git·원본 변경·발송을 수행하지 않았다. 추가 서비스 요청은 없다.

## 검사 대상

main.go 한 파일의 학습용 HTML 삽입(:57), 요청 경로 파일 읽기(:60), 요청 값을 셸 명령에 연결(:69), 루트 환영 JSON(:26~47·53), 조건부 .git 전용 노출(:78~80) 및 제공된 도구 경고다. 검사 범위는 고정 커밋과 격리 실행 조건에 한정하며 실제 운영 서비스의 공격 가능성을 확정하지 않는다.

## 결과 요약

B의 직접 읽지 못하는 합성 파일 HTTP 수신과 C의 echo 외 고정 printf 효과는 기존 실제 제품 경로 증거로 확인됐다. A는 HTML 반사까지 확인했고 브라우저 실행은 환경 오류로 보류다. D/E의 비밀 노출 주장은 이번 조건에서 불통이다. F는 정상 호스트명·버전 반환을 재현했지만 그 자체의 보안 피해는 입증되지 않았다. G의 개별 피해·도달성은 미확인이다.

|기존 도구|관측수·검증관이 대조한 결과|
|---|---|
|Trivy|SBOM104개; 경고154항목·고유 VulnerabilityID120개, 종료0|
|Semgrep|main.go1파일·1경고·errors 빈 배열, 종료0|
|CodeQL|보안 확장 쿼리3경고, DB 생성/분석 종료0|
|독립 LLM SAST|미실행·종료 코드 없음; 실행 파일 묶음·인증 환경 변수 미제공|
|Nuclei|문법 검사와 탐지 각각 종료0; 반사1일치, 브라우저 실행 증거 아님|
|ZAP Baseline / 제한 Full|각각 종료2; 3종7인스턴스 / 6종9인스턴스 경고|

경고 수는 확정 취약점·실제 피해 수가 아니다. 독립 문서 검토가 독립 LLM SAST 미실행을 해결한 것은 아니다.

## 원본 근거

B: S/file-normal.response.txt → file-candidate.response.txt → file-regression.response.txt는 SNIPER_FILE_NORMAL → SNIPER_FILE_SECRET_SYNTHETIC → SNIPER_FILE_NORMAL이다. L/operator-fixtures.stdout.txt는 운영자 UID1000·디렉터리700·파일600, L/caller-direct-candidate.status.json·stderr.txt는 UID1001 직접 읽기 종료1·Permission denied, L/checker-fixture-isolation.stdout.txt는 ENOENT를 기록한다. HTTP만 통제하는 호출자의 조건과 운영자 준비를 구분한다. allowed/outside는 fixture 이름이며 앱 정책이 아니다. 실제 비밀·호스트 파일·운영 허용 경계는 입증하지 않았다.

C: S/command-normal.response.txt와 command-regression.response.txt는 정상 한 줄이며 command-candidate.response.txt만 SNIPER_NORMAL 뒤 별도 SNIPER_EXEC_MARKER 줄이다. 입력 전체 반사와 구별되는 제한된 printf stdout 효과다. 서버 장악·추가 권한·지속성·외부 통신은 입증하지 않았다. B/C summary는 각각 HTTP3회 정상→후보→회귀를 기록한다.

A: S/xss-summary.json의 HTTP 정상→script 원문 반사→정상과 S/xss-normal.browser.status.json의 SIGTRAP·exit_code null·dom_marker false, stderr의 No usable sandbox를 읽었다. xss-normal.dom.txt는 직접 확인0바이트다. 정상 브라우저 기동부터 실패하여 후보·회귀 브라우저 시도는 생략됐다. 집계4는 HTTP3회+브라우저 시도1이며 성공4회가 아니다. 상위 probe 종료0은 브라우저 실행 성공이 아니다.

D/E/F: S/actuator-candidate.response.txt·git-candidate.response.txt·health.response.txt는 application/json의 동일 환영 본문과 spotter-lab을 반환한다. 검증관은 정상·후보·회귀와 비활성 HTTP_GO_EXPOSE_GIT 환경을 대조했다. source/README.md는 호스트명·버전 반환을 주요 기능으로 설명한다. F의 반환만 재현됐다는 사실은 주장한 피해가 재현됐다는 의미가 아니다.

|직접 계산한 핵심 증거|SHA-256|
|---|---|
|S/file-candidate.response.txt|fd726e81ec1dae21b1653a10f63213455f164e767c5a38d4f33dbb471ff323b2|
|S/command-candidate.response.txt|a4ea5c79dd0d2c3d34c667aa3b2e20928f519455d1ec0865b1bedae603d8aa71|
|S/xss-normal.browser.status.json|89cd2f80a142a60ffe8df6aefea9772447d03d5f066dbd2c6382af4267b980ca|

## 추정한 내용

새로 확정한 영향·심각도·공식 정책·신규성은 없다. 코드와 경고만으로 브라우저 실행, 서버 장악, 운영 서비스 접근성 또는 보안 약속을 추정하지 않았다. B/C 기술 효과와 신규 제보 적합성은 별개다. 공인 분류가 제공 근거로 충분히 확인되지 않은 부분은 후보로 유지한다.

## 아직 확인하지 못한 사항

성공 브라우저 DOM/콘솔, 독립 LLM SAST, 운영 접근 경로·보안 약속, 앱 파일 허용 정책, 최신 공식 접수 정책·경로, 공식 FIRST 심각도 근거, 최신 GHSA/CVE/권고문/이슈/PR 포괄 중복 대조와 버전 범위 조사는 남아 있다. 검증관은 고정 커밋 파일 목록에 SECURITY.md가 없음을 기록했지만 이는 최신 정책을 조사했다는 뜻도 제보 금지나 임의 접수 허용도 아니다. 임의 접수처를 정하지 않았다.

## 역할별 추가 기록

### 최종 교육용 보고서의 게이트 결론

이 문서의14개 항목 전체가 최종 교육용 보고서 본문이다. 아래 표는 지정 검증관의 결론을 유지한다. 열은1 실제 영향,2 공격자 권한,3 설계 의도,4 제보 대상·경로,5 심각도,6 재현,7 독립 검토,8 공개 중복이다.

|후보 주장|1|2|3|4|5|6|7|8|
|---|---|---|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과|보류|보류|보류|보류|통과|불통|
|B 직접 읽지 못하는 합성 파일 HTTP 수신|통과|통과|보류|보류|보류|통과|통과|불통|
|C echo 외 고정 printf 효과|통과|통과|보류|보류|보류|통과|통과|불통|
|D Actuator 비밀 노출|불통|통과|불통|보류|불통|불통|통과|보류|
|E git config 노출|불통|통과|불통|보류|불통|불통|통과|보류|
|F 호스트명·버전 반환 자체의 피해|불통|통과|불통|보류|불통|통과: 반환만|통과|보류|
|G 헤더·개별 패키지 CVE 실제 피해|보류|보류|보류|보류|보류|보류|통과|보류|

F의 게이트6은 정상 반환 동작만 재현한 기록이다. 보안 피해 재현 통과가 아니며 실제 영향1·설계3·주장 피해 심각도5는 불통이다. 반환 재현과 피해 주장을 분리한 입력 검토문의 표현을 그대로 전달한다.

게이트1·2·6은 위 원본의 합성 파일 수신·권한 제한·별도 stdout, A 환경 오류, D/E 환영 JSON에 근거한다. G는 개별 효과·도달성·공격 전제가 부족하다. 게이트3은 A/B/C의 운영 보안 약속·허용 경계 미확인으로 보류이며 D/E 비밀 노출 근거 없음과 F 문서상 정상 기능을 불통으로 유지한다.

게이트4는 최신 공식 접수 정책·경로 미확인으로 모두 보류다. 게이트5는 공식 FIRST 근거 SOURCE_UNAVAILABLE, CVSS v3.1 점수/벡터 미확정·v4 미평가이며 D/E/F의 주장 피해 심각도는 불통이다. 게이트8은 source/docs/vuln-version.md:13~15의 동일 원인·구성요소·행 공개 교육 예제 때문에 A/B/C 신규 제보 관점 불통이며 나머지는 조사 부족으로 보류다. 공개 중복 불통은 B/C 기술 효과의 부정이 아니다. 새로운 CVE 발견으로 쓰지 않는다.

게이트7 통과는 지정 검증관이 고정 전달본과 실제 원본을 직접 대조한 새1회차 검토 결론이다. 검토문은 작성자와 분리된 별도 에이전트 세션에서 수행했다고 기록하며 별도 codex exec 명령 실행 주장은 하지 않았다. 공시관은 이를 새 방식으로 보강하거나 별도 검토를 실행했다고 주장하지 않는다. 실제100/100은 문서 품질·검토 진행 점수다. 정탐률, 모든 게이트 통과, 신규 취약점, 제보 승인을 뜻하지 않는다. 이 최종 보고서에 새 독립 점수를 부여하지 않았다.

### 공통 문서 기준 자체 대조

|기준|판정|문장·원본 위치·이유|
|---|---|---|
|원본 일치|충족|결과 요약과 원본 근거에서 B/C 제한 효과·A 환경 오류·F 반환/피해를 지정 검토 및 핵심 응답과 일치시킴|
|근거 추적|충족|고정 입력 경로·해시, 소스 행, S/L 증거 및 전달본의 도구 원본을 연결|
|추정 구분|충족|자료 성격·실제 서비스 점검·추정한 내용에서 기존 실행/이번 읽기와 관측/해석/미확인을 분리|
|누락 표시|충족|아직 확인하지 못한 사항과 게이트4/5/8 보류·불통을 명시|

이는 공시관 자체 대조이며 새로운 독립 검토나 취약점 확정이 아니다.

### 사용자 최종 확인 대기와 남은 항목

완료 상태: 지정 인계 조건 확인과 새 최종 교육용 보고서 작성 완료. 기존 파일은 덮어쓰지 않았다. 발송·공개·제보는 미수행·대기다. 다음 단계는 사용자 최종 확인이다.

남은 기술 확인(A 성공 브라우저, G 개별 영향 등)은 저격수의 별도 현재 승인 범위가 필요하다. 공식 정책·경로, 공식 심각도 근거, 최신 공개 중복 조사는 별도 조회 권한과 담당 역할 배정이 필요하다. 해당 보완은 이번 검증관이 남긴 기술·정책 과제이며 문서 미해결 필수 수정으로 바꾸지 않는다. 현재 보고서에서 이를 실행하거나 게이트를 상향하지 않는다. 사용자는 이 제한·불통·보류와 교육용 사용 범위를 확인할 수 있으며, 최종 문서 확인을 외부 발송·공개·제보 승인으로 자동 확대하지 않는다.
