package main
import (
  "fmt"
  "net/http"
  "os"
  "time"
)
func main() {
  c := http.Client{Timeout: 5*time.Second}
  r, err := c.Get("http://127.0.0.1:8080/")
  if err != nil { fmt.Println(err); os.Exit(1) }
  defer r.Body.Close()
  fmt.Println("HTTP", r.StatusCode)
  if r.StatusCode != 200 { os.Exit(1) }
}
