[전달 정보]
작성 역할: 관측수
다음 역할: 저격수
원본 자료: 현재 진단 디렉토리의 report-spotter-scan-0.0.1.md·source/·reports/·logs/·target.json·images.json·전후 소스 해시를 직접 대조한 실제 원본
판본: 1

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
정적 분석은 name→HTML, path→서버 파일 읽기, message→셸 실행 흐름을 경고했다. 별도 저격수의 브라우저 DOM 표식·직접 읽기 불가 권한과 HTTP 파일 수신·고정 printf 표식이 입증되기 전 실제 효과는 미확인이다. ZAP의 Actuator 경고는 코드와 환영 JSON에 비추어 오탐 가능성이 높지만 저격수 정상/후보/회귀 요청 대조는 하지 않았다. 다른 도구의 후보를 독립 LLM의 판단으로 쓰지 않았다.

[아직 확인하지 못한 사항]
common-scan-scope.md 자체가 없다. 승인자·승인일·승인 상태·현재 대상·이미지 ID 일치·후보별 허용 행위·한도 모두 확인할 수 없다. 다른 문서나 사용자 [1]의 도구 승인으로 이를 대체할 수 없다. [4]는 이 입력 오류에서 멈춰야 한다.
독립 LLM 결과 및 세션 원본, 저격수의 reports/sniper/<run>/·logs/sniper/<run>/ 재현 원본, 정상→후보→정상 회귀, 브라우저 DOM·콘솔, 합성 파일 권한·수신, 고정 printf 효과는 미수집이다. 외부 노출·실제 비밀·후속 침해·DoS·개별 CVE 악용·공식 제보 경로·CVSS·공개 중복은 확인하지 않았다. 같은 대화의 역할 전환은 독립 검토가 아니다.

[실행 오류와 한계]
기본 Docker 접근은 종료 코드 1 후 승인 절차로 접근 성공 0. Nuclei .nuclei-ignore 없음 오류 2회는 logs/nuclei-scan.stderr.txt에 남아 있으나 1템플릿·1대상·1HTTP 연결·1일치의 원본은 존재한다. 초기 보조 조회·세션 추출의 개별 status 로그와 기존 buildx 플러그인 유무 확인은 미수집이다. 해당 누락을 성공으로 채우지 않는다. 이미지 latest·stable는 가변 태그다.

[환경과 정리]
logs/isolation-service.stdout.txt는 `"none" {}`. logs/health-service.stdout.txt는 `HTTP 200`, 종료 코드 0이며 DAST보다 먼저 실행됐다. 서비스 생성 ID는 a0de58adf81c4d5e95a9fbac0127e5d22498db7511013345fe2d67c5e408084c. lab-container.id、logs/start-service.stdout.txt、logs/cleanup-inspect.stdout.txt를 대조해 일치할 때만 제거했다. logs/cleanup-service.status.json의 docker rm -f 종료 코드 0. 소스 해시 동일. 다른 컨테이너·이미지·캐시 삭제 없음. 저격수는 제거된 ID를 재사용하면 안 된다.

[공통 문서 기준 적용]
현재 존재하는 증거 범위에서 원본 일치(위 수치·대상·코드), 근거 추적(위 경로·규칙·행·해시), 추정 구분(HTTP 관측과 스캐너·추정 분리), 누락 표시(미실행·승인 문서·재현 원본 부재)를 각각 문서화했다. 전체 요구의 필수 원본인 독립 LLM 분석과 다음 단계 승인 문서는 없다. 따라서 완전한 전달본 검토는 입력 오류로 멈추며 점수·통과 판정을 부여하지 않는다. 이 전달본은 현존 증거의 제한 인계다. 취약점 확정·독립 검토·재현 승인·외부 제보 승인이 아니다.
