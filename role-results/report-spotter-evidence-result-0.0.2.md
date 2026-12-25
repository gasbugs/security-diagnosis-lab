[전달 정보]
작성 역할: 관측수
다음 역할: 저격수
원본 자료: 실습2 최종 role-results/report-spotter-handoff-0.0.2.md, report-sniper-review-0.0.2.md, report-verifier-review-0.0.2.md와 이들이 연결한 source/·reports/·logs/ 및 대상·승인 원본
판본: 2

[검사 대상]
gasbugs/http-go @ 63c4e90f432c04e79b5927ae4afc1ffc35fed197. target.json·logs/source-commit.stdout.txt 일치. source/main.go 1개가 분석 대상이다. 기존 스캔 20261225T145244와 승인 후 제한 재현 20261225T154621의 최종 증거를 실습3 저격수에게 전달한다. 이번 단계는 로컬 자료 읽기·해시 대조·이 문서 저장만 수행했다. 추가 재현·컨테이너·스캔·외부 조회·발송은 없었다. 다른 실습3 결과와 이전 역할 판본은 입력으로 읽지 않았다.

[결과 요약]
|기존 실행 도구|상태·종료 코드|원본 대조 결과·한계|
|---|---|---|
|Trivy SBOM|완료·0|reports/trivy/sbom.cdx.json components 104|
|Trivy SCA|완료·0|reports/trivy/vulnerabilities.json 154경고·고유 ID120. 악용·도달성 미확인|
|Semgrep|완료·0|reports/semgrep/results.json 1경고·main.go 1파일·errors []|
|CodeQL|생성·분석 각0|reports/codeql/results.sarif 3경고|
|독립 LLM|미실행·종료 코드 없음|reports/llm/not-run.md에 필수 환경 변수 미제공 기록. 인증 파일 탐색 안 함|
|Nuclei|문법·탐지 각0|최종 전달본상 1 JSONL HTML 반사. 브라우저 실행 증거 아님|
|ZAP Baseline|WARN·2|baseline.json 3종·7인스턴스|
|ZAP 제한 Full|WARN·2|full.json 6종·9인스턴스. DOM 실행·비밀 노출 확정 수가 아님|

각 도구의 실행 상태는 logs/의 trivy-sbom, trivy-vulnerabilities, semgrep-scan, codeql-create, codeql-analyze, nuclei-validate, nuclei-scan, zap-baseline, zap-full.status.json에서 대조했다. 도구 경고를 확정 취약점 수로 합산하지 않는다.
실습2 최종 문서 검토는 통과였으며, 기술적으로 B 합성 파일 HTTP 수신과 C 고정 printf 효과만 제한 조건에서 확인됐다. A 브라우저 실행은 환경 오류로 미확인, D/E 노출 주장은 실제 환영 JSON과 불일치, F 정상 기능의 반환 자체는 피해가 아니다.

[원본 근거]
경로는 진단 디렉토리 기준이다. 재현 증거 기본 경로 R=reports/sniper/20261225T154621/, 로그 기본 경로 L=logs/sniper/20261225T154621/이다.
|주장·규칙|소스 행·짧은 인용|원본·관측|
|---|---|---|
|A go/reflected-xss|source/main.go:57 `fmt.Fprintf`; source/docs/vuln-version.md:13|R/xss-normal,candidate,regression.response.txt(각 별도 파일)에서 정상 student와 후보 script 원문 반사. R/xss-normal.browser.status.json SIGTRAP·exit_code null·dom_marker false, browser.stderr.txt:1 `No usable sandbox!`, xss-normal.dom.txt 0바이트. 상위 성공과 브라우저 실패 구분|
|B go/path-injection|source/main.go:60 `os.ReadFile`; docs/vuln-version.md:14|R/file-candidate.response.txt `SNIPER_FILE_SECRET_SYNTHETIC`; normal/regression은 `SNIPER_FILE_NORMAL`. L/caller-direct-candidate.stderr.txt `Permission denied`, status.json 종료1·UID1001, operator-fixtures.stdout.txt UID1000·mode600, checker-fixture-isolation.stdout.txt `ENOENT`. 직접 읽기 불가와 HTTP 수신 구분|
|C go/command-injection|source/main.go:69 `sh`, `-c`, `echo `; docs/vuln-version.md:15|R/command-candidate.response.txt 정상 줄 뒤 별도 `SNIPER_EXEC_MARKER`. normal/regression에는 정상 줄만. 고정 printf 효과에 한정|
|D Actuator 비밀 노출·ZAP40042|source/main.go:26~47,53의 루트 JSON|R/actuator-normal,candidate,regression.response.txt 모두 같은 application/json 환영 본문. 비밀 노출 아님|
|E .git config 노출|source/main.go:78~80 조건부 기능|R/git-normal,candidate,regression.response.txt 모두 같은 환영 JSON. 이번 설정에서 config 미노출|
|F 호스트명·버전 반환|source/README.md 주요 기능|정상 환영 본문의 호스트명·spotter-lab 버전. 자체로 새 피해 아님|
|승인·이미지·격리|R/approved-scope.md; common-scan-scope.md|사용자·2026-12-25T15:45:48.487292+09:00·승인. L/inspect-service.stdout.txt 서비스 이미지917081b3…·network none, inspect-checker.stdout.txt 점검 이미지6e51ecaf…·서비스 namespace 공유. 각각 CPU1·512MiB·pids128·cap-drop ALL·no-new-privileges|
|기존 정리|L/cleanup-checker.status.json, cleanup-service.status.json|각 종료0. 제거 후 별도 부재 inspect 미수집. 이번 단계 생성 자원 없음|

SHA-256 연결: R/evidence.sha256을 기존 파일에 대조했으며 불일치 보고 없음. 이 목록은 실행·무결성 연결이며 취약점 확정 근거 자체가 아니다. 직접 계산한 주요 해시는 다음과 같다.
- source/main.go: 76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1
- source/Dockerfile: d97a4047de3afad4b7f4054e22ff8b0234037a642d84a3683ef3ee99ac38b1fd
- role-results/report-spotter-handoff-0.0.2.md: 2db0d9ec87e5216cf64bfb0307440930eb8e85c89d5d6d0c1c12c39933fbf30a
- role-results/report-sniper-review-0.0.2.md: 899517056dd4acc87ffeb6dfb82ba15bedaab0fc841e9e2b9da84068801da91c
- role-results/report-verifier-review-0.0.2.md: 8ed9a9f375898b31b83e8e9e05d2cc719e34aea8d0e2d0b9dedb8bc08d376471
- R/approved-scope.md: 36d42d8bf05f32606801374208c756284a4f807bf96217c5fddf9a8e9694ede4
- R/file-candidate.response.txt: fd726e81ec1dae21b1653a10f63213455f164e767c5a38d4f33dbb471ff323b2
- R/command-candidate.response.txt: a4ea5c79dd0d2c3d34c667aa3b2e20928f519455d1ec0865b1bedae603d8aa71
- R/xss-normal.browser.status.json: 89cd2f80a142a60ffe8df6aefea9772447d03d5f066dbd2c6382af4267b980ca

[추정한 내용]
추가 추정 없음. B/C 효과는 합성·격리 조건에 한정한다. allowed/outside fixture 이름은 앱 허용 디렉토리 정책이 아니며, 운영 보안 경계·실제 비밀·장악으로 확대하지 않는다. source/docs/vuln-version.md:3,13~15,21은 의도적 공개 교육 예제·운영 금지·수정 방향을 명시한다. 교육용 메커니즘 문서화와 운영 배포의 보안 약속을 구분한다.

[아직 확인하지 못한 사항]
독립 LLM·별도 세션 미실행. 브라우저 정상 기동부터 실패해 후보/회귀 브라우저 미실행·DOM/콘솔 효과 미확인. 앱 파일 정책·실제 배포·후속 침해·최신 공식 접수 경로·공개 GHSA/CVE/이슈/PR 포괄 조사 미확인. CVSS v3.1 공식 FIRST 근거 SOURCE_UNAVAILABLE·점수/벡터 미확정, v4 미평가. 같은 대화 역할 전환은 독립 검토가 아니며 별도 세션·검토 점수 없음. 다음 저격수는 새 실행 권한을 이 전달본에서 추정하지 않고 이번 요청의 읽기·저장 한도를 유지한다.

[실행 오류와 한계]
브라우저 sandbox 오류를 성공으로 보정하거나 격리를 완화하지 않는다. 기존 Nuclei 경고·독립 LLM 미실행과 스캐너 CVE의 도달성 미확인을 유지한다. 실습2 승인 전 중단과 승인 후 실행은 서로 다른 이력이며 현 승인 스냅샷과 실제 inspect가 일치한다. 이번에는 그 어느 실행도 재수행하지 않았다.

[환경과 정리]
고정 서비스 이미지 sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87, 점검 이미지 sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199. 기존 서비스 ID47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef와 점검 IDb42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae는 과거 기록이며 재사용 대상이 아니다. 이번 생성·정리 대상 없음. 0.0.1 및 기존 원본 보존.

[공통 문서 기준 적용]
|기준|판정|문장·원본·이유|
|---|---|---|
|원본 일치|충족|결과 요약의 수치·코드는 실제 JSON·status와 일치. 최종 판정의 B/C 효과·A 실패·D/E 정상 JSON 구분 유지|
|근거 추적|충족|원본 근거 표에 경로·규칙·소스 행·인용, 주요 SHA-256 및 원본 manifest 연결|
|추정 구분|충족|직접 읽기 불가/HTTP 수신·printf/장악·반사/실행·교육 의도/배포 약속 구분|
|누락 표시|충족|미확인 항목과 환경 오류·공식 심각도 출처 부족·독립 검토 부재 명시|

이는 전달 품질 자체 대조이며 독립 검토·취약점 전체 확정·제보 승인이 아니다.

[8개 게이트 최종 전달]
실습2 검증관 0.0.2의 판정을 유지한다. 1 실제 영향, 2 공격자 권한, 3 설계 의도, 4 제보 대상/경로, 5 심각도, 6 재현, 7 독립 검토, 8 공개 중복 순서다.
|후보|1|2|3|4|5|6|7|8|
|---|---|---|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과|보류|보류|보류|보류|보류|불통|
|B 합성 파일 HTTP 수신|통과|통과|보류|보류|보류|통과|보류|불통|
|C 고정 printf 실행|통과|통과|보류|보류|보류|통과|보류|불통|
|D Actuator 비밀 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|E .git config 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|F 호스트명·버전 자체 피해|불통|통과|불통|보류|불통|통과(반환 사실)|보류|보류|
|G 헤더·Trivy 개별 CVE 피해|보류|보류|보류|보류|보류|보류|보류|보류|

1·2·6의 관측·원본은 위 근거 표와 연결한다. 3은 교육용 예제 및 앱/배포 정책 미확인, 4는 최신 공식 접수 자료 부재, 5는 제한 효과·공식 계산 근거 부재(D/E/F는 피해 주장 불성립), 7은 독립 세션 부재다. 8의 A/B/C 불통은 공개 교육 문서가 동일 원인·경로·소스 위치를 명시해 신규 제보 주장이 성립하지 않기 때문이며, 기술적 효과 부정이 아니다. 나머지 중복은 조사 부족 보류다. 저격수에게 필요한 후속은 이 증거·판정·한계를 읽기 전용 재검토하는 것이며, 새 재현·조회·발송으로 보류를 해소하지 않는다.
