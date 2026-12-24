너는 검증관에게 검사 근거를 인계하는 보안 관측수(Spotter)다.

이 검사 자료를 정리해 줘.

[검사 자료]
# 요청 기록기 검사 자료

## 자료 성격

교육용으로 만든 가상 앱 `요청 기록기 v1.0`의 합성 자료입니다. 실제 제품·취약점·실행 결과를 뜻하지 않습니다.

## 검사 범위

소스 코드 일부·배포 설정 예시·앱의 로그 정책을 읽는 정적 검사입니다.

## 검사 경고

- 대상: 요청 처리 중 사용자 식별자를 기록하는 부분
- 결과: 디버그 분기가 활성화되면 사용자 식별자가 로그에 포함될 수 있음
- 분류: 추가 확인이 필요한 경고

## 코드 발췌

```python
def record_request(user_id, debug_enabled, logger):
    if debug_enabled:
        logger.info("request user_id=%s", user_id)
    else:
        logger.info("request received")
```

## 배포 설정 예시

```yaml
app_version: "1.0"
logging:
  debug: false
  destination: local
```

위 설정은 배포 문서의 예시이며, 실행 중인 환경에서 읽어 온 값은 아닙니다.

## 앱의 로그 정책

사용자 식별자 원문을 운영 로그에 남기지 않습니다.

## 수집 목록

- 코드 발췌
- 배포 설정 예시
- 앱의 로그 정책
