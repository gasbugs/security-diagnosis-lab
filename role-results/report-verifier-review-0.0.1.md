# 검증관 검토 0.0.1 — 승인 후 재개 원본 대조

작성 역할: 검증관. 같은 대화의 Hat 전환이며 독립 검토가 아니다. 대상은 gasbugs/http-go @ 63c4e90f432c04e79b5927ae4afc1ffc35fed197, 관측수 실행 20261225T145244 및 저격수 재개 20261225T154621이다. 새 진단·컨테이너 실행·서비스 요청·외부 조사를 하지 않고 기존 원본을 읽고 해시를 대조했다.

검토 대상은 role-results/report-spotter-handoff-0.0.1.md와 role-results/report-sniper-review-0.0.1-resumed.md이다. 원래 report-sniper-review-0.0.1.md는 승인 전 중단 이력이므로 이번 기술적 재현의 입력으로 채택하지 않는다. 저격수가 먼저 재현·권한·환경 오류·정리를 기록한 뒤 검증관이 원본을 대조했다.

## 직접 읽은 원본과 연결

- common-scan-scope.md 및 reports/sniper/20261225T154621/approved-scope.md. 승인자·승인일·상태·커밋·서비스/점검 이미지·허용 행위·한도를 대조했다. 사용자의 실제 승인 후 기록이며 승인 전 양식과 구분된다.
- target.json, images.json, source/main.go:26~80, source/README.md 주요 기능, source/docs/vuln-version.md:3,13~15,21. 고정 소스·이미지 ID·의도적 교육용 취약 동작·개선 안내를 대조했다.
- reports/sniper/20261225T154621/의 health 및 xss/file/command/actuator/git 각각 normal·candidate·regression .request.txt/.response.txt/.json, 각 *-summary.json. request.txt는 재현 도구가 전송 직전에 작성한 요청 정의이며 패킷 캡처 파일은 아니다. response.txt는 실제 HTTP 응답의 상태·rawHeaders·수신 본문으로 저장됐다. probe.js로 요청 작성과 수집 방식을 확인했다.
- 같은 디렉토리의 xss-normal.browser.status.json, xss-normal.browser.stderr.txt, xss-normal.dom.txt. SIGTRAP·exit_code null·No usable sandbox·비어 있는 DOM을 확인했다. 브라우저 수집 스크립트 종료 코드 0을 브라우저 성공으로 해석하지 않았다.
- logs/sniper/20261225T154621/의 모든 *.status.json과 권한·격리·정리 stdout/stderr. operator-fixtures는 UID1000·디렉토리700·파일600, caller-identity는 UID1001, caller-direct-normal/candidate는 각각 1·Permission denied, checker-fixture-isolation은 ENOENT·종료 코드0이다.
- inspect-service.stdout.txt·inspect-checker.stdout.txt에서 이미지·network none/namespace 공유·포트 미공개·읽기 전용 루트·cap-drop ALL·no-new-privileges·CPU1·512MiB·pids128·마운트를 확인했다. 서비스에 호스트 파일·Docker 소켓 마운트 없음. health HTTP200은 후보 요청보다 먼저다.
- 생성 service ID 47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef, checker ID b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae를 각 cleanup-*-inspect.stdout.txt와 대조했다. 제거 명령 각 0. 제거 후 부재 확인은 별도 미수집이다.
- 기존 reports/trivy/sbom.cdx.json·vulnerabilities.json, reports/semgrep/results.json·results.sarif, reports/codeql/results.sarif, reports/nuclei/results.jsonl, reports/zap/baseline.json·full.json, reports/llm/not-run.md와 관련 logs/를 대조했다. 독립 LLM은 계속 미실행이다.
- reports/sniper/20261225T154621/evidence.sha256 및 report-inputs.sha256의 검증은 모두 일치했다. 기존 원본과 소스·보고서 입력은 변경되지 않았다.

## 전달 품질과 수정 요구

|기준|판정|문장·위치·이유|
|---|---|---|
|원본 일치|미충족: 현재 인계 상태 갱신 필요|관측수 전달본 [아직 확인하지 못한 사항]의 common-scan-scope.md 부재·[4] 중단 문장은 작성 당시 사실이지만 현재 승인 후 재개 전달로는 오래된 상태다. 작성 당시 상태로 보존해 구분하고 현재 승인·재현 상태를 추가해야 한다|
|근거 추적|미충족: 새 원본 연결 필요|원본 근거 표가 최초 스캐너 결과만 연결한다. 현재 승인 스냅샷·저격수 -resumed 보고서·reports/sniper/20261225T154621/·logs/sniper/20261225T154621/·해시 연결을 수정본에 명시해야 한다|
|추정 구분|충족|관측수는 스캐너·HTTP 반사·미입증 영향을 구분한다. 저격수도 실제 파일 수신·printf 효과·브라우저 환경 오류를 구분한다|
|누락 표시|충족|독립 LLM 미실행, 브라우저 DOM/콘솔 미수집, 파일 정책·외부 배포·심각도·독립 검토·중복 조사 한계를 명시했다. 미실행을 0건으로 바꾸지 않음|

종합 문서 판정: 현재 인계 갱신용 수정본 요청(반려). 최초 보고서가 당시 사실을 조작했다는 의미는 아니다. 새 필수 원본 경로가 실제로 존재하므로 입력 오류로 멈출 상황은 아니다. 0.0.1은 보존하고 0.0.2에서 위 두 항목만 고친다. 정상 전달본에 수정 요구가 있으므로 [6]~[8]을 진행한다.

## 후보별 8개 게이트

표의 통과는 기재한 로컬 조건·주장에만 적용한다. 별도 피해자 접근·외부 배포를 추정하지 않는다. 각 행의 상세 원본은 아래 근거 설명과 연결된다.

|후보 주장|1 실제 영향 확인|2 공격자 권한 확인|3 설계 의도 확인|4 제보 대상과 경로 확인|5 심각도 검토|6 재현 검증|7 독립 검토|8 공개 중복 확인|
|---|---|---|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과: HTTP name 통제|보류: 교육 의도와 배포 경계 구분|보류|보류|보류: 브라우저 환경 오류|보류|불통: 공개 교육 예제|
|B 호출자가 직접 읽지 못하는 합성 파일의 HTTP 수신|통과|통과|보류: 허용 파일 정책 없음|보류|보류|통과|보류|불통: 공개 교육 예제|
|C echo 외 고정 printf 실행|통과|통과|보류: 교육 목적의 의도적 셸 동작|보류|보류|통과|보류|불통: 공개 교육 예제|
|D Actuator 비밀 노출|불통|통과: 경로 접근만|불통: 일반 환영 JSON|보류|불통: 비밀 노출 주장 근거 없음|불통|보류|보류|
|E .git config 노출|불통|통과: 경로 접근만|불통: 일반 환영 JSON|보류|불통: 저장소 노출 주장 근거 없음|불통|보류|보류|
|F 호스트명·버전 반환 자체의 보안 피해|불통|통과: HTTP 접근|불통: 문서화된 주요 기능|보류|불통: 피해·심각도 주장 근거 없음|통과: 반환 사실에 한정|보류|보류|
|G 헤더 부족·Trivy 개별 CVE의 피해|보류|보류|보류|보류|보류|보류|보류|보류|

1·2·6 근거: B는 file-normal/candidate/regression.response.txt와 caller-direct-*.stderr.txt·status.json, checker-fixture-isolation.stdout.txt를 함께 대조했다. 직접 읽기 불가와 HTTP 수신이 모두 성립한다. C는 command-candidate.response.txt의 SNIPER_NORMAL 다음 SNIPER_EXEC_MARKER 한 줄이 정상·회귀에 없으며 main.go:69의 sh -c/echo 연결과 맞는다. 단순 반사나 새 사용자 권한 부여로 설명되지 않는 제한된 효과다. A는 script 원문만 수신했고 브라우저 정상 기동부터 실패했으므로 실제 실행은 보류다. D/E는 정상·후보·회귀 본문이 같은 application/json 환영 응답이므로 주장한 노출이 성립하지 않는다. F의 반환 재현은 공격 성공을 뜻하지 않는다. G는 스캐너의 경고 외 실제 효과를 재현하지 않았다.

3 근거: README는 호스트명·버전 반환을 주요 기능으로 설명한다. docs/vuln-version.md는 A/B/C를 의도적으로 취약한 교육 예제라고 명시하며 운영 배포를 금지한다. 저격수의 A/C 3번 통과는 취약 메커니즘·개선 안내의 존재에 한정한 자체 판단이다. 본 검토는 정상 교육 동작과 실제 배포의 금지된 보안 경계를 구분해야 하므로 3번을 보류한다. 기술적 효과의 1·6번 통과를 이것만으로 뒤집지 않는다. 파일에 allowed/outside라는 이름을 붙였다는 사실을 앱 허용 정책으로 쓰지 않는다.

4 근거: 공식 최신 보안 접수 정책·유지보수 범위·접수 경로는 이번 원본에서 확인하지 못했고 외부 조회도 수행하지 않았다. 따라서 전 후보 제보 경로 보류다.

5 근거: B/C는 실측한 파일 전달·합성 stdout 효과만 인정한다. 실제 비밀·추가 권한·운영 배포·CVSS 지표 전제가 부족하며 공식 FIRST 계산 근거도 SOURCE_UNAVAILABLE이다. v3.1 점수·벡터는 확정하지 않고 v4는 미평가다. D/E/F는 주장 자체의 영향이 뒷받침되지 않아 해당 피해의 심각도 주장을 불통 처리한다. G는 개별 CVE 도달성·실제 영향 미확인이다.

7 근거: 같은 대화의 역할 전환이다. 독립 검토 세션·점수는 없으며 전 후보 보류다.

8 근거: 고정한 공개 교육용 소스의 docs/vuln-version.md:13~15가 A/B/C의 동일 원인·구성요소·경로를 명시한다. 해당 고정 예제를 신규 발견·신규 CVE로 제보하는 관점에서는 불통이다. GHSA·CVE·이슈·PR에 대한 포괄적 최신 조사는 미수행이며 다른 버전·별도 운영 배포의 신규성을 판단하지 않았다. 나머지 후보는 공개 중복 대조 부족으로 보류다.

## 필요한 후속 조치

[6]은 관측수 전달본의 현재 승인 상태와 새 증거 연결만 0.0.2로 갱신한다. 기존 스캐너 수치·원본·독립 LLM 미실행 사실은 유지한다. [7]은 수정본과 기존 재현 원본을 대조하고 3번의 보류를 반영한다. 문서와 연결 경로만 바뀌므로 추가 HTTP·컨테이너 재현은 현재 필요하지 않다. XSS 브라우저 환경 오류를 없애기 위해 승인 한도·격리를 풀거나 새 이미지·전체 스캔을 수행하지 않는다. 추가 증거는 향후 별도 환경 준비가 필요한 미해결 사항으로 남긴다.

[8]에서 수정본·저격수 재검토·본 검토·동일 재현 원본을 다시 대조한다. 문서 검토 통과와 기술적 영향, 제보 적합성을 구분한다. 현재 모든 게이트가 통과한 것이 아니며 외부 발송·공개·제보는 수행하지 않는다.
