# 🛡️ LGPD (Brasil), Privacidade Mundial (GDPR/CCPA) & Prevenção de Vazamentos

> **Autor:** Charles Corrêa · **Versão:** `0.0.7-beta.1`

## 1. LGPD Brasileira (Lei nº 13.709/2018) & Privacidade Mundial (GDPR / CCPA)

| Princípio / Regra | Aplicação Prática no Banco de Dados |
| :--- | :--- |
| **Minimização & Finalidade (LGPD Art. 6º / GDPR Art. 5º)** | Armazene apenas colunas estritamente necessárias; defina **TTL / política de retenção** por tabela (ex.: partições mensais com `DROP PARTITION` após prazo legal). |
| **Dados Pessoais Sensíveis (LGPD Art. 5º II)** | Biometria, saúde, religião, origem racial e dados de menores exigem segregação, criptografia dedicada e auditoria de leitura (`pgaudit` / Audit Logs). |
| **Direito ao Esquecimento sem Quebrar FKs/Fiscal** | Em vez de `DELETE` que quebraria notas fiscais/contabilidade, aplique **anonimização irreversível** dos campos PII (`nome = 'ANONIMIZADO'`, `email = NULL`, `cpf_hash = NULL`) mantendo o `id` e valores agregados fiscais. |
| **Pseudonimização vs. Anonimização** | **Pseudonimização** (chave/token reversível em cofre separado) ainda é dado pessoal sob LGPD/GDPR; **Anonimização** é irreversível sem chave de retorno. |
| **Residência & Transferência Internacional** | Mantenha réplicas/backups na região contratada (`sa-east-1` / Brasil ou UE conforme jurisdição) e criptografe snapshots com chaves gerenciadas (KMS/BYOK). |

---

## 2. Problemas Reais com Vazamentos & "O Que NÃO Fazer"

A maioria dos incidentes críticos em bancos de dados decorre de falhas operacionais evitáveis:

| ❌ O Que NÃO Fazer | ⚠️ Consequência Típica | ✅ Prática Correta |
| :--- | :--- | :--- |
| Expor porta do banco (`5432`, `3306`, `3050`, `1433`, `27017`, `6379`) para `0.0.0.0/0` na internet | Ataques de força bruta, ransomware e exfiltração massiva em minutos | Rede privada/VPC, firewall restrito, VPN/SSH Tunnel e TLS mútuo. |
| Copiar dump de produção com PII direto para dev/homologação | Vazamento de CPFs/e-mails em notebooks e ambientes sem proteção | Mascarar/anonimizar PII antes de sair do ambiente produtivo. |
| Conectar aplicação com `postgres`, `root`, `sa` ou `SYSDBA` | Qualquer SQL Injection vira controle total do servidor/SO | Papéis segregados (`app_ro`, `app_rw`, `db_migrator`). |
| Commitar `.env`, strings de conexão ou dumps `.sql` no Git | Credenciais expostas no histórico do repositório | `.gitignore` + cofre de segredos (Vault/AWS Secrets/Env) + rotação imediata se vazar. |
| Deixar buckets S3/Blob de backup públicos ou sem criptografia | Acesso anônimo a todo o banco via URL de backup | Bucket privado, criptografia KMS/SSE, bloqueio de acesso público e retenção imutável (*Object Lock*). |
| Concatenar input de usuário em SQL ou `ORDER BY` dinâmico | SQL Injection clássico ou blind extraction | *Prepared statements* + whitelist estrita para nomes de colunas/ordenação. |
| Usar `sslmode=disable` ou ignorar validação de certificado | Interceptação *Man-in-the-Middle* de credenciais e dados | `sslmode=verify-full` / `VERIFY_IDENTITY` / `Encrypt=True;TrustServerCertificate=False`. |
| Armazenar senhas em texto claro, MD5 ou SHA-1 sem salt | Quebra instantânea via rainbow tables após qualquer vazamento | **Argon2id** ou **bcrypt** gerados na camada de aplicação. |
