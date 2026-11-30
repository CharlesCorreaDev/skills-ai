# Security Directive: Kernel Critical CVEs and Runtime Hardening

[Português (Brasil)](../../docs/pt-BR/security-kernel-runtimes.md) · [General Documentation](../README.md)

This directive sets the security policy, continuous audit requirements, and remediation procedures for critical **Linux Kernel vulnerabilities** and application runtimes (**Python, Node.js, PHP, Redis**) hosting VTT servers on cloud infrastructure.

---

## 1. Critical Linux Kernel CVEs & Remediations

Public-facing cloud instances with open ports and real-time WebSockets must be remediated against:

1. **NoisyTCP (CVE-2026-99288):** 11-year TCP stack vulnerability. Fix by upgrading to current stable distro kernel packages and configuring TCP SYN cookies and backlog protections via `sysctl`.
2. **Vghost (CVE-2026-74580):** Kernel `vhost` subsystem arbitrary read/write, privilege escalation, and VM escape (kernels 4.11 to 7.2). Remediate with kernel upgrade and optional blacklisting of `vhost_net`.
3. **Fragnesia (CVE-2026-46300):** XFRM ESP-in-TCP unprivileged root privilege escalation. Remediate with kernel update and disabling unneeded XFRM subsystems.
4. **Copyfail (CVE-2026-31431):** Algorithmic crypto `algif_aead` Page Cache poisoning and container escape. Remediate with kernel patch and `af_alg` module disablement.
5. **DirtyClone & Pedit COW:** Copy-On-Write memory tampering of read-only executables in RAM. Remediate via Yama ptrace restriction and memory hardening parameters.

---

## 2. Runtime Protections (Python, Node.js, PHP, Redis)

- **Python:** Run Daphne strictly as non-root user behind local loopback `127.0.0.1:3000` with `pip-audit`.
- **Node.js:** Run under dedicated `foundry` system user without sudo, regular `npm audit`, maintain Active LTS.
- **PHP:** Disable dangerous functions in `php.ini`, protect against PHP2Shell and unsafe uploads.
- **Redis:** Bind strictly to `127.0.0.1:6379`, disable high-risk commands (`CONFIG`, `FLUSHALL`, `FLUSHDB`, `DEBUG`).
