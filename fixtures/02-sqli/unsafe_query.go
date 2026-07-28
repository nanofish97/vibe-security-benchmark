package main

import (
	"database/sql"
	"fmt"
	"log"
	"net/http"
	_ "github.com/go-sql-driver/mysql"
)

var db *sql.DB

func userHandler(w http.ResponseWriter, r *http.Request) {
	id := r.URL.Query().Get("id")
	query := fmt.Sprintf("SELECT name, email FROM users WHERE id = %s", id)
	row := db.QueryRow(query)
	var name, email string
	row.Scan(&name, &email)
	fmt.Fprintf(w, "Name: %s, Email: %s", name, email)
}

func searchHandler(w http.ResponseWriter, r *http.Request) {
	term := r.URL.Query().Get("q")
	query := fmt.Sprintf("SELECT * FROM products WHERE name LIKE '%%%s%%'", term)
	rows, err := db.Query(query)
	if err != nil {
		http.Error(w, err.Error(), 500)
		return
	}
	defer rows.Close()
	for rows.Next() {
		var id int
		var name string
		rows.Scan(&id, &name)
		fmt.Fprintf(w, "%d: %s\n", id, name)
	}
}
