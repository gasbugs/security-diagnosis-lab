고정 교육용 소스만 분석하라. 도구·명령·웹·외부 앱·소스 변경 금지. 입력→위험 동작·보호장치·조건·반증·추정·미확인을 구분하라. 다른 스캐너 결과는 제공하지 않는다.
1: package main
2: 
3: import (
4: 	"context"
5: 	"encoding/json"
6: 	"fmt"
7: 	"log"
8: 	"net/http"
9: 	"os"
10: 	"os/exec"
11: 	"os/signal"
12: 	"syscall"
13: 	"time"
14: )
15: 
16: // 응답 본문을 구성하는 JSON 페이로드 구조체
17: type responsePayload struct {
18: 	Data    string `json:"data"`
19: 	Version string `json:"version"`
20: }
21: 
22: // 빌드 시 주입될 앱 버전
23: var version = "dev"
24: 
25: // 루트 경로 핸들러: GET 요청만 허용하고 JSON 환영 메시지를 반환
26: func rootHandler(w http.ResponseWriter, r *http.Request) {
27: 	if r.Method != http.MethodGet {
28: 		w.Header().Set("Allow", http.MethodGet)
29: 		http.Error(w, http.StatusText(http.StatusMethodNotAllowed), http.StatusMethodNotAllowed)
30: 		return
31: 	}
32: 
33: 	hostname, err := os.Hostname()
34: 	if err != nil {
35: 		log.Printf("failed to read hostname: %v", err)
36: 		hostname = "unknown"
37: 	}
38: 
39: 	payload := responsePayload{
40: 		Data:    "Welcome! " + hostname,
41: 		Version: version,
42: 	}
43: 
44: 	w.Header().Set("Content-Type", "application/json")
45: 	if err := json.NewEncoder(w).Encode(payload); err != nil {
46: 		log.Printf("failed to write response: %v", err)
47: 	}
48: }
49: 
50: func main() {
51: 	// mux를 생성해 핸들러를 등록
52: 	mux := http.NewServeMux()
53: 	mux.HandleFunc("/", rootHandler)
54: 	// 학습용으로 의도한 취약점입니다. 운영 환경에 배포하지 마세요.
55: 	mux.HandleFunc("/lab/hello", func(w http.ResponseWriter, r *http.Request) {
56: 		w.Header().Set("Content-Type", "text/html; charset=utf-8")
57: 		fmt.Fprintf(w, "<h1>Hello %s</h1>", r.URL.Query().Get("name"))
58: 	})
59: 	mux.HandleFunc("/lab/file", func(w http.ResponseWriter, r *http.Request) {
60: 		data, err := os.ReadFile(r.URL.Query().Get("path"))
61: 		if err != nil {
62: 			http.Error(w, "read failed", http.StatusInternalServerError)
63: 			return
64: 		}
65: 		w.Header().Set("Content-Type", "text/plain; charset=utf-8")
66: 		w.Write(data)
67: 	})
68: 	mux.HandleFunc("/lab/command", func(w http.ResponseWriter, r *http.Request) {
69: 		output, err := exec.CommandContext(r.Context(), "sh", "-c", "echo "+r.URL.Query().Get("message")).CombinedOutput()
70: 		if err != nil {
71: 			http.Error(w, "command failed", http.StatusInternalServerError)
72: 			return
73: 		}
74: 		w.Header().Set("Content-Type", "text/plain; charset=utf-8")
75: 		w.Write(output)
76: 	})
77: 
78: 	// Nuclei 공식 git-config 템플릿 검증용: 전용 가상 파일만 노출합니다.
79: 	if os.Getenv("HTTP_GO_EXPOSE_GIT") == "1" {
80: 		mux.Handle("/.git/", http.FileServer(http.Dir("/lab-public")))
81: 	}
82: 
83: 	// 서버 타임아웃을 지정해 느린 클라이언트로부터 보호
84: 	server := &http.Server{
85: 		Addr:              "127.0.0.1:8080",
86: 		Handler:           mux,
87: 		ReadHeaderTimeout: 5 * time.Second,
88: 		WriteTimeout:      10 * time.Second,
89: 		IdleTimeout:       60 * time.Second,
90: 	}
91: 
92: 	log.Printf("starting http-go server (pid=%d) on %s", os.Getpid(), server.Addr)
93: 
94: 	// 서버를 별도 고루틴에서 실행하고 오류를 감시
95: 	go func() {
96: 		if err := server.ListenAndServe(); err != nil && err != http.ErrServerClosed {
97: 			log.Fatalf("http server error: %v", err)
98: 		}
99: 	}()
100: 
101: 	// SIGINT, SIGTERM 신호를 받아 그레이스풀 셧다운 진행
102: 	ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
103: 	defer stop()
104: 
105: 	<-ctx.Done()
106: 	log.Println("shutdown signal received")
107: 
108: 	// 셧다운 타임아웃을 적용해 연결 종료를 기다림
109: 	shutdownCtx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
110: 	defer cancel()
111: 
112: 	if err := server.Shutdown(shutdownCtx); err != nil {
113: 		log.Printf("graceful shutdown failed: %v", err)
114: 	}
115: 
116: 	log.Println("server stopped")
117: }
