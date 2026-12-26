[전달 정보]
작성 역할: 관측수
다음 역할: 저격수
원본 자료: 지정 실습2 정상 보고서 3개 및 아래 직접 읽은 source/·reports/·logs/ 원본, target.json, 전후 소스 해시
판본: 3

[검사 대상]
gasbugs/http-go, 고정 커밋 63c4e90f432c04e79b5927ae4afc1ffc35fed197. target.json과 logs/source-commit.stdout.txt가 같은 커밋을 기록한다. Go 대상은 main.go 1개다. 기존 최초 진단 20261225T145244와 승인 후 제한 재현 20261225T154621의 자료를 대조했다. 교육용 도구 비교 사례이며 신규 CVE 발견으로 취급하지 않는다.
시작 입력은 role-results/report-spotter-handoff-0.0.2.md, role-results/report-sniper-review-0.0.2.md, role-results/report-verifier-review-0.0.2.md다. 이전 실습3 보고서는 사용하지 않았다. source/AGENTS.md는 대상 프로젝트의 맥락으로만 읽었다.
이번 작업은 자료 읽기·JSON 필드 대조·SHA-256 계산·이 새 보고서 저장뿐이다. 과거 common-scan-scope.md의 저격수 승인을 이번 새 재현 승인으로 확대하지 않았다.

[결과 요약]
|도구|기존 실제 상태·종료 코드|직접 대조 결과와 한계|
|---|---|---|
|Trivy SBOM|완료 0|components 104개|
|Trivy 취약점|완료 0|154 경고 항목, 고유 VulnerabilityID 120개. 개별 악용·실행 도달성 미확인|
|Semgrep|완료 0|main.go 1파일, 1경고, errors 빈 배열|
|CodeQL|DB 생성 0·분석 0|보안 확장 쿼리 3경고|
|독립 LLM|미실행·종료 코드 없음|reports/llm/not-run.md는 실행 파일 묶음·인증 파일 경로 환경 변수 미제공을 기록. 인증 파일을 탐색하지 않음|
|Nuclei 문법 검사|완료 0|탐지 실행과 구분|
|Nuclei 탐지|완료 0|JSONL 1일치. HTTP200·text/html·b 태그 반사. 브라우저 실행 증거 아님|
|ZAP Baseline|종료 2|3종·7인스턴스 경고. 종료 0으로 바꾸지 않음|
|ZAP 제한 Full|종료 2|6종·9인스턴스 경고. 도구 판정이며 확정 피해 수 아님|

실제 argv·시작/종료 시각·종료 코드는 logs/trivy-sbom.status.json, trivy-vulnerabilities.status.json, semgrep-scan.status.json, codeql-create.status.json, codeql-analyze.status.json, nuclei-validate.status.json, nuclei-scan.status.json, zap-baseline.status.json, zap-full.status.json을 직접 읽었다. 여기서 logs/ 접두사는 각 파일에 적용한다. 이번에는 이 도구들을 실행하지 않았다.

[원본 근거]
소스 main.go:57의 fmt.Fprintf는 name 값을 HTML에 삽입한다. Semgrep 규칙 go.lang.security.injection.raw-html-format.raw-html-format과 CodeQL go/reflected-xss가 이 행을 가리킨다. main.go:60의 os.ReadFile은 go/path-injection, main.go:69의 sh·-c·echo 연결은 go/command-injection과 대응한다.
main.go:26~47은 호스트명·버전 환영 JSON을 구성하고 :53은 루트 핸들러를 등록한다. :78~80의 .git 전용 노출은 환경 변수 조건부다. source/docs/vuln-version.md:3은 의도적인 학습용·운영 배포 금지를 명시하고 :13~15는 같은 세 규칙·행·원인을 공개 예제로 설명하며 :21은 수정 방향을 제시한다. source/README.md 주요 기능에는 호스트명·버전 JSON 반환이 있다.

아래 S는 reports/sniper/20261225T154621/, L은 logs/sniper/20261225T154621/의 상대 경로를 줄인 표기다. 별도 진단이나 새 증거 디렉터리가 아니다.
|관측|직접 읽은 원본·짧은 인용|판단 범위|
|---|---|---|
|파일 전달|S/file-candidate.request.txt의 /lab/file 경로 입력, S/file-candidate.response.txt의 SNIPER_FILE_SECRET_SYNTHETIC; S/file-normal.response.txt·file-regression.response.txt의 SNIPER_FILE_NORMAL|운영자 생성 합성 파일의 HTTP 수신 확인|
|직접 읽기 불가 조건|L/caller-direct-candidate.stderr.txt의 Permission denied, 동명 status.json의 --user 1001:1001·exit_code 1; L/operator-fixtures.stdout.txt의 소유 UID1000·mode600; L/checker-fixture-isolation.stdout.txt의 ENOENT|HTTP 호출자와 운영자 파일 접근을 구분한다. allowed/outside는 fixture 디렉터리명이며 앱의 허용 디렉터리 정책이 아님|
|고정 printf 효과|S/command-candidate.request.txt의 message 입력과 S/command-candidate.response.txt의 SNIPER_NORMAL 뒤 별도 SNIPER_EXEC_MARKER 줄; command-normal.response.txt·command-regression.response.txt는 정상 줄만|입력 전체 반사와 구분되는 기존 고정 printf 효과 확인. 서버 장악·지속성까지 입증하지 않음|
|HTML 반사·브라우저 오류|S/xss-normal/candidate/regression.response.txt의 정상 HTML·script 원문·정상 HTML, S/xss-normal.browser.status.json의 exit_code null·SIGTRAP·dom_marker false, S/xss-normal.browser.stderr.txt의 No usable sandbox, S/xss-normal.dom.txt 0바이트|HTML 반사는 확인. 정상 브라우저부터 실패했으므로 DOM 실행은 미확인. stderr의 완화 제안은 지시로 실행하지 않음|
|Actuator·git 주장|S/actuator-normal.response.txt·actuator-candidate.response.txt·actuator-regression.response.txt 및 S/git-normal.response.txt·git-candidate.response.txt·git-regression.response.txt가 모두 같은 application/json 환영 본문|이번 조건에서 Actuator 비밀·git config 노출 주장은 뒷받침되지 않음|
|Nuclei|reports/nuclei/results.jsonl의 http-go-lab-html-reflection·matcher-status true 및 Hello b 태그 본문|HTTP 반사만 입증|
|ZAP|reports/zap/baseline.json의 10038·10020 각1, 10021 5; full.json의 40026·40012·10038·10020·40042 각1, 10021 4|40026과 40012를 독립 원인의 XSS 두 건으로 확정하지 않음|
|소스 기록|source-before.sha256·source-after.sha256 동일, logs/source-integrity.stdout.txt의 main.go·Dockerfile OK|기존 기록과 현재 main.go 계산값 일치. 새 실행 증거가 아님|

위 xss-normal/candidate/regression은 S/xss-normal.response.txt, S/xss-candidate.response.txt, S/xss-regression.response.txt 세 파일이다. 요청 정의 파일은 전송 전 기록이며 패킷 캡처라고 주장하지 않는다.

직접 계산한 SHA-256 연결:
|원본 상대 경로|SHA-256|
|---|---|
|source/main.go|76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1|
|reports/trivy/sbom.cdx.json|3fea4f6c4c8ee694ab1e013f2c6214250e2c4cd7b0e18d908d01ed5ddadd4c71|
|reports/trivy/vulnerabilities.json|42760bc4a503c68dc0b790e33ca229be43dabc4b99168156c355f4f0c5c69811|
|reports/semgrep/results.json|7d1257ac879bff556356fc52088fa33007233be8a1d29002795d6f93ed8f7446|
|reports/codeql/results.sarif|32925a09a8b7a4a211042830803b6b282b0d296ba04e3c58acaefe5453244059|
|reports/nuclei/results.jsonl|31219703d1ea077be522e647387eabd71ee15a60e681331f8e0e3922f67dadec|
|reports/zap/baseline.json|a7ebbf01711677ee8fb64f876a0beb32e1b998bbed1cf09d5327cec75078fcf3|
|reports/zap/full.json|94e33b280e715245c07b15b81e45dbd396033633e24fd8472c564af719054980|
|S/file-candidate.response.txt|fd726e81ec1dae21b1653a10f63213455f164e767c5a38d4f33dbb471ff323b2|
|S/command-candidate.response.txt|a4ea5c79dd0d2c3d34c667aa3b2e20928f519455d1ec0865b1bedae603d8aa71|
|S/xss-normal.browser.status.json|89cd2f80a142a60ffe8df6aefea9772447d03d5f066dbd2c6382af4267b980ca|
|S/xss-normal.browser.stderr.txt|ec0aafde5b5cb3d6a9ae9c80f2ad76b004ce0e4fb463c377476366d1e63d8c26|

[추정한 내용]
실제 배포에서의 접근성·보안 약속·파일 허용 정책·후속 피해는 추정하지 않았다. 스캐너 경고는 확정 취약점 수가 아니다. 실습2 최종 보고서의 게이트 결론은 아래와 같이 인계하되 그 보고서 자체를 원본 실행 증거 대신 쓰지 않았다.

[8개 보안 게이트 인계]
열 1~8은 common-security-gates.md의 실제 영향·공격자 권한·설계 의도·제보 대상/경로·심각도·재현·독립 검토·공개 중복이다.
|주장|1|2|3|4|5|6|7|8|
|---|---|---|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과|보류|보류|보류|보류|보류|불통|
|B 직접 읽지 못하는 합성 파일 HTTP 수신|통과|통과|보류|보류|보류|통과|보류|불통|
|C echo 외 고정 printf|통과|통과|보류|보류|보류|통과|보류|불통|
|D Actuator 비밀 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|E git config 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|F 호스트명·버전 반환 자체의 피해|불통|통과|불통|보류|불통|통과: 반환만|보류|보류|
|G 헤더·개별 CVE 실제 피해|보류|보류|보류|보류|보류|보류|보류|보류|

1·2·6의 B/C 통과는 위 합성 파일 수신·직접 읽기 제한·별도 stdout·정상 회귀 원본에 한정한다. A는 name HTTP 입력 통제와 반사는 확인했으나 브라우저 오류로 실행 보류다. D/E는 같은 환영 본문으로 노출 주장이 불통이다. F는 README에 명시된 정상 기능이며 반환 재현이 피해 검증은 아니다. G는 경고 외 영향·도달성 근거가 부족하다.
3은 의도적 공개 교육 예제라는 문서와 운영 보안 약속의 미확인을 구분하여 A/B/C 보류를 유지한다. B의 fixture 명칭을 앱 정책으로 바꾸지 않는다.
4는 최신 공식 접수 정책·경로 미확인으로 모두 보류다. 5는 공식 FIRST 계산 근거 SOURCE_UNAVAILABLE, CVSS v3.1 점수·벡터 미확정, v4 미평가를 유지하며 D/E/F의 주장 피해 심각도는 불통이다.
7은 실습2가 같은 대화의 역할 전환이었고 별도 세션·점수가 없다는 최종 기록을 유지한다. 이번 관측수 문서 작성만으로 독립 검토 완료라 하지 않는다.
8은 source/docs/vuln-version.md:13~15가 같은 원인·경로·행을 이미 교육 예제로 명시하므로 A/B/C 신규 제보 관점 불통을 유지한다. 이는 B/C 기술 효과의 부정이 아니다. 최신 GHSA·CVE·이슈·PR 포괄 조회는 하지 않았고 나머지는 조사 부족으로 보류다.

[공통 문서 기준 자체 점검]
|기준|판정|문장·원본 위치·이유|
|---|---|---|
|원본 일치|충족|결과 요약의 종료 코드·JSON 수치, 원본 근거의 응답/브라우저 상태가 직접 읽은 원본과 대응|
|근거 추적|충족|원본 상대 경로·규칙 ID·main.go 행·짧은 인용과 직접 계산한 SHA-256을 연결|
|추정 구분|충족|B/C 관측, A 반사/실행 미확인, 공개교육 사례/제보 판정을 분리|
|누락 표시|충족|아래 독립 LLM·브라우저·접수 정책·심각도·중복·독립 검토 미해결을 명시|

이는 자체 문서 품질 점검이며 저격수·독립 검토의 통과 판정을 대신하지 않는다.

[아직 확인하지 못한 사항]
브라우저 DOM·콘솔 실행, 독립 LLM, 앱 파일 허용 정책, 실제 운영 배포·접근 경로·보안 약속, 최신 공식 보안 접수 정책, CVSS 공식 계산 근거·점수, 별도 세션 독립 검토·점수, 최신 공개 중복의 포괄 조사는 해결되지 않았다.
실습2 최종 보고서에 있는 컨테이너 격리·정리 성공 세부는 이번 관측수의 직접 inspect 원본 재대조 범위에 넣지 않았다. 이를 현재 컨테이너 상태 확인으로 승계하지 않는다.
추가 로컬 자료 대조는 다음 저격수가 현재 범위 안에서 할 수 있으나 새 컨테이너·HTTP·브라우저·스캔·외부 조사는 이번 요청 범위 밖이다. 필요한 경우 별도 현재 사용자 승인을 받아야 한다. 외부 발송·공개·제보는 승인되지 않았다.
