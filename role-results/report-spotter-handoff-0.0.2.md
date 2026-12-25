[전달 정보]
작성 역할: 관측수
다음 역할: 저격수
원본 자료: 현재 진단 디렉토리의 report-spotter-scan-0.0.1.md·source/·reports/·logs/·target.json·images.json·전후 소스 해시를 직접 대조한 실제 원본
판본: 2

[검사 대상]
https://github.com/gasbugs/http-go @ 63c4e90f432c04e79b5927ae4afc1ffc35fed197. 실행 ID 20261225T145244. Go 분석 범위 main.go 1개. 원래 Dockerfile로 빌드한 Ubuntu 22.04 서비스 이미지 http-go-spotter:20261225T145244, 이미지 ID sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87. 동적 대상은 이번 서비스 내부 http://127.0.0.1:8080뿐이었다. 교육용 도구 비교이며 신규 CVE 연구가 아니다. 이 단계는 원본 읽기·전달본 저장만 수행했고 진단을 재실행하지 않았다.

[결과 요약]

|도구|실제 상태·종료 코드|결과와 한계|
|---|---|---|
|Trivy SBOM|완료·0|components 104개|
|Trivy 취약점 스캔|완료·0|OS 76·Go 바이너리 78 경고 항목, 합계 154항목·고유 ID 120개. 개별 CVE 악용이나 실행 도달성 미확인|
|Semgrep|완료·0|공식 p/golang 42규칙·main.go 1파일·1경고·errors []|
|CodeQL|DB 생성·분석 각 0|보안 확장 쿼리 3경고. 분석 Go go1.25.14·CLI 2.27.7·go-queries 1.6.16|
|독립 LLM|미실행·종료 코드 없음|필수 실행 파일 묶음/단일 인증 파일 경로 환경 변수 미제공. 후보·별도 세션 원본 없음|
|Nuclei 문법 검사|완료·0|문법 검증 성공이며 서비스 탐지와 구분|
|Nuclei 탐지|완료·0, 경고 동반|1 JSONL 일치. HTTP 200·text/html·원문 b 태그 반사. 브라우저 실행 확인 아님|
|ZAP Baseline|완료·WARN·2|경고 3종·인스턴스 7개. FAIL-NEW 0|
|ZAP 제한 Full|완료·WARN·2|경고 6종·인스턴스 9개. FAIL-NEW 0. 도구 판정이며 DOM 표식 재현 원본은 없음|

Trivy 0.77.0, Semgrep 1.189.0, Nuclei 3.11.1, ZAP 2.17.1. 경고 수를 확정 취약점 수로 합산하지 않는다. Full 40012와 40026은 별도 DOM 원인이 확인되지 않아 XSS 두 건으로 확정하지 않는다. 40042는 실제 환영 JSON과 대조해야 하며 Actuator 비밀 노출로 승격하지 않는다.

[원본 근거]
경로는 진단 디렉토리 기준이다. 발췌는 아래 JSON 필드와 지정 소스 행에 한정한다. 해시 연결은 evidence-sha256.txt 및 report-source-links.sha256이다.

|주장|원본 위치·발췌 범위|규칙·행·짧은 인용|
|---|---|---|
|고정 대상·무변경|target.json, logs/source-commit.stdout.txt, logs/source-go-files.stdout.txt, source-before.sha256, source-after.sha256, logs/source-integrity.stdout.txt|main.go 및 Dockerfile `OK`. main.go SHA-256 76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1|
|SBOM/SCA|reports/trivy/sbom.cdx.json: components 전체; reports/trivy/vulnerabilities.json: Results[*].Target/Class/Type/Vulnerabilities|ubuntu 22.04 및 usr/src/app/main. 154 항목·120 고유 VulnerabilityID|
|HTML 정적 경고|reports/semgrep/results.json: results[0]、errors、paths; reports/semgrep/results.sarif|go.lang.security.injection.raw-html-format.raw-html-format, source/main.go:57 `fmt.Fprintf`|
|파일·XSS·명령 정적 경고|reports/codeql/results.sarif: runs[0].results 전체와 locations|go/path-injection main.go:60 `os.ReadFile`; go/reflected-xss:57; go/command-injection:69 `sh`, `-c`, `echo `|
|HTML HTTP 반사|reports/nuclei/results.jsonl: 1行の template-id/request/response/matcher-status; templates/http-go-html-reflection.yaml|http-go-lab-html-reflection; `<h1>Hello <b>nuclei-lab-marker</b></h1>`、HTTP 200、text/html|
|Baseline 경고|reports/zap/baseline.json: site[0].alerts; baseline.html, baseline.md|10038 1、10020 1、10021 5 인스턴스|
|Full 경고|reports/zap/full.json: site[0].alerts; full.html, full.md|40026·40012·10038·10020·40042 각 1、10021 4 인스턴스|
|Actuator 주장 한계|reports/zap/full.json: pluginid 40042 instances[0].evidence; source/main.go:26~47、53|`{"data":"Welcome! a0de58adf81c","version":"spotter-lab"}`. 루트 응답과 부합|
|DOM 주장 한계|reports/zap/full.json: pluginid 40026 instances[0].evidence/otherinfo|evidence 빈 문자열、otherinfo는 도구가 기록한 절차. 별도 DOM·콘솔 원본 없음|
|독립 LLM 미실행|reports/llm/not-run.md, llm-input.md|SPOTTER_CODEX_BIN_DIR·SPOTTER_AUTH_FILE 미제공|

실제 argv·시작/종료 UTC·종료 코드는 logs/trivy-sbom.status.json, logs/trivy-vulnerabilities.status.json, logs/semgrep-scan.status.json, logs/codeql-create.status.json, logs/codeql-analyze.status.json, logs/nuclei-validate.status.json, logs/nuclei-scan.status.json, logs/zap-baseline.status.json, logs/zap-full.status.json이다. 각 접두사의 stdout.txt·stderr.txt도 직접 대조했다. 모든 준비·이미지·버전·기동·정리 명령의 목록은 runtime-provenance.md에 있고 해시로 연결된다.

요약은 해석 자료이며 원본을 대신하지 않는다. report-spotter-scan-0.0.1.md SHA-256: c1dee51a5319bf068e7a705cb27307c39c1a184de12726d19c80f91e1dc2a860. tool-evidence.md: 5a5ea7236ea8f5ba162bbb40318899664efe69903a96d0c8dcf6e9b324d2f066. runtime-provenance.md: f986a69c22c60cd679942707c5f5067c0f57232e33ee0501756ff3d8c37fdcf5.

[추정한 내용]
최초 전달본은 정적 경고와 HTTP 반사만 관측한 시점의 기록이다. 승인 후 저격수 재개 원본에서는 호출자 직접 읽기 불가와 합성 파일 HTTP 수신, echo 외 고정 printf 효과를 확인했다. 브라우저 XSS 실행은 환경 오류로 미확인이다. Actuator 및 .git 후보는 정상 환영 JSON과 같아 이번 설정에서 주장한 노출이 성립하지 않았다. 다른 도구 결과를 독립 LLM의 판단으로 사용하지 않는다.

[아직 확인하지 못한 사항]
현재 common-scan-scope.md는 사용자 승인 후 기록되었으며 서비스·점검 이미지 ID와 커밋을 대조했다. 최초 판본의 승인 파일 부재는 당시 중단 이력이고 현재 상태가 아니다. 승인자 실명을 추정하지 않았고 현재 대화의 요청 사용자로 기록했다.
독립 LLM 분석·별도 세션은 계속 미실행이다. 브라우저 정상 기동부터 No usable sandbox·SIGTRAP이 발생하여 실제 DOM 표식·콘솔은 미수집이다. 파일 허용 디렉토리 정책·실제 비밀·외부 배포·후속 침해·심각도·최신 공식 접수 경로·포괄적인 공개 중복은 미확인이다. 같은 대화의 역할 전환은 독립 검토가 아니며 7번 보류다.

[실행 오류와 한계]
기본 Docker 접근은 종료 코드 1 후 승인 절차로 접근 성공 0. Nuclei .nuclei-ignore 없음 오류 2회는 logs/nuclei-scan.stderr.txt에 남아 있으나 1템플릿·1대상·1HTTP 연결·1일치의 원본은 존재한다. 초기 보조 조회·세션 추출의 개별 status 로그와 기존 buildx 플러그인 유무 확인은 미수집이다. 해당 누락을 성공으로 채우지 않는다. 이미지 latest·stable는 가변 태그다.

[환경과 정리]
logs/isolation-service.stdout.txt는 `"none" {}`. logs/health-service.stdout.txt는 `HTTP 200`, 종료 코드 0이며 DAST보다 먼저 실행됐다. 서비스 생성 ID는 a0de58adf81c4d5e95a9fbac0127e5d22498db7511013345fe2d67c5e408084c. lab-container.id、logs/start-service.stdout.txt、logs/cleanup-inspect.stdout.txt를 대조해 일치할 때만 제거했다. logs/cleanup-service.status.json의 docker rm -f 종료 코드 0. 소스 해시 동일. 다른 컨테이너·이미지·캐시 삭제 없음. 저격수는 제거된 ID를 재사용하면 안 된다.

[공통 문서 기준 적용]
원본 일치: 충족. 기존 도구 수치와 최초 시점 기록은 유지하고 승인 후 현재 상태를 분리했다.
근거 추적: 충족. 아래 재개 보고서·원본 경로·해시 연결을 추가했다.
추정 구분: 충족. 실제 파일 수신·printf 효과·HTML 반사·브라우저 환경 오류·미확인을 구분했다.
누락 표시: 충족. 독립 LLM·브라우저 원본 미수집과 제보 관련 미확인을 유지했다. 이 자체 점검은 독립 검토·취약점 확정·제보 승인이 아니다.

[승인 후 재개 근거 — 검증관 지적 항목만 갱신]
수정 근거: role-results/report-verifier-review-0.0.1.md의 전달 품질 1·2번 지적. 본 단계는 원본 읽기·문서 수정만 수행했다. 기존 도구 수치나 원본을 바꾸지 않았다.

정상 저격수 입력은 role-results/report-sniper-review-0.0.1-resumed.md이며, report-sniper-review-0.0.1.md는 승인 전 중단 기록으로 보존된다. 승인 전 양식은 role-results/common-scan-scope-before-user-approval-20261225.md이다. 현재 승인 스냅샷: reports/sniper/20261225T154621/approved-scope.md, SHA-256 36d42d8bf05f32606801374208c756284a4f807bf96217c5fddf9a8e9694ede4.

대상 커밋과 서비스 이미지 ID는 최초 판본과 같다. 점검 이미지는 mcr.microsoft.com/playwright:v1.66.1-noble / sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199이다. images.json은 관측수 당시 이미지 목록이며 새 점검 이미지는 logs/sniper/20261225T154621/image-checker.stdout.txt·inspect-checker.stdout.txt와 승인 스냅샷에 연결된다. 새 컨테이너는 서비스 47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef, 점검 b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae다.

|재개 후 관측|정확한 원본 경로·발췌 범위|해석 한계|
|---|---|---|
|파일 수신|reports/sniper/20261225T154621/file-normal.response.txt、file-candidate.response.txt、file-regression.response.txt의 HTTP200·본문; logs/sniper/20261225T154621/caller-direct-candidate.stderr.txt·status.json、operator-fixtures.stdout.txt、checker-fixture-isolation.stdout.txt|UID1001 직접 읽기 거부·별도 호출자 파일시스템 ENOENT와 HTTP 합성 표식 수신 확인. 앱 허용 디렉토리 정책은 없으므로 경로 이탈까지 확정하지 않음|
|printf 효과|reports/sniper/20261225T154621/command-normal.response.txt、command-candidate.response.txt、command-regression.response.txt의 본문|정상 한 줄과 후보의 별도 SNIPER_EXEC_MARKER 줄 구분. 실제 장악·지속성 미입증|
|XSS 환경 오류|reports/sniper/20261225T154621/xss-normal.browser.status.json·browser.stderr.txt·dom.txt 및 xss-normal/candidate/regression.response.txt|HTML script 원문 반사만 확인. No usable sandbox·SIGTRAP, 비어 있는 DOM. 브라우저 성공으로 세지 않음|
|노출 주장 대조|reports/sniper/20261225T154621/actuator-normal/candidate/regression.response.txt 및 git-normal/candidate/regression.response.txt|정상과 후보가 같은 환영 JSON, 이번 설정의 Actuator 비밀·git config 노출 아님|
|승인·격리·정리|reports/sniper/20261225T154621/approved-scope.md、service-container.id、checker-container.id; logs/sniper/20261225T154621/inspect-service.stdout.txt、inspect-checker.stdout.txt、cleanup-checker-inspect.stdout.txt、cleanup-service-inspect.stdout.txt、cleanup-checker.status.json、cleanup-service.status.json|두 생성 ID와 제거 직전 ID 일치, 제거 각 0. 기존 컨테이너 조작 없음. 추가 부재 inspect는 미수집|

위 표에서 슬래시로 병기한 normal/candidate/regression은 각각 별도 파일명이다. 동일 디렉토리에 각 요청 정의 .request.txt·수신 .json·요약 .json도 있다. 요청 정의는 도구가 전송 전에 기록한 내용이며 네트워크 패킷 캡처라고 주장하지 않는다. 각 실제 명령의 argv·시각·종료 코드는 logs/sniper/20261225T154621/*.status.json과 같은 접두사의 stdout/stderr다. 전체 원본 해시: reports/sniper/20261225T154621/evidence.sha256, 입력 연결: reports/sniper/20261225T154621/report-inputs.sha256.

설계·신규성 기준은 source/docs/vuln-version.md:3,13~15,21 및 source/README.md의 주요 기능과 대조한다. 의도적 공개 교육 예제에서 효과가 재현돼도 공식 제보 적합성·배포 보안 경계 위반은 별도다. 검증관의 3번 보류 및 A/B/C의 신규 제보 관점 8번 불통을 다음 검토에서 유지한다. 새로운 증거를 얻기 위한 환경 완화나 추가 재현은 본 수정 범위가 아니다.
