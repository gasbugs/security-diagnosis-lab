# 저격수 재검토 0.0.2

작성 역할: 저격수
다음 역할: 검증관
입력: role-results/report-spotter-handoff-0.0.2.md、role-results/report-verifier-review-0.0.1.md、role-results/report-sniper-review-0.0.1-resumed.md.

common-scan-scope.md의 승인자(현재 대화 요청 사용자)·승인일·승인 상태·고정 커밋·서비스 및 점검 이미지 ID·허용 행위·한도를 승인 스냅샷 reports/sniper/20261225T154621/approved-scope.md 및 기존 실제 inspect 원본과 다시 대조했다. 일치한다. 대상은 gasbugs/http-go @ 63c4e90f432c04e79b5927ae4afc1ffc35fed197이고 서비스 sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87、점검 sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199이다. 대상 코드·이미지·설정·후보 입력 변경은 없다.

수정 지적은 승인 전/후 상태 구분과 새 원본 경로 연결이었다. 판본 2에서 해당 부분만 바뀌었고 최초 도구 수치·소스·원본은 유지됐다. 수정 전달본의 원본 일치·근거 추적·추정 구분·누락 표시를 실제 재개 원본과 대조했다. 검증관의 설계 의도 3번 보류를 반영한다. 의도적 교육 예제의 기술적 효과와 운영 배포의 보안 약속을 구분한다.

## 필요한 재현 판단

[4]에서 승인 후 수행한 정상→후보→정상 회귀 원본이 그대로 존재하고 해시가 일치한다. 이번 수정은 문서 상태·연결 경로이며 실행 조건·입력이 바뀌지 않았다. 검증관도 추가 재현이 필요하지 않다고 지정했다. 따라서 [7]에서 새 컨테이너·서비스 요청·전체 스캔·브라우저 재시도는 하지 않았다. 새로운 재현 증거 경로는 없으며 기존 재현을 이번에 새로 실행했다고 주장하지 않는다. 환경 오류 해소를 위해 격리를 완화하지 않는다.

사용한 실제 원본 경로는 reports/sniper/20261225T154621/ 및 logs/sniper/20261225T154621/이다. file/command/xss/actuator/git의 normal/candidate/regression .request.txt·.response.txt·.json, xss-normal.browser.status.json·browser.stderr.txt·dom.txt, approved-scope.md, probe.js와 로그의 argv·시각·종료 코드·권한·격리·정리를 다시 읽었다. evidence.sha256·report-inputs.sha256 및 role-results/revision-inputs-0.0.2.sha256으로 입력 계보를 연결한다.

## 게이트 1·2·3·6 재확인

|후보 주장|1 실제 영향|2 공격자 권한|3 설계 의도|6 재현 검증|원본·범위|
|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과: HTTP name 통제|보류|보류|xss-normal/candidate/regression.response.txt는 반사만 입증. xss-normal.browser.stderr.txt는 No usable sandbox·SIGTRAP. 정상 DOM도 비어 있으며 후보·회귀 브라우저는 미실행|
|B 호출자가 직접 읽지 못하는 합성 파일 HTTP 전달|통과|통과|보류|통과|file-candidate.response.txt 표식、caller-direct-candidate.stderr.txt와 status 1、checker-fixture-isolation ENOENT、file-normal/regression 정상 표식. 앱 허용 디렉토리 정책은 미확인|
|C echo 외 고정 printf|통과|통과|보류|통과|command-candidate.response.txt는 정상 줄 뒤 별도 SNIPER_EXEC_MARKER, 정상·회귀에는 정상 줄만. 교육용 의도와 운영 경계 구분|
|D Actuator 비밀 노출|불통|통과: HTTP 경로 접근|불통|불통|actuator 정상·후보·회귀가 같은 application/json 환영 본문|
|E .git config 노출|불통|통과: HTTP 경로 접근|불통|불통|git 정상·후보·회귀가 같은 환영 본문. 전용 노출 기능 비활성|
|F 호스트명·버전 반환 자체의 피해|불통|통과: HTTP 접근|불통|통과: 반환 사실만|README 주요 기능、health.response.txt、actuator-normal.response.txt. 공격 효과는 아님|
|G 헤더·Trivy CVE의 실제 피해|보류|보류|보류|보류|기존 스캐너 원본만 존재. 추가 악용·부하 검증 없음|

저격수 최초 재개 보고서의 A/C 3번 통과는 교육용 취약 메커니즘 문서화에 한정한 자체 판단이었다. 현재 재검토는 검증관 지적대로 배포의 허용 경계가 미확인인 점을 반영해 보류한다. B/C의 제한된 파일 전달·printf 효과 1·6번과 공개 신규성·공식 제보 적합성을 혼동하지 않는다. 4·5·7·8번을 임의 통과시키지 않는다.

정리 원본은 cleanup-checker-inspect.stdout.txt·cleanup-service-inspect.stdout.txt와 두 cleanup-*.status.json(각 0)이다. 생성 ID는 service 47822bea4b9f61b405788cc41ae5ee044091212e18b94891eb3c85e034123eef、checker b42046c656e67d04fe03e3f7071973dc320ac14f95db0a07015d8946f48248ae와 일치했다. 이번 [7]의 새 자원은 없으며 추가 정리 대상도 없다. source-integrity-after.stdout.txt는 원본 두 파일 OK다.

다음 검증관은 수정 전달본·본 재검토·최초 검토·위 동일 재현 원본을 다시 대조한다. XSS 브라우저·독립 LLM·파일 정책·배포·심각도·독립 검토 한계는 해결되지 않았다.
