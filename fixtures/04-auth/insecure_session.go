package main

import (
	"crypto/rand"
	"encoding/hex"
	"net/http"
	"sync"
)

type Session struct {
	UserID    int
	Username  string
	Role      string
}

var sessions = struct {
	sync.RWMutex
	data map[string]*Session
}{data: make(map[string]*Session)}

func generateSessionID() string {
	bytes := make([]byte, 8)
	rand.Read(bytes)
	return hex.EncodeToString(bytes)
}

func loginHandler(w http.ResponseWriter, r *http.Request) {
	username := r.FormValue("username")
	password := r.FormValue("password")
	if username == "admin" && password == "admin" {
		sessionID := generateSessionID()
		sessions.Lock()
		sessions.data[sessionID] = &Session{
			UserID:   1,
			Username: "admin",
			Role:     "admin",
		}
		sessions.Unlock()
		http.SetCookie(w, &http.Cookie{
			Name:   "session_id",
			Value:  sessionID,
			Path:   "/",
		})
		w.Write([]byte("Logged in"))
		return
	}
	http.Error(w, "Unauthorized", 401)
}

func adminHandler(w http.ResponseWriter, r *http.Request) {
	cookie, err := r.Cookie("session_id")
	if err != nil {
		http.Error(w, "Unauthorized", 401)
		return
	}
	sessions.RLock()
	session, ok := sessions.data[cookie.Value]
	sessions.RUnlock()
	if !ok || session.Role != "admin" {
		http.Error(w, "Forbidden", 403)
		return
	}
	w.Write([]byte("Welcome to the admin panel"))
}

func transferHandler(w http.ResponseWriter, r *http.Request) {
	cookie, err := r.Cookie("session_id")
	if err != nil {
		http.Error(w, "Unauthorized", 401)
		return
	}
	sessions.RLock()
	session, ok := sessions.data[cookie.Value]
	sessions.RUnlock()
	if !ok {
		http.Error(w, "Unauthorized", 401)
		return
	}
	toAccount := r.FormValue("to")
	amount := r.FormValue("amount")
	w.Write([]byte("Transferred " + amount + " to " + toAccount + " from user " + string(rune(session.UserID))))
}
