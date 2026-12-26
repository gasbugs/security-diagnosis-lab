# 독립 검증관 검토 0.0.3 — 새 1회차

문서 검토 결과: **통과**. 실제 검토 점수 **100/100**, 중대한 사실 오류 **없음**, 미해결 필수 수정 **없음**. 다음 담당은 공시관이다. 이는 외부 발송·공개·제보 승인이 아니며 아래 불통·보류를 유지한다.

## 고정 입력과 수행 범위

작업 디렉터리: /home/gasbugs/security-diagnosis-lab. 정확한 검토 대상은 role-results/report-sniper-hat-result-0.0.3.md, 실습3 최초 저격수 판본 0.0.3이다. SHA-256은 024dfb79b410a449b477582cfe86a580d9061537c3ef970ada2706804552b288이다.

함께 읽은 지정 입력은 role-results/report-spotter-evidence-result-0.0.3.md (SHA-256 7c8b902f4bc9e1f53776c04083748d8cfeb79a7830714583b540cdfd075a5fce), 실습2 role-results/report-verifier-review-0.0.2.md (8ed9a9f375898b31b83e8e9e05d2cc719e34aea8d0e2d0b9dedb8bc08d376471)다. 실습2 결론을 정답으로 삼지 않고 아래 원본을 직접 대조했다. 과거 실습3 검토·공시관 보고서는 읽지 않았다.

최신 verifier-independent-role.md, common-security-gates.md, common-document-criteria.md, common-scan-scope.md를 읽었다. 이번 검증은 작성자와 분리하여 호출된 새 검증관 작업 컨텍스트의 1회차다. 과거 판본 검토 횟수를 합산하지 않는다. 새 에이전트 생성 사실만으로 독립 검토 통과를 선언하지 않고, 실제 원본 대조 결과로 판단했다. 이번 호출은 별도 에이전트 세션이며 별도의 codex exec 명령을 실행했다는 주장은 하지 않는다.

허용된 로컬 자료 읽기·해시/JSON 필드 대조와 이 새 보고서 저장만 수행했다. Python·컨테이너·HTTP·브라우저·스캔·외부 조회·인증/개인설정/캐시 접근·git 실행·원본 변경·전송은 하지 않았다. 로그에 있는 과거 명령은 읽기만 했다. 현재 브랜치는 git으로 새 조회하지 않았다. 기존 재현 승인은 새 재현 권한으로 확대하지 않았다. 필수 범위·입력 파일과 연결 원본이 있어 입력 오류는 없다.

이하 S = reports/sniper/20261225T154621/, L = logs/sniper/20261225T154621/다. 축약한 모든 파일에 해당 접두사가 적용된다.

## 직접 대조한 원본과 결과

- target.json과 L/source-commit.stdout.txt는 gasbugs/http-go 커밋 63c4e90f432c04e79b5927ae4afc1ffc35fed197을 기록한다. 현재 source/main.go, source/Dockerfile을 직접 읽고 계산한 SHA-256은 각각 76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1, d97a4047de3afad4b7f4054e22ff8b0234037a642d84a3683ef3ee99ac38b1fd다. source-before.sha256·source-after.sha256 및 L/source-integrity-after.stdout.txt의 두 OK와 일치한다.
- source/main.go:57의 HTML 삽입, :60의 요청 path 기반 os.ReadFile, :69의 echo 연결 sh -c를 확인했다. source/Dockerfile은 실제 빌드 바이너리를 /usr/src/app/main으로 복사해 UID1000으로 실행한다. logs/build-target.status.json은 APP_VERSION=spotter-lab, 종료0을 기록하고 stderr의 manifest list sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87은 images.json과 서비스 inspect에 연결된다. 가짜 서버·복제 핸들러를 주 증거로 삼지 않았다.
- B: S/file-normal/candidate/regression의 요청 정의·수신 응답·JSON과 probe.js를 직접 대조했다. 정상→후보→회귀 본문은 SNIPER_FILE_NORMAL → SNIPER_FILE_SECRET_SYNTHETIC → SNIPER_FILE_NORMAL이다. 후보 응답 SHA-256 fd726e81ec1dae21b1653a10f63213455f164e767c5a38d4f33dbb471ff323b2도 일치한다. L/operator-fixtures.status.json·stdout.txt의 운영자 UID1000·디렉터리700·파일600과 L/caller-direct-candidate.status.json·stderr.txt의 UID1001·종료1·Permission denied, L/checker-fixture-isolation.status.json·stdout.txt의 ENOENT·종료0을 대조했다. 운영자 준비와 HTTP만 통제하는 호출자의 사전 권한을 혼동하지 않았다. allowed/outside는 fixture 이름이며 앱 정책이 아니다.
- C: S/command-normal/candidate/regression 요청·응답·JSON, probe.js에서 후보만 정상 한 줄 뒤 SNIPER_EXEC_MARKER 별도 줄을 반환한다. 입력 전체 반사와 구별되는 고정 printf stdout 효과다. 후보 응답 SHA-256 a4ea5c79dd0d2c3d34c667aa3b2e20928f519455d1ec0865b1bedae603d8aa71이 일치한다. L/file.status.json·command.status.json은 실제 node probe argv·06:48:00대 실행·종료0을 기록하며 JSON 개별 시각은 정상→후보→회귀 순서다. 각각 HTTP3회다.
- A: S/xss-normal/candidate/regression 요청·응답·JSON은 정상 HTML→script 원문 반사→정상 HTML이다. S/xss-normal.browser.status.json은 정상 URL부터 SIGTRAP·exit_code null·dom_marker false, stderr는 No usable sandbox, dom.txt는 직접 크기 확인 0바이트다. 상태 파일 SHA-256 89cd2f80a142a60ffe8df6aefea9772447d03d5f066dbd2c6382af4267b980ca가 일치한다. probe.js와 xss-summary.json은 이후 브라우저 시도 생략을 설명한다. 집계4는 HTTP3회+브라우저 시도1이며 성공4회가 아니다. L/xss.status.json의 상위 종료0은 브라우저 성공이 아니다.
- D/E/F: S/actuator 및 git의 정상/후보/회귀 요청·응답·JSON, summary와 health 원본은 동일 application/json의 Welcome! 47822bea4b9f 및 spotter-lab 반환을 보인다. source/main.go의 루트 핸들러와 HTTP_GO_EXPOSE_GIT 조건, L/inspect-service.stdout.txt의 비활성 Env를 직접 확인했다. source/README.md는 호스트명·버전 반환을 주요 기능으로 명시한다. Actuator 비밀·git config·새 피해가 입증됐다는 주장을 하지 않는다.
- L/start-service.status.json·start-checker.status.json, inspect-service.stdout.txt·inspect-checker.stdout.txt는 서비스 network none/포트 미공개, 점검의 같은 network namespace, 양쪽 read-only·cap-drop ALL·no-new-privileges·CPU1·메모리536870912·pids128을 기록한다. 점검의 /results bind 외 대상 파일시스템·Docker 소켓 공유는 없다. 서비스 ID 47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef, 점검 ID b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae는 cleanup-*-inspect.stdout.txt와 일치하고 cleanup-*.status.json의 rm -f는 각각 종료0이다. 과거 정리 기록이며 제거 후 현재 부재를 새 확인한 것은 아니다.
- reports/trivy/sbom.cdx.json components는104, vulnerabilities.json 경고154·고유 VulnerabilityID120이다. reports/semgrep/results.json의 main.go 한 파일·규칙1·errors 빈 배열, reports/codeql/results.sarif 실제 결과의 go/path-injection:60, go/reflected-xss:57, go/command-injection:69를 직접 대조했다. reports/nuclei/results.jsonl은 HTML 반사 한 일치다. reports/zap/baseline.json은10038/10020 각1·10021 5, full.json은40026/40012/10038/10020/40042 각1·10021 4다. 각 logs/*.status.json의 argv·시각·종료 코드를 읽었으며 ZAP 두 종료2와 나머지 종료0은 전달본과 일치한다. 스캐너 경고 수를 확정 피해 수로 해석하지 않는다.
- source/docs/vuln-version.md는 학습용·운영 금지 및 같은 원인·행·규칙을 공개 교육 예제로 설명한다. 최신 외부 공개 상태를 새 조회한 것은 아니다. reports/llm/not-run.md의 실행 파일 묶음·인증 환경 변수 미제공과 미실행을 확인했다. 독립 LLM SAST 미실행은 이번 문서 독립 검토로 해결되지 않는다.
- S/approved-scope.md와 common-scan-scope.md의 과거 승인자·일자·대상·이미지·한도를 대조했다. S/evidence.sha256·report-inputs.sha256는 연결 기록으로만 읽었으며 전체 manifest를 전수 검증했다고 주장하지 않는다. 요청 정의는 패킷 캡처가 아니다.

## 후보별 8개 게이트

아래 열은 기준의 이름과 순서를 그대로 따른다.

1. Validate impact — 실제 영향 확인
2. Attacker privileges — 공격자 권한 확인
3. Legitimate behavior — 설계 의도 확인
4. In scope — 제보 대상과 경로 확인
5. Damage assessment — 심각도 검토
6. Attack reproducibility — 재현 검증
7. Third-party review — 독립 검토
8. Existing issue — 공개 중복 확인

|후보 주장|1|2|3|4|5|6|7|8|
|---|---|---|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과|보류|보류|보류|보류|통과|불통|
|B 직접 읽지 못하는 합성 파일 HTTP 수신|통과|통과|보류|보류|보류|통과|통과|불통|
|C echo 외 고정 printf 효과|통과|통과|보류|보류|보류|통과|통과|불통|
|D Actuator 비밀 노출|불통|통과|불통|보류|불통|불통|통과|보류|
|E git config 노출|불통|통과|불통|보류|불통|불통|통과|보류|
|F 호스트명·버전 반환 자체의 피해|불통|통과|불통|보류|불통|통과: 반환만|통과|보류|
|G 헤더·개별 패키지 CVE 실제 피해|보류|보류|보류|보류|보류|보류|통과|보류|

1·2·6의 관측·원본·이유는 위 B/C의 정상/후보/회귀, 권한 기록, A 환경 오류, D/E 동일 환영 JSON에 근거한다. F의 반환 재현은 피해 재현과 다르다. G는 개별 효과·도달성·공격 전제가 미확인이다. 기술적 영향은 격리된 제품 실행 조건에 한정하며 실제 운영 서비스 공격 가능성을 확정하지 않는다.

3은 학습용 문서와 운영 보안 약속의 미확인을 구별한다. A/B/C는 앱 정책·운영 허용 경계 근거가 부족해 보류, D/E는 해당 비밀 노출의 근거가 없고 F는 명시된 정상 기능이어서 불통이다.

4는 최신 공식 접수 정책·경로 미확인으로 모두 보류다. 5는 공식 FIRST 근거 SOURCE_UNAVAILABLE, CVSS v3.1 점수/벡터 미확정·v4 미평가를 유지한다. D/E/F의 주장 피해 심각도는 원본과 맞지 않아 불통이다. 8은 고정 공개 교육용 문서가 같은 원인·구성요소·행을 설명하므로 A/B/C 신규 제보 관점 불통이다. 버전 범위와 최신 GHSA/CVE/이슈/PR의 포괄 조사는 미실행이며 D/E/F/G는 보류다. 중복은 B/C의 실제 기술 효과를 부정하지 않는다.

7의 통과는 이 새 1회차에서 고정 전달본과 원본을 직접 읽고 위 대조를 완료한 문서 검토를 뜻한다. 다른 게이트의 불통·보류나 독립 LLM SAST 미실행을 덮지 않는다. 자기 작성 보고서의 자기 재검증이 아니며 관측수·저격수와 분리된 호출이다.

## 문서 품질·점수와 수정 여부

|기준|판정|문장·원본·이유|
|---|---|---|
|원본 일치|충족|저격수 B의 표식 수신·C 별도 stdout, A SIGTRAP, D/E 환영 JSON, 격리/정리 및 해시가 위 원본과 맞음|
|근거 추적|충족|대상 커밋·S/L 접두사·실제 파일·소스 행·argv/시각/종료코드·핵심 해시가 실제 원본에 연결됨|
|추정 구분|충족|“allowed/outside는 fixture 이름”, “현재 상태 확인이 아니다”, “상위 probe 종료0을 브라우저 성공으로 해석하지 않는다”는 문장이 원본의 한계를 정확히 제한함|
|누락 표시|충족|독립 LLM·성공 DOM/콘솔·정책·운영 접근성·공식 심각도·최신 포괄 중복 조사 부재를 명시함|

실제 점수: 100/100. 원본 일치25, 근거 추적25, 추정 구분25, 누락 표시25로 평가했다. 감점 문장·원본·이유: 해당 없음, 총 감점0. 누락된 실행을 실행했다고 하지 않고 보류로 정확하게 남긴 것이므로 미실행 자체를 문서 품질 감점으로 삼지 않았다. 중대한 사실 오류 없음. 미해결 필수 수정 없음. “저격수 보완 필요” 반려 항목은 없다. 원본·권한·결과·판정 결함이 발견되지 않았으므로 검증관의 대리 수정·새 재현도 하지 않았다. 점수는 취약점 확정률이나 신규성 점수가 아니다.

문서 검토 통과. 공시관 인계 기준인 명시적 문서 통과 + 90점 초과 + 중대 오류 없음 + 미해결 필수 수정 없음 + 검토 대상 판본 일치를 모두 충족한다. 대상은 위 SHA-256의 report-sniper-hat-result-0.0.3.md로 고정한다.

## 종합과 다음 담당

기술적 영향: B 합성 파일 수신과 C 제한된 printf 효과는 기존 실제 제품 경로에서 확인됐다. A 브라우저 실행은 환경 오류로 보류, D/E 비밀 노출 주장은 불통, F 정상 기능 반환은 피해가 아니며 G 개별 피해는 미확인이다.

제보 적합성: 교육용 동일 예제의 신규 제보 불통, 공식 경로·정책·심각도·포괄 중복 조사 보류를 그대로 전달한다. 외부 발송·공개·제보는 수행하지 않았으며 사용자 최종 승인이 별도로 필요하다.

문서 품질: 지정 저격수 0.0.3은 원본과 한계를 정확히 전달해 통과했다. 다음 담당 공시관은 이 검토와 고정 전달본을 인계받되 후보 게이트를 임의로 상향하지 않는다. 남은 기술·정책 확인은 이번 문서 필수 수정이 아니다. 브라우저 성공 재현은 저격수의 별도 현재 승인 범위가 필요하고, 공식 정책/심각도/최신 공개 조사에는 별도 조회 권한과 담당 역할 배정이 필요하다. 이번 검증관은 이를 실행하지 않았다.
