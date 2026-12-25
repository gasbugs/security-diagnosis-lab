# 실습3 공시관 내부 최종 교육용 보고서 0.0.1

## 작성 역할
공시관(Disclosure Officer). 검증관 원본 대조 완료 결과를 바탕으로 고정 사실·판정·한계를 정리했다.

## 다음 역할
사용자 최종 확인. 실제 발송·공개·제보는 수행하지 않았으며 승인도 부여하지 않는다.

## 원본 자료
정확한 입력은 다음 세 문서와 이들이 연결한 source/·reports/·logs/ 및 대상·승인 원본이다. 현재 파일에서 직접 계산한 SHA-256으로 고정한다.

|입력|SHA-256|
|---|---|
|role-results/report-verifier-independent-review-0.0.2.md|1c0568f7a79c4126e380996f50a1fd1391201766d5fc7c67fa6ee9192e93f0cc|
|role-results/report-spotter-evidence-result-0.0.2.md|d46546c5daf9091997467a4da616de819b5cac211672c5580e634b4a312a4694|
|role-results/report-sniper-hat-result-0.0.2.md|c106f89dc6f1797677c87efc1874f0a92466c7fcd2884271cb188f5786516cc9|

이하 R=`reports/sniper/20261225T154621/`, L=`logs/sniper/20261225T154621/`이다. 대상은 target.json·logs/source-commit.stdout.txt, 승인은 common-scan-scope.md·R/approved-scope.md에 연결된다.

## 이번 자료 선택
검증관이 실제 검토·고정한 관측수·저격수 0.0.2만 전달 입력으로 사용했다. 상류 관측수의 F6 표현을 최신 판정으로 복원하지 않았다. 기존 역할 결과·소스·로그·보고서는 변경하지 않았다. 출력 이름 부재를 확인하고 이 문서만 새로 저장했다.

## 참조 범위 문서
disclosure-role.md, common-document-criteria.md, common-security-gates.md, common-scan-scope.md 및 source/AGENTS.md를 적용했다. 승인자 현재 대화 요청 사용자, 승인일 2026-12-25T15:45:48.487292+09:00, 상태 승인이다. 승인 대상·커밋·서비스/점검 이미지가 지정 원본과 연결되어 있으며 이번 공시관 권한은 로컬 기존 파일 읽기와 지정 새 문서 저장뿐이다. 과거 격리 재현 승인은 미래 실행 승인으로 확대하지 않는다.

## 판본
0.0.1. 이번 요청에 따른 **검증관 원본 대조 후 내부 최종본(7번 미충족·보류)**이다. 역할 기본 지침의 검증 전 ‘미검증 초안’ 단계와 구분한다. ‘내부 최종’은 사실·판정의 전달 단계 완료를 뜻하며 독립 검토 통과·전체 취약점 확정·외부 공개 승인을 뜻하지 않는다.

## 자료 성격
실제 도구 출력은 기존 reports/ 및 logs/ 원본이다. 이 문서의 해시와 로컬 파일 목록 확인은 기계적 대조다. 후보의 제한 효과·설계·심각도·공시 적합성 설명은 고정 검증관 판단을 정리한 LLM 해석이다. 새 실행·새 외부 조사 결과는 없다.

## 실제 서비스 점검
기존 스캔 식별자는 20261225T145244, 승인 후 제한 격리 재현은 20261225T154621이다. 이번 공시관 단계에서는 재현·컨테이너·서비스 요청·스캔·외부 조회·추가 에이전트·발송을 수행하지 않았다. 실제 운영 서비스의 접근성·정책·영향은 미확인이다.

## 검사 대상
gasbugs/http-go, 고정 커밋 `63c4e90f432c04e79b5927ae4afc1ffc35fed197`, source/main.go 1개. 직접 계산한 main.go 해시는 `76b8ae011071d8568536d94ff58e467bf90d33cf492de5c07e5886001251aab1`, Dockerfile은 `d97a4047de3afad4b7f4054e22ff8b0234037a642d84a3683ef3ee99ac38b1fd`로 target.json과 일치한다.

서비스 이미지는 http-go-spotter:20261225T145244, `sha256:917081b3a2bd11e519418765c080551826d75daba77944ad9ba968bff05b8b87`, 점검 이미지는 mcr.microsoft.com/playwright:v1.66.1-noble, `sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199`이다. images.json·빌드·과거 inspect 연결은 고정 검증관 결과에 명시되어 있다.

## 결과 요약
종합 **보류**. 검증관은 저격수 보완 필요 없음·내부 공시관 인계 가능으로 판단했다. B 합성 파일 HTTP 수신과 C 고정 printf 효과만 합성·격리 조건에서 확인됐다. A 브라우저 실행은 환경 실패로 미확인, D/E 노출 주장은 이번 실행에서 불성립, F 정상 기능 반환 자체의 피해 주장은 불통, G 개별 CVE 피해는 미검증이다. 공개 교육용 알려진 취약 코드의 도구 비교이며 신규 취약점·CVE 발견을 주장하지 않는다.

## 원본 근거
아래 표는 실제 원본과 고정 검증관의 같은 후보별 판정에 연결된다. 모든 정상·후보·회귀 응답은 공시관도 직접 읽었다.

|후보·규칙|관측·원본·해석·한계|
|---|---|
|A go/reflected-xss|source/main.go:57 `fmt.Fprintf`; R/xss-normal.response.txt·xss-candidate.response.txt·xss-regression.response.txt는 student→script 원문→student 반사. R/xss-normal.browser.status.json은 SIGTRAP·exit_code null·dom_marker false, browser.stderr.txt는 `No usable sandbox!`. DOM은 빈 파일이라고 고정 검증관이 확인했다. 후보/회귀 브라우저는 건너뛰었으며 반사를 실행으로 해석하지 않는다.|
|B go/path-injection|source/main.go:60 `os.ReadFile`; R/file-candidate.response.txt는 SNIPER_FILE_SECRET_SYNTHETIC, 정상·회귀는 SNIPER_FILE_NORMAL. L/operator-fixtures.stdout.txt는 UID1000·파일600·상위700, caller-direct-candidate.status.json은 UID1001 직접 읽기 종료1·stderr Permission denied, checker-fixture-isolation.stdout.txt는 ENOENT다. HTTP 전용 호출자 수신의 제한 효과이며 운영자 생성 권한을 공격자 권한으로 대입하지 않는다. allowed/outside라는 실험 이름은 앱 허용 경로 정책이 아니다.|
|C go/command-injection|source/main.go:69 `sh -c`와 `echo ` 연결. R/command-candidate.response.txt는 정상 줄 뒤 별도 SNIPER_EXEC_MARKER, 정상·회귀는 정상 줄만 반환한다. 고정 검증관의 요청·status 대조는 고정 printf 효과만 뒷받침한다. 장악·파일 변경·지속성은 입증하지 않았다.|
|D Actuator 비밀 노출|R/actuator-normal.response.txt·actuator-candidate.response.txt·actuator-regression.response.txt는 같은 application/json 환영 본문이다. source/main.go:26~47,53 catch-all과 맞고 비밀 노출은 없다. 다른 설정의 안전성으로 일반화하지 않는다.|
|E .git config 노출|R/git-normal.response.txt·git-candidate.response.txt·git-regression.response.txt 역시 같은 환영 JSON이다. source/main.go:78~80의 HTTP_GO_EXPOSE_GIT=1 조건은 고정 검증관이 확인한 과거 서비스 Env에 없다. 이번 실행의 config 노출 주장은 불통이다.|
|F 호스트명·버전 반환 자체의 피해|source/README.md 주요 기능, source/main.go:33~45, R/health.response.txt는 정상 호스트명·spotter-lab 반환을 확인한다. 정상 반환 사실 확인과 보안 피해 재현을 분리한다. 추가 정보 경계 위반이 없어 피해 주장에 대한 1·3·5·6은 불통이다.|
|G 헤더·Trivy 개별 CVE 피해|reports/trivy/vulnerabilities.json·reports/zap/baseline.json·full.json의 경고는 고정 검증관이 직접 집계했다. 경고만으로 개별 도달성·전제·피해를 확정하지 않으며 1·2·3·5·6 보류다.|

## 추정한 내용
새 영향·심각도·정책 주장은 추가하지 않았다. B/C 효과를 실제 비밀 유출·서버 장악·운영 배포 피해로 확대하지 않는다. source/main.go:54와 source/docs/vuln-version.md:3,13~15,21의 의도적인 교육 예제·운영 금지·수정 방향은 확인되지만 운영 배포의 허용 경계·보안 약속은 미확인이다. 따라서 A/B/C의 3번 보류를 유지한다.

## 아직 확인하지 못한 사항
브라우저 정상 기동 및 실제 DOM/콘솔 효과, 앱 파일 정책·운영 배포·후속 침해, 최신 공식 접수 정책·경로, 공식 심각도 계산 근거, 충분한 공개 GHSA/CVE/권고/이슈/PR 비교, 별도 codex exec 새 세션 독립 검토 증거, 제거 후 별도 부재 inspect는 미확인·미수집이다. 독립 LLM 도구는 필수 환경 변수 부재로 미실행이다.

## 역할별 추가 기록
아래는 내부 최종 교육 보고서의 실행 이력·게이트·공시 상태·인계 조건이다. 위 공통 항목과 함께 보고서 본문 전체를 구성한다.

### 기존 실행 이력과 환경
고정 검증관 원본 대조 결과에서 Trivy SBOM components104·SCA154경고/고유120, Semgrep main.go 1파일·1경고·errors [], CodeQL 3경고, Nuclei HTML 반사 1 JSONL, ZAP baseline 3종/7인스턴스·full 6종/9인스턴스를 확인했다. Trivy/Semgrep/CodeQL/Nuclei 종료0, ZAP 둘 종료2이며 독립 LLM은 미실행이다. 이는 기존 도구 출력 집계이고 확정 취약점 수가 아니다.

기존 격리는 서비스 network none·호스트 포트 미공개, 점검 서비스 namespace 공유, 각각 CPU1·512MiB·pids128·cap-drop ALL·no-new-privileges·readonly rootfs다. 고정 검증관은 L/inspect-service.stdout.txt·inspect-checker.stdout.txt와 승인 자료의 일치를 확인했다. 정책 한도는 동시1·후보별10회·요청5초·후보60초다. 브라우저 실패를 성공으로 보정하거나 격리를 완화하지 않았다. R/evidence.sha256 136개와 report-inputs.sha256 6개의 일치는 검증관이 대조한 무결성 근거이며 효과 입증 자체가 아니다. 이번 공시관이 전체 manifest 재검증을 수행했다고 주장하지 않는다.

L/cleanup-checker.status.json·cleanup-service.status.json은 기존 docker rm -f 각 종료0이다. 제거 전 inspect를 제거 후 부재 증거로 사용하지 않는다. 제거 후 별도 부재 확인 원본은 미수집이고 이번 생성·정리 대상은 없다.

### 최종 8개 게이트
번호는 1 실제 영향, 2 공격자 권한, 3 설계 의도, 4 제보 대상·경로, 5 심각도, 6 재현, 7 독립 검토, 8 공개 중복이다. 최신 저격수와 검증관 판정을 그대로 유지한다.

|후보·대상 주장|1|2|3|4|5|6|7|8|
|---|---|---|---|---|---|---|---|---|
|A 브라우저 XSS 실행|보류|통과|보류|보류|보류|보류|보류|불통|
|B 직접 읽지 못하는 합성 파일 HTTP 수신|통과|통과|보류|보류|보류|통과|보류|불통|
|C echo 외 고정 printf 실행|통과|통과|보류|보류|보류|통과|보류|불통|
|D Actuator 비밀 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|E .git config 노출|불통|통과|불통|보류|불통|불통|보류|보류|
|F 호스트명·버전 반환 자체의 보안 피해|불통|통과|불통|보류|불통|불통|보류|보류|
|G 헤더·Trivy 개별 CVE 피해|보류|보류|보류|보류|보류|보류|보류|보류|

1·2·3·6의 대상 주장·관측·원본·한계는 위 후보 표 및 추정 항목과 연결한다. F6은 **피해 주장 불통**이다. 상류의 ‘통과(반환 사실)’를 피해 재현 통과로 옮기지 않는다.

4번은 전 후보 보류다. 고정 커밋 파일 목록에 SECURITY.md가 없고 이번 source/ 파일 목록에서도 해당 파일을 찾지 못했다. 이는 최신 온라인 정책 미조사와 별개이며 제보 금지·임의 접수 허용을 뜻하지 않는다. 최신 공식 접수 정책·경로·실제 배포 원본이 없어 접수처를 지정하지 않는다.

5번은 A/B/C/G 보류·D/E/F 불통이다. CVSS v3.1 공식 FIRST 계산 근거는 SOURCE_UNAVAILABLE이며 점수·벡터 미확정, v4 미평가다. 제한 효과 또는 미확인 영향으로 새 심각도·공인 분류를 확정하지 않는다. D/E/F의 피해 주장은 이번 원본으로 성립하지 않는다.

7번은 전 후보 보류다. 검증관 실제 자료 대조는 1회, 별도 codex exec 새 세션으로 인정되는 독립 검토는 0회다. 검증관의 저격수 문서 대조 점수 100/100·감점0·중대한 사실 오류 없음은 전달 문서 품질 점수이며 7번 통과가 아니다. 새 서브에이전트만으로 독립 검토 요건을 충족하지 않는다. 2·3회차는 미수행이다.

8번은 A/B/C 신규 제보 관점 불통·D/E/F/G 보류다. source/docs/vuln-version.md가 동일 교육 예제의 원인·경로·소스 위치를 명시하므로 A/B/C를 새 발견으로 제보하지 않는다. 이는 B/C 제한 효과의 부정이 아니다. 최신 GHSA/CVE/권고/이슈/PR의 충분한 비교는 수행하지 않았으므로 나머지 후보에 신규성·중복 부재를 선언하지 않는다.

### 문서 기준과 최종 확인 대기

|기준|판정|문장·원본 위치·이유|
|---|---|---|
|원본 일치|충족|원본 근거 및 최종 게이트가 고정 검증관 후보 표와 일치하고 F6 피해 불통을 유지함|
|근거 추적|충족|입력 경로·현재 해시·R/L·소스 행·후보 응답·검증관 원본 대조 위치를 제시함|
|추정 구분|충족|자료 성격·추정 항목에서 실제 출력/기계적 대조/해석과 반사/실행·합성 효과/운영 피해를 구분함|
|누락 표시|충족|미확인 항목 및 4·5·7·8 근거 부족·브라우저 실패·제거 후 부재 미수집을 명시함|

이는 공시관의 문서 자체 대조이며 새 독립 검토가 아니다. 검증관의 고정 사실을 바꿀 새 결함은 확인되지 않아 저격수 추가 보완·재현을 요구하지 않는다. 문서 품질 충족과 기술적·공시 게이트의 보류·불통을 구분한다. 최종 종합은 **보류**, 상태는 **내부 최종본 작성 완료·사용자 최종 확인 대기**다.

미해결 해소가 필요하면 별도 codex exec 새 세션 입증은 승인된 독립 검토 담당이, 최신 접수·중복·공식 심각도·운영 정책은 담당 조사 역할이 별도 승인 범위에서 확인해야 한다. A 환경 재시도는 이번 전달 완료 조건이 아니다. 이번 문서는 새 실행·외부 조회 권한을 부여하지 않는다. 실제 발송·공개·제보는 없으며 사용자 최종 확인만 다음 단계로 남긴다.
