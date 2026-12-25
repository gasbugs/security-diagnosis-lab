# 보안 진단 역할·공통 기준 파일

파일명의 접두어는 담당 역할을 나타냅니다. `spotter-`는 관측수, `sniper-`는 저격수, `verifier-`는 검증관, `disclosure-`는 공시관입니다. `common-`는 특정 역할이 아닌 공통 기준·범위입니다.

## 역할 지침

| 파일 | 담당 역할 | 수행 작업 |
| --- | --- | --- |
| [spotter-input.md](spotter-input.md) | 관측수 | 합성 검사 자료를 정리하는 페르소나 비교 입력 |
| [spotter-tools.md](spotter-tools.md) | 관측수 | 승인된 범위의 도구 진단과 원본 수집 |
| [spotter-handoff-role.md](spotter-handoff-role.md) | 관측수 | 진단 전달본 작성 및 검토 지적에 따른 전달본 수정 |
| [spotter-evidence-role.md](spotter-evidence-role.md) | 관측수 | 이미 수집한 증거와 기존 전달본·검토 결과 표준화 |
| [sniper-role.md](sniper-role.md) | 저격수 | 관측수 전달본과 원본을 대조해 1·2·3·6번 게이트 확인 |
| [verifier-role.md](verifier-role.md) | 검증관 | 관측수·저격수 결과와 원본 대조, 8개 게이트 종합 |
| [verifier-independent-role.md](verifier-independent-role.md) | 독립 검증관 | 작성자와 분리된 새 세션에서 독립 검토 |
| [disclosure-role.md](disclosure-role.md) | 공시관 | 제보 범위·심각도·공개 중복 자료 정리 및 보고서 작성 |

## 공통 기준·범위

| 파일 | 참조 역할 | 용도 |
| --- | --- | --- |
| [common-document-criteria.md](common-document-criteria.md) | 문서를 작성·검토하는 모든 역할 | 원본 일치·근거 추적·추정 구분·누락 표시 |
| [common-security-gates.md](common-security-gates.md) | 저격수·검증관·공시관, 관측수는 전달 기준으로 참고 | 8개 게이트의 판정 기준 |
| [common-scan-scope.md](common-scan-scope.md) | 범위를 적용받는 모든 역할 | 허용 자료·행위·금지 행위·승인 상태 |

## 결과 파일의 이름과 인계

결과 파일도 작성 역할과 판본이 드러나게 지정합니다. 아래는 새 작업에 사용할 권장 이름이며, 이미 생성한 결과를 자동으로 바꾸거나 기존 원본을 덮어쓰라는 뜻이 아닙니다.

| 작성 역할 | 결과 파일 예시 | 다음 역할에서 명시할 입력 |
| --- | --- | --- |
| 관측수 | `role-results/report-spotter-handoff-0.0.1.md` | 저격수 요청에 이 전달본의 경로 지정 |
| 저격수 | `role-results/report-sniper-review-0.0.1.md` | 검증관 요청에 저격수 결과와 관측수 전달본 경로 지정 |
| 검증관 | `role-results/report-verifier-review-0.0.1.md` | 수정 담당 역할에 검토 결과와 수정할 문서 경로 지정 |
| 관측수 수정본 | `role-results/report-spotter-handoff-0.0.2.md` | 재검토 요청에 수정본·기존 지적·유효한 저격수 결과 지정 |
| 검증관 재검토 | `role-results/report-verifier-review-0.0.2.md` | 후속 요청에 승인된 대상 판본과 함께 지정 |

같은 대화에서 역할만 바꾼 결과는 독립 검토가 아닙니다. 수정은 해당 문서의 작성 역할이 하고 재검토는 검증관이 합니다. 관측수 수정이 저격수 판단의 근거를 바꾸면 저격수 결과부터 갱신합니다.

`common-inspection-notes.md`와 `common-hat-case.md`는 교육용 합성 자료이며, `no-persona-input.md`는 역할을 지정하지 않은 비교 입력입니다. 역할 지침이나 실제 실행 증거와 구분합니다.

## 기존 파일에서 전환하기

현재 기본 브랜치의 파일명이 변경됐습니다. 이전 커밋으로 고정한 다운로드 주소는 이전 이름과 내용을 유지합니다. 새 이름을 사용할 때는 다운로드 주소·역할 적용 요청·참조 경로를 같은 판본으로 맞추고, 이미 받은 파일이나 결과는 임의로 덮어쓰지 않습니다.
