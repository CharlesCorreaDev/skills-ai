# Desenvolvendo um Client SSH em PHP, Python, Rust e Go

Boas práticas universais antes de codificar qualquer cliente SSH:
1. **Nunca** desative verificação de host key (`known_hosts`) em produção (mitiga ataques MITM).
2. **Nunca** faça *hardcode* de chaves privadas ou passphrases no código — leia o caminho da chave via variável de ambiente (`SSH_KEY_PATH`).
3. **Sempre** defina *timeout* explícito de conexão e leitura, e valide o *exit status* do comando remoto.

---

## 1. PHP (`phpseclib/phpseclib` v3 — Recomendado)
> Instalação: `composer require phpseclib/phpseclib:^3.0` (PHP puro, sem depender da extensão C `ext-ssh2`).

```php
<?php
declare(strict_types=1);

require __DIR__ . '/vendor/autoload.php';

use phpseclib3\Crypt\PublicKeyLoader;
use phpseclib3\Net\SSH2;

$host = getenv('SSH_HOST') ?: '203.0.113.10';
$port = (int)(getenv('SSH_PORT') ?: 22);
$user = getenv('SSH_USER') ?: 'ubuntu';
$keyPath = getenv('SSH_KEY_PATH') ?: $_SERVER['HOME'] . '/.ssh/id_ed25519';

$ssh = new SSH2($host, $port, 15); // timeout 15s
$expectedFingerprint = getenv('SSH_HOST_FINGERPRINT') ?: '';
if ($expectedFingerprint === '') {
    throw new RuntimeException('Defina SSH_HOST_FINGERPRINT (SHA-256 base64) para validar a host key contra MITM.');
}
$actual = $ssh->getServerPublicHostKey();
if ($actual === false || !hash_equals(base64_decode($expectedFingerprint, true) ?: '', hash('sha256', $actual, true))) {
    throw new RuntimeException('Host key mismatch! Possível MITM.');
}

$key = PublicKeyLoader::load(file_get_contents($keyPath));
if (!$ssh->login($user, $key)) {
    throw new RuntimeException('Falha na autenticação SSH.');
}

$output = $ssh->exec('uname -a');
$exitCode = $ssh->getExitStatus();
echo "Exit {$exitCode}:\n{$output}\n";
```

---

## 2. Python (`paramiko`)
> Instalação: `pip install paramiko`

```python
#!/usr/bin/env python3
import os
import paramiko

host = os.getenv("SSH_HOST", "203.0.113.10")
port = int(os.getenv("SSH_PORT", "22"))
user = os.getenv("SSH_USER", "ubuntu")
key_path = os.path.expanduser(os.getenv("SSH_KEY_PATH", "~/.ssh/id_ed25519"))

client = paramiko.SSHClient()
client.load_system_host_keys()
client.set_missing_host_key_policy(paramiko.RejectPolicy())  # Exige host em ~/.ssh/known_hosts

try:
    pkey = paramiko.Ed25519Key.from_private_key_file(key_path)
    client.connect(
        hostname=host,
        port=port,
        username=user,
        pkey=pkey,
        timeout=15,
        banner_timeout=15,
        auth_timeout=15,
        look_for_keys=False,
        allow_agent=False,
    )
    stdin, stdout, stderr = client.exec_command("uname -a", timeout=15)
    exit_code = stdout.channel.recv_exit_status()
    print(f"Exit {exit_code}:\n{stdout.read().decode()}")
    err = stderr.read().decode()
    if err:
        print(f"Stderr:\n{err}")
finally:
    client.close()
```

---

## 3. Go (`golang.org/x/crypto/ssh`)
> Instalação: `go get golang.org/x/crypto/ssh`

```go
package main

import (
	"fmt"
	"os"
	"path/filepath"
	"time"

	"golang.org/x/crypto/ssh"
	"golang.org/x/crypto/ssh/knownhosts"
)

func main() {
	home, _ := os.UserHomeDir()
	host := os.Getenv("SSH_HOST")
	port := os.Getenv("SSH_PORT")
	user := os.Getenv("SSH_USER")
	keyPath := os.Getenv("SSH_KEY_PATH")
	knownHostsPath := os.Getenv("SSH_KNOWN_HOSTS")
	if host == "" { host = "203.0.113.10" }
	if port == "" { port = "22" }
	if user == "" { user = "ubuntu" }
	if keyPath == "" { keyPath = filepath.Join(home, ".ssh", "id_ed25519") }
	if knownHostsPath == "" { knownHostsPath = filepath.Join(home, ".ssh", "known_hosts") }

	keyBytes, err := os.ReadFile(keyPath)
	if err != nil {
		panic(err)
	}
	signer, err := ssh.ParsePrivateKey(keyBytes)
	if err != nil {
		panic(err)
	}
	hostKeyCallback, err := knownhosts.New(knownHostsPath)
	if err != nil {
		panic(err)
	}

	cfg := &ssh.ClientConfig{
		User:            user,
		Auth:            []ssh.AuthMethod{ssh.PublicKeys(signer)},
		HostKeyCallback: hostKeyCallback,
		Timeout:         15 * time.Second,
	}

	client, err := ssh.Dial("tcp", host+":"+port, cfg)
	if err != nil {
		panic(err)
	}
	defer client.Close()

	session, err := client.NewSession()
	if err != nil {
		panic(err)
	}
	defer session.Close()

	out, err := session.CombinedOutput("uname -a")
	if err != nil {
		fmt.Fprintf(os.Stderr, "Erro remoto: %v\n", err)
	}
	fmt.Println(string(out))
}
```

---

## 4. Rust (`ssh2` para síncrono / `russh` para Tokio assíncrono)
> `Cargo.toml`: `ssh2 = "0.9"`

```rust
use ssh2::{CheckResult, KnownHostFileKind, Session};
use std::env;
use std::io::Read;
use std::net::{TcpStream, ToSocketAddrs};
use std::path::Path;
use std::time::Duration;

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let host = env::var("SSH_HOST").unwrap_or_else(|_| "203.0.113.10".into());
    let port: u16 = env::var("SSH_PORT").ok().and_then(|v| v.parse().ok()).unwrap_or(22);
    let user = env::var("SSH_USER").unwrap_or_else(|_| "ubuntu".into());
    let key_path = env::var("SSH_KEY_PATH").expect("Defina SSH_KEY_PATH");
    let known_hosts_path = env::var("SSH_KNOWN_HOSTS").expect("Defina SSH_KNOWN_HOSTS");

    let addr = format!("{}:{}", host, port)
        .to_socket_addrs()?
        .next()
        .ok_or("Endereço inválido")?;
    let tcp = TcpStream::connect_timeout(&addr, Duration::from_secs(15))?;

    let mut sess = Session::new()?;
    sess.set_tcp_stream(tcp);
    sess.set_timeout(15_000);
    sess.handshake()?;

    // Verificação estrita em known_hosts
    let mut kh = sess.known_hosts()?;
    kh.read_file(Path::new(&known_hosts_path), KnownHostFileKind::OpenSSH)?;
    let (host_key, _) = sess.host_key().ok_or("Sem host key")?;
    if kh.check_port(&host, port, host_key) != CheckResult::Match {
        return Err("Host key não confere com known_hosts!".into());
    }

    sess.userauth_pubkey_file(&user, None, Path::new(&key_path), None)?;
    if !sess.authenticated() {
        return Err("Falha de autenticação SSH".into());
    }

    let mut channel = sess.channel_session()?;
    channel.exec("uname -a")?;
    let mut output = String::new();
    channel.read_to_string(&mut output)?;
    channel.wait_close()?;
    println!("Exit {}:\n{}", channel.exit_status()?, output);
    Ok(())
}
```
> Para aplicações assíncronas de alta concorrência em Rust (ex.: múltiplos túneis ou workers), utilize a crate **`russh`** sobre `tokio`.

---

## 5. Transferência de Arquivos via SFTP (PHP, Python, Go e Rust)

| Linguagem | Pacote / Classe | Upload (`put`) & Download (`get`) |
|---|---|---|
| **PHP** | `phpseclib3\Net\SFTP` | `$sftp = new SFTP($host, $port, 15); $sftp->login($user, $key); $sftp->put('/remoto/arq', '/local/arq', SFTP::SOURCE_LOCAL_FILE); $sftp->get('/remoto/arq', '/local/out');` |
| **Python** | `paramiko` (`open_sftp()`) | `sftp = client.open_sftp(); sftp.put("local.txt", "/remoto/local.txt"); sftp.get("/remoto/log.txt", "log.txt"); sftp.close()` |
| **Go** | `github.com/pkg/sftp` | `sc, _ := sftp.NewClient(sshClient); defer sc.Close(); dst, _ := sc.Create("/remoto/arq"); io.Copy(dst, src)` |
| **Rust** | `ssh2::Sftp` (`sess.sftp()`) | `let sftp = sess.sftp()?; let mut remote = sftp.create(Path::new("/remoto/arq"))?; std::io::copy(&mut local_file, &mut remote)?;` |
