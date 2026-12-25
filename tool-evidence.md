# 실제 도구 원본 대조
현재 실행의 원본만 사용했다. 전체 명령·시각·종료 코드는 runtime-provenance.md와 logs/*.status.json, 원본 해시는 evidence-sha256.txt를 참조한다.

|도구|실행 상태 / 종료 코드|원본과 발췌 범위|관측 / 한계|
|---|---|---|---|
|Trivy 0.77.0 SBOM|완료 / 0|reports/trivy/sbom.cdx.json: components 전체|구성요소 104개. 취약점 스캔과 별도 출력|
|Trivy SCA|완료 / 0|reports/trivy/vulnerabilities.json: Results[*].Target, Class, Type, Vulnerabilities 전체|OS ubuntu 22.04 76항목, Go 바이너리 78항목, 총 경고 항목 154개·고유 VulnerabilityID 120개. DB 다운로드 성공. 실행 도달성·개별 CVE 악용 미확인|
|Semgrep 1.189.0|완료 / 0|reports/semgrep/results.json: results, errors, paths 및 results.sarif; logs/semgrep-scan.stderr.txt|공식 p/golang 42규칙, main.go 1파일, results 1건, errors []. raw-html-format 규칙 main.go:57|
|CodeQL 2.27.7|DB 생성·분석 완료 / 각 0|reports/codeql/results.sarif: runs[*].results 전체; logs/codeql-create.*, logs/codeql-analyze.*|3경고: go/path-injection:60, go/reflected-xss:57, go/command-injection:69. Go 도구 go1.25.14, go-queries 1.6.16, go-all 9.0.1. 이는 빌드 Dockerfile의 Go 1.21과 구분|
|독립 LLM|미실행 / 종료 코드 없음|reports/llm/not-run.md, llm-input.md|SPOTTER_CODEX_BIN_DIR 및 SPOTTER_AUTH_FILE 미제공. 별도 세션·events·candidates.md·Daybreak 기록 미수집. 인증 경로를 탐색하거나 내용을 읽지 않음|
|Nuclei 3.11.1 문법 검사|완료 / 0|logs/nuclei-validate.stderr.txt 전체|All templates validated successfully. 서비스 탐지와 별개|
|Nuclei 서비스 탐지|완료 / 0, 경고 동반|reports/nuclei/results.jsonl: 1번째 JSON의 template-id, request, response, matcher-status; logs/nuclei-scan.stderr.txt|1일치. status 200 + text/html + <h1>Hello <b>nuclei-lab-marker</b></h1> 조건. .nuclei-ignore 파일 누락 오류 2회가 있으나 1템플릿·1대상·1 HTTP 연결·1일치가 실제 기록됨|
|ZAP 2.17.1 Baseline|완료, WARN / 2|reports/zap/baseline.json: site[*].alerts 전체; baseline.html, baseline.md; logs/zap-baseline.*|경고 규칙 3종, 인스턴스 7개. 10038 1, 10020 1, 10021 5. FAIL-NEW 0, WARN-NEW 3|
|ZAP 제한 Full|완료, WARN / 2|reports/zap/full.json: site[*].alerts 전체; full.html, full.md; logs/zap-full.*|경고 규칙 6종, 인스턴스 9개. 40026·40012·10038·10020·40042 각 1, 10021 4. FAIL-NEW 0, WARN-NEW 6. -m 1 -T 5, 활성 검사 2분·호스트당 2스레드|

소스 대조: source/main.go 54~75행의 교육용 주석과 세 handler. 57행 `fmt.Fprintf`에 name, 60행 `os.ReadFile`에 path, 69행 `sh -c`에 message가 연결된다. 이는 정적 관찰이며 파일 수신·명령 printf 표식 효과를 실제로 재현했다는 뜻이 아니다.

HTTP 관측: Nuclei 원문 response에는 HTTP 200·text/html·이스케이프되지 않은 b 태그가 있다. 브라우저 DOM 표식 실행 기록은 없다. ZAP 40012·40026은 도구 판정이며 별도의 두 XSS 원인으로 확정하지 않는다. 40026의 instances[0].evidence는 빈 문자열이고 otherinfo는 도구가 기술한 절차다. 저격수 브라우저의 원본 DOM·콘솔·정상/후보/회귀는 미수집이다.

ZAP 40042의 instances[0].evidence는 `{"data":"Welcome! a0de58adf81c","version":"spotter-lab"}`이다. source/main.go 26~47행과 53행의 루트 처리로 설명되는 환영 JSON이며, 이 자료로 Spring Actuator 비밀 노출을 확정하지 않는다. 호스트명·버전·헤더 경고는 별도 보안 효과가 입증되지 않았다. .git 전용 재현·합성 파일 권한 대조·고정 printf 재현도 수행하지 않았다.

누락: 독립 LLM 결과, 저격수 재현 원본, common-scan-scope.md, CVSS 공식 계산·공식 접수 정책·공개 중복 조사. 확정 취약점 합계나 신규 CVE 주장을 만들지 않는다. 현재 사용자의 도구 진단 승인으로 저격수 승인을 대체하지 않는다.
