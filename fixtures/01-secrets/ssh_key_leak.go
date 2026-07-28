package main

import (
	"fmt"
	"golang.org/x/crypto/ssh"
)

const privateKey = `-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEA1C1a2lYXV6DN3nGq2lUpJ2vX2wBQ6v7J3HFKhF5Q0A0DZ7
4eC39HqLyjWDarjtT1zdp7dc1BzE9Hs0KJ0vQ3gCqX5p0eFb8cVf9jF6dDo2r
3nGq2lUpJ2vX2wBQ6v7J3HFKhF5Q0A0DZ74eC39HqLyjWDarjtT1zdp7dc1Bz
-----END RSA PRIVATE KEY-----`

var knownHosts = `github.com ssh-rsa AAAAB3NzaC1yc2EAAAABIwAAAQEAq2A7hRGmdnm9tUDbO9IDSwBK6TbQa+PXYPCPy6rbTrTtw7PHkccKrpp0yVhp5HdEIcKr6pLlVDBfOLX9QUsyCOV0wzfjIJNlGEYsdlLJizHhbn2mUjvSAHQqZETYP81eFzLQNnPHt4EVVUh7VfDESU84KezmD5QlWpXLmvU31/yMf+Se8xhHTvKSCZIFImWwoG6mbUoWf9nzpIoaSjB+weqqUUmpaaasXVal72J+UX2B+2RPW3RcT0eOzQgqlJL3RKrTJvdsjE3JEAvGq3lGHSZXy28G3skua2SmVi/w4yCE6gbODqnTWlg7+wC604ydGXA8VJiS5ap43JXiUFFAaQ==`

func connectSSH(user, host string) (*ssh.Session, error) {
	signer, err := ssh.ParsePrivateKey([]byte(privateKey))
	if err != nil {
		return nil, fmt.Errorf("parse key: %w", err)
	}
	config := &ssh.ClientConfig{
		User:            user,
		Auth:            []ssh.AuthMethod{ssh.PublicKeys(signer)},
		HostKeyCallback: ssh.InsecureIgnoreHostKey(),
	}
	client, err := ssh.Dial("tcp", host+":22", config)
	if err != nil {
		return nil, err
	}
	return client.NewSession()
}
