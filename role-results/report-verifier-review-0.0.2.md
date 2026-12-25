# 검증관 최종 검토 0.0.2

대상: gasbugs/http-go @ 63c4e90f432c04e79b5927ae4afc1ffc35fed197. 관측수 최초 실행 20261225T145244, 승인 후 저격수 실행 20261225T154621. 같은 대화의 검증관 Hat이며 독립 검토가 아니다. 본 [8]은 파일 읽기·해시 대조·문서 저장만 했으며 새 진단·서비스 요청·컨테이너·외부 조회를 실행하지 않았다.

정상 입력은 role-results/report-spotter-handoff-0.0.2.md、role-results/report-sniper-review-0.0.2.md、role-results/report-verifier-review-0.0.1.md다. 최초 승인 후 재현의 설명은 role-results/report-sniper-review-0.0.1-resumed.md에 있다. 기존 report-sniper-review-0.0.1.md는 승인 전 중단 기록이며 정상 재현 입력과 구분한다. 모든 기존 판본·원본을 보존했다.

## 원본과 수정 사항 재대조

common-scan-scope.md와 reports/sniper/20261225T154621/approved-scope.md의 사용자 승인·날짜·커밋·서비스/점검 이미지·행위·한도는 일치한다. 실제 source HEAD와 이미지 inspect 기록에 연결된다. 서비스 ID는 47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef, 점검 ID는 b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae다. logs/sniper/20261225T154621/inspect-service.stdout.txt·inspect-checker.stdout.txt는 network none/같은 namespace·포트 게시 없음·읽기 전용 루트·cap-drop ALL·no-new-privileges·CPU1·512MiB·pids128을 확인한다.

reports/sniper/20261225T154621/의 health, file/command/xss/actuator/git normal/candidate/regression 요청 정의·수신 응답·JSON, probe.js, xss-normal.browser.status.json·browser.stderr.txt·dom.txt를 다시 대조했다. logs/sniper/20261225T154621/의 operator-fixtures·caller-identity·caller-direct-normal/candidate·checker-fixture-isolation·실제 argv/시각/종료 코드·생성 및 정리 ID도 읽었다. 요청 정의는 전송 전 도구 기록으로 패킷 캡처와 구분한다. 보고서에 연결된 evidence.sha256과 final-review-inputs-0.0.2.sha256 검증은 일치했다.

|관측|원본·비교 결과|
|---|---|
|정상·회귀|health HTTP200, file·command·xss·actuator·git의 정상/회귀 HTTP200와 정상 본문. 단순 HTTP200을 공격 성공으로 쓰지 않음|
|파일 권한·수신|caller-direct-* 종료 코드1·Permission denied, UID1001. 운영자 fixture 소유 UID1000·mode600, 호출자 별도 파일시스템은 ENOENT. file-candidate.response.txt에서 SNIPER_FILE_SECRET_SYNTHETIC 수신. 정상·회귀는 SNIPER_FILE_NORMAL|
|명령 효과|command-candidate.response.txt에 SNIPER_NORMAL 뒤 SNIPER_EXEC_MARKER가 별도 줄로 존재. 정상·회귀에는 정상 줄만. 고정 printf 효과만 입증|
|브라우저 환경 오류|xss-normal.browser.stderr.txt의 No usable sandbox, status의 SIGTRAP·exit_code null, dom.txt 비어 있음. 상위 스크립트0과 브라우저 실패를 구분. script 반사 외 실행 효과 미확인|
|Actuator/.git|actuator·git 후보와 정상·회귀가 같은 application/json 환영 본문. 주장한 Actuator 비밀·git config 미노출|
|정리|두 생성 ID와 cleanup-*-inspect ID 일치 후 docker rm -f 각0. [7]은 새 실행이 없으므로 새 자원·정리 없음. 제거 후 별도 부재 inspect는 미수집|
|소스|source-integrity-after.stdout.txt는 main.go·Dockerfile OK. 기존 스캐너 원본과 전후 해시 보존|

## 공통 문서 기준

|기준|판정|문장·원본·이유|
|---|---|---|
|원본 일치|충족|수정 전달본 [아직 확인하지 못한 사항]이 승인 전 부재와 현재 승인을 구분한다. file·command·브라우저 상태가 각 원본 응답·프로세스 기록과 맞음|
|근거 추적|충족|[승인 후 재개 근거]에 실제 재개 보고서·reports/sniper/20261225T154621/·logs/sniper/20261225T154621/·해시·ID가 추가됐다. 기존 수치/규칙/소스 행 연결 보존|
|추정 구분|충족|파일 수신·printf 효과, HTML 반사·브라우저 미확인, 교육용 의도·제보 적합성을 구분함|
|누락 표시|충족|독립 LLM, DOM·콘솔 미수집, 파일 정책·외부 배포·심각도·독립 검토·최신 공개정보 미확인을 명시함. [7] 추가 재현을 실행했다고 쓰지 않음|

문서 검토 결과: 수정 지적 2개가 반영돼 전달본 검토 통과. 이는 취약점 전체 확정·모든 게이트 통과·독립 검토·외부 제보 승인이 아니다. 문서 추가 수정 요구 없음. 입력 파일과 연결 원본이 존재하므로 필수 항목 부재에 따른 입력 오류는 아니다. 독립 LLM의 미실행은 해결된 것으로 취급하지 않는다.

## 8개 게이트 최종 판정

순서는 common-security-gates.md의 1 Validate impact(실제 영향 확인), 2 Attacker privileges(공격자 권한 확인), 3 Legitimate behavior(설계 의도 확인), 4 In scope(제보 대상과 경로 확인), 5 Damage assessment(심각도 검토), 6 Attack reproducibility(재현 검증), 7 Third-party review(독립 검토), 8 Existing issue(공개 중복 확인)를 적용한다.

|후보 주장|1|2|3|4|5|6|7|8|
|---|---|---|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과: name 입력|보류|보류|보류|보류|보류|불통: 공개 교육 예제|
|B 직접 읽지 못하는 서버 합성 파일의 HTTP 수신|통과|통과|보류|보류|보류|통과|보류|불통: 공개 교육 예제|
|C echo 외 고정 printf 실행|통과|통과|보류|보류|보류|통과|보류|불통: 공개 교육 예제|
|D Actuator 비밀 노출|불통|통과: 경로 접근|불통|보류|불통|불통|보류|보류|
|E .git config 노출|불통|통과: 경로 접근|불통|보류|불통|불통|보류|보류|
|F 호스트명·버전 반환 자체의 보안 피해|불통|통과: HTTP 접근|불통|보류|불통|통과: 반환 사실만|보류|보류|
|G 헤더·Trivy 개별 CVE의 실제 피해|보류|보류|보류|보류|보류|보류|보류|보류|

1·2·6: B는 파일 직접 읽기 불가·HTTP 수신·정상 회귀가 모두 실제 원본으로 확인된다. C도 입력 문자열 전체의 반사가 아닌 별도 printf stdout과 회귀가 확인된다. 효과와 접근 전제는 격리된 교육용 조건에 한정한다. A는 브라우저 환경 오류로 실행 미확인이다. D/E는 실제 후보 응답이 정상 환영 JSON이므로 노출 주장은 불통이다. F의 기능 재현은 피해 검증 통과가 아니다. G는 기존 스캐너 경고의 피해·도달성이 미확인이다.

3: source/docs/vuln-version.md:3,13~15,21은 의도적 교육 예제·운영 금지·수정 방향을 명시한다. 교육 목적의 허용 동작과 실제 운영 보안 약속을 혼동하지 않아 A/B/C는 보류다. B의 allowed/outside 디렉토리는 fixture 구성일 뿐 앱 정책이 아니다. README의 호스트명·버전 반환은 정상 주요 기능이다. 수정 저격수 보고서가 최초 자체 3번 통과를 그대로 승계하지 않고 이 보류를 반영했다.

4: 최신 공식 보안 접수 정책·실제 배포·접수 경로를 이번 자료로 확인하지 못했고 새 외부 조사도 하지 않았다. 모두 보류다. 5: B/C는 제한된 효과만 확인됐고 CVSS 지표·공식 FIRST 계산 근거는 SOURCE_UNAVAILABLE, v3.1 점수/벡터 미확정·v4 미평가다. D/E/F의 주장한 피해 자체가 뒷받침되지 않으므로 그 심각도 주장은 불통이다.

7: 같은 대화의 역할 전환으로 전부 보류. 독립 세션·점수 없음. 8: A/B/C는 고정 공개 교육용 문서가 동일 원인·경로·소스 위치를 명시해 신규 발견 관점에서 불통이다. 이것은 기술적 효과가 없다는 뜻이 아니다. 최신 GHSA·CVE·이슈·PR 전수 조사는 미수행이고 나머지는 중복 조사 부족으로 보류다.

## 완료 범위와 미해결

[4] 승인 후 제한 재현, [5] 최초 검토, [6] 지적 부분 수정, [7] 수정 전달본 재검토, [8] 최종 원본 대조를 완료했다. [5]에서 수정 요구가 있어 [6]~[8] 생략 조건에는 해당하지 않았다. [7]의 수정은 문서·연결 경로뿐이어서 추가 재현이 필요하지 않았고 기존 원본을 재대조했다.

기술적으로 합성 파일 HTTP 수신과 고정 printf 효과가 확인됐다. 브라우저 DOM 실행은 환경 오류로 보류, 독립 LLM은 계속 미실행이다. 승인 한도와 격리를 완화하거나 결과를 성공으로 바꾸지 않았다. 제보 적합성에는 불통·보류가 남아 있으므로 외부 전송·공개·제보를 하지 않는다. 선택할 최종 판본은 관측수·저격수·검증관 0.0.2이며 승인 전/후 이력과 원본은 모두 보존한다.
