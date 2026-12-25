# CodeQL 취약 브랜치 실습

`vuln-version`은 의도적으로 취약한 학습용 브랜치입니다. 운영 환경에 배포하지 마세요. 서버는 `127.0.0.1:8080`에만 바인딩합니다. 정적 분석에는 서버 실행이 필요하지 않습니다.

```bash
git clone --branch vuln-version https://github.com/gasbugs/http-go
cd http-go
git branch --show-current
```

| CodeQL 규칙 | 위치 | 학습 내용 |
| --- | --- | --- |
| `go/reflected-xss` | `main.go:57` | 요청 값을 HTML에 그대로 삽입 |
| `go/path-injection` | `main.go:60` | 요청에서 받은 경로로 파일 읽기 |
| `go/command-injection` | `main.go:69` | 요청 값을 셸 명령에 연결 |

세 예제는 `main.go`에 포함되어 `GO111MODULE=off go build main.go`로 모두 빌드됩니다. CodeQL에서는 새 데이터베이스를 만들고 `codeql/go-queries:codeql-suites/go-security-extended.qls`로 분석하세요. 이전 기본 브랜치의 데이터베이스를 재사용하면 취약 예제가 분석되지 않습니다.

이 소스는 앞서 CodeQL CLI 2.27.7 및 Go 쿼리 팩 1.6.16으로 분석하여 위 3건을 확인한 데이터베이스의 소스 사본과 동일합니다. 규칙 버전이나 코드 변경에 따라 건수와 위치는 달라질 수 있습니다.

수정 실습에서는 HTML 출력에 `html/template`을 사용하고, 파일 경로는 허용된 ID에 매핑하며, 셸 호출은 Go 코드로 대체한 뒤 다시 분석하세요.
