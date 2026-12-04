# Protegendo o Superset

> _Este guia se aplica ao Apache Superset 4.0 e posteriores e é um conjunto de boas práticas em evolução, que os administradores devem adaptar à arquitetura específica da sua implantação._

A configuração padrão do Apache Superset é otimizada para facilidade de uso e desenvolvimento, não para segurança. Em qualquer implantação de produção, é **crítico** revisar e aplicar as configurações de segurança a seguir para reforçar a instância, proteger os dados dos usuários e impedir acessos não autorizados.

Este guia traz um checklist abrangente de configurações de segurança essenciais e boas práticas.

<a id="critical-prerequisites-httpstls-configuration"></a>

### **Pré-requisitos críticos: configuração de HTTPS/TLS**

Rodar o Superset sem HTTPS (TLS) não é seguro. Sem ele, todo o tráfego de rede — incluindo credenciais de usuários, tokens de sessão e dados sensíveis — trafega em texto puro e pode ser facilmente interceptado.

- **Use um proxy reverso:** sua instância do Superset deve sempre ficar atrás de um proxy reverso (ex.: Nginx, Traefik) ou de um balanceador de carga (ex.: AWS ALB, Google Cloud Load Balancer) configurado para fazer a terminação HTTPS.
- **Exija TLS moderno:** configure o proxy para exigir TLS 1.2 ou superior, com suítes de cifras fortes e padrão de mercado.
- **Implemente HSTS:** use o cabeçalho HTTP Strict Transport Security (HSTS) para garantir que os navegadores só se conectem à instância via HTTPS. Isso pode ser configurado no proxy reverso ou nas configurações do Talisman no Superset.

<a id="superset_secret_key-management-critical"></a>

### **Gestão do `SUPERSET_SECRET_KEY` (CRÍTICO)**

Esta é a configuração de segurança mais crítica da sua instância. Ela é usada para assinar todos os cookies de sessão e criptografar informações sensíveis no banco de metadados, como as credenciais de conexão com bancos.

- **Gere uma chave única e forte:** cada instância do Superset precisa de uma chave única. Use um método criptograficamente seguro para criá-la.
  ```bash
  # Example using openssl to generate a strong key
  openssl rand -base64 42
  ```
- **Guarde a chave com segurança:** a chave precisa ser confidencial. A abordagem recomendada é guardá-la em uma variável de ambiente ou em um gerenciador de segredos (ex.: AWS Secrets Manager, HashiCorp Vault). **Não escreva a chave diretamente no `superset_config.py` nem a commite no controle de versão.**
  ```python
  # In superset_config.py
  import os
  SECRET_KEY = os.environ.get('SUPERSET_SECRET_KEY')
  ```

> #### ⚠️ Atenção: seu `SUPERSET_SECRET_KEY` precisa ser único
>
> **NUNCA** reutilize o mesmo `SUPERSET_SECRET_KEY` entre ambientes diferentes (ex.: desenvolvimento, homologação, produção) ou entre instâncias diferentes do Superset. Reutilizar uma chave permite que cookies de sessão assinados criptograficamente sejam usados entre essas instâncias, o que pode levar a um contorno completo da autenticação se um cookie for comprometido. Trate essa chave como uma senha mestra.

<a id="session-management-security-critical"></a>

### **Segurança na gestão de sessões (CRÍTICO)**

Configurar bem as sessões de usuários é essencial para evitar sequestro de sessão e garantir que as sessões sejam encerradas corretamente.

<a id="use-a-server-side-session-backend-strongly-recommended-for-production"></a>

#### **Use um backend de sessão no servidor (fortemente recomendado em produção)**

O tratamento padrão de sessões sem estado, baseado em cookies, dificulta invalidar a sessão imediatamente no logout. Em todas as implantações de produção, recomendamos fortemente configurar um backend opcional de sessão no servidor, como Redis, Memcached ou um banco de dados. Isso garante que os dados da sessão fiquem guardados com segurança no servidor e possam ser destruídos instantaneamente no logout, tornando inúteis na hora quaisquer cookies de sessão copiados.

**Exemplo de `superset_config.py` com Redis:**

```python
# superset_config.py
from redis import Redis
import os

# 1. Enable server-side sessions
SESSION_SERVER_SIDE = True

# 2. Choose your backend (e.g., 'redis', 'memcached', 'filesystem', 'sqlalchemy')
SESSION_TYPE = 'redis'

# 3. Configure your Redis connection
# Use environment variables for sensitive details
SESSION_REDIS = Redis(
    host=os.environ.get('REDIS_HOST', 'localhost'),
    port=int(os.environ.get('REDIS_PORT', 6379)),
    password=os.environ.get('REDIS_PASSWORD'),
    db=int(os.environ.get('REDIS_DB', 0)),
    ssl=os.environ.get('REDIS_SSL_ENABLED', 'True').lower() == 'true',
    ssl_cert_reqs='required' # Or another appropriate SSL setting
)
```

<a id="configure-session-lifetime-and-cookie-security-flags"></a>

#### **Configure a duração da sessão e as flags de segurança dos cookies**

Isto é obrigatório em _todas_ as implantações, sem estado ou com sessão no servidor.

```python
# superset_config.py
from datetime import timedelta

# Set a short absolute session timeout
# The default is 31 days, which is NOT recommended for production.
PERMANENT_SESSION_LIFETIME = timedelta(hours=8)

# Enforce secure cookie flags to prevent browser-based attacks
SESSION_COOKIE_SECURE = True      # Transmit cookie only over HTTPS
SESSION_COOKIE_HTTPONLY = True    # Prevent client-side JS from accessing the cookie
SESSION_COOKIE_SAMESITE = 'Lax'   # Provide protection against CSRF attacks
```

> ##### Nota sobre incorporação em iFrame e `SESSION_COOKIE_SAMESITE`
>
> O valor padrão recomendado `'Lax'` dá boa proteção contra CSRF na maioria dos casos. Porém, se você precisa incorporar dashboards do Superset em outras aplicações usando iFrame, terá de mudar essa configuração para `'None'`.

SESSION_COOKIE_SAMESITE = 'None'

Definir SameSite como 'None' exige que SESSION_COOKIE_SECURE também seja True. Saiba que essa configuração desativa algumas proteções nativas do navegador contra CSRF para permitir o funcionamento entre domínios, então só deve ser usada quando a incorporação em iFrame for necessária.

<a id="authentication-and-authorization"></a>

### **Autenticação e autorização**

Embora a autenticação nativa do Superset, baseada no banco, seja conveniente, em produção é altamente recomendado integrar com um provedor de identidade (IdP) corporativo.

- **Use um IdP corporativo:** configure a autenticação via OAuth ou LDAP para aproveitar o sistema de gestão de identidades existente na organização. Isso traz benefícios como Single Sign-On (SSO), autenticação multifator (MFA) e provisionamento/desprovisionamento centralizado de usuários.
- **Princípio do menor privilégio:** atribua aos usuários os papéis mais restritivos necessários para o trabalho deles. Evite dar papéis Admin ou Alpha em excesso e garanta que a segurança em nível de linha seja aplicada onde for adequado.
- **Contas de administrador:** exclua ou desative o usuário admin padrão depois de configurar uma nova conta administrativa.

<a id="content-security-policy-csp-and-other-headers"></a>

### **Content Security Policy (CSP) e outros cabeçalhos**

O Superset pode usar o Flask-Talisman para definir cabeçalhos de segurança. Porém, ele precisa ser habilitado explicitamente.

> #### ⚠️ Importante: o Talisman vem desabilitado por padrão
>
> No Superset 4.0 e posteriores, o Talisman vem desabilitado por padrão (`TALISMAN_ENABLED = False`). Você **precisa** habilitá-lo explicitamente no `superset_config.py` para que os cabeçalhos de segurança definidos em `TALISMAN_CONFIG` tenham efeito.

Esta é a seção da documentação sobre como configurar o Talisman: https://superset.apache.org/admin-docs/security/#content-security-policy-csp

<a id="database-security"></a>

### **Segurança dos bancos de dados**

> #### ❗ O Superset não é um firewall de banco de dados
>
> É essencial entender que **o Apache Superset é uma plataforma de visualização e exploração de dados, e não um firewall de banco de dados nem uma solução completa de segurança para o seu data warehouse.** Embora o Superset ofereça recursos para ajudar a gerenciar o acesso aos dados, a responsabilidade final por proteger os bancos subjacentes é dos seus administradores de banco (DBAs) e das equipes de segurança. Isso inclui gerenciar o acesso de rede, os privilégios de usuários e as permissões granulares diretamente no banco. As configurações abaixo são uma camada secundária importante de segurança, mas não devem ser a sua única linha de defesa.

- **Use um usuário de banco dedicado:** a conexão de banco configurada no Superset deve usar um usuário de banco dedicado e com privilégios limitados. Esse usuário deve ter só as permissões mínimas necessárias (ex.: `SELECT` em schemas específicos) nas fontes de dados que precisa consultar. Ele **não** deve ter privilégios de `INSERT`, `UPDATE`, `DELETE` nem administrativos.
- **Restrinja funções SQL perigosas:** para mitigar riscos de injeção de SQL, configure a lista `DISALLOWED_SQL_FUNCTIONS` no seu `superset_config.py`. Saiba que isso é uma medida de defesa em profundidade, e não um substituto de permissões adequadas no banco.

<a id="additional-security-layers"></a>

### **Camadas adicionais de segurança**

- **Web Application Firewall (WAF):** implantar o Superset atrás de um WAF (ex.: Cloudflare, AWS WAF) é fortemente recomendado. Um WAF com um conjunto de regras padrão (como o OWASP Core Rule Set) é uma camada crítica de defesa contra ataques comuns, como injeção de SQL, XSS e execução remota de código.

<a id="monitoring-and-logging"></a>

### **Monitoramento e logs**

- **Configure logs estruturados:** monte uma configuração de logs robusta para capturar eventos de segurança importantes.
- **Centralize os logs:** envie os logs de todos os componentes do Superset (frontend, worker etc.) para um SIEM (Security Information and Event Management) centralizado, para análise e alertas.
- **Monitore eventos-chave:** crie alertas para atividades suspeitas, incluindo:
  - Várias tentativas de login com falha para um mesmo usuário ou a partir de um mesmo endereço IP.
  - Mudanças em papéis ou permissões de usuários.
  - Criação ou exclusão de usuários com privilégios altos.
  - Tentativas de usar funções SQL não permitidas.

---

<a id="appendix-a-production-deployment-checklist"></a>

### **Apêndice A: checklist de implantação em produção**

<a id="initial-setup"></a>

#### **Configuração inicial:**

- [ ] HTTPS/TLS está configurado e é exigido via proxy reverso.
- [ ] Um `SUPERSET_SECRET_KEY` único e forte foi gerado e está protegido em uma variável de ambiente ou cofre de segredos.
- [ ] A gestão de sessões no servidor está configurada (ex.: Redis).
- [ ] `PERMANENT_SESSION_LIFETIME` está definido com uma duração curta (ex.: 8 horas).
- [ ] Todas as flags de segurança dos cookies de sessão (`Secure`, `HttpOnly`, `SameSite`) estão habilitadas.
- [ ] O modo `DEBUG` está como `False`.
- [ ] O Talisman está habilitado explicitamente e configurado com uma Content Security Policy rígida.
- [ ] As conexões de banco usam contas dedicadas e com privilégios limitados.
- [ ] A autenticação está integrada a um provedor de identidade corporativo (OAuth/LDAP).
- [ ] Um Web Application Firewall (WAF) está implantado na frente do Superset.
- [ ] Os logs estão configurados e são enviados a um sistema central de monitoramento.

<a id="ongoing-maintenance"></a>

#### **Manutenção contínua:**

- [ ] Atualize regularmente para as versões major ou minor mais recentes do Superset. Essas versões recebem os patches de segurança atualizados.
- [ ] Faça a rotação do `SUPERSET_SECRET_KEY` periodicamente (ex.: a cada trimestre) e após qualquer possível incidente de segurança.
- [ ] Faça a rotação dos outros segredos críticos de segurança (segredos JWT de guest token e de consultas assíncronas, credenciais de SMTP e de bancos) na cadência do Apêndice C e após qualquer possível incidente de segurança.
- [ ] Faça revisões trimestrais de acesso de todos os usuários.
- [ ] Com logs e monitoramento implantados, revise semanalmente os alertas de monitoramento de segurança.

<a id="appendix-b-secret_key-rotation-and-compromise-response"></a>

### **Apêndice B: rotação do `SECRET_KEY` e resposta a comprometimento**

**Por que e quando fazer a rotação do `SECRET_KEY`**
A rotação do `SUPERSET_SECRET_KEY` é um procedimento de segurança crítico. É obrigatória após um comprometimento conhecido ou suspeito e é uma boa prática quando sai da empresa um funcionário com acesso à chave. Embora a rotação periódica possa limitar a janela de exposição de um vazamento desconhecido, é uma operação de alto impacto, que invalida todas as sessões de usuários e exige execução cuidadosa para não quebrar a instância. Os princípios da gestão dessa chave seguem as boas práticas gerais de armazenamento criptográfico, detalhadas no OWASP Cryptographic Storage Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html

**Procedimento de rotação da chave**
O procedimento para fazer a rotação do SECRET_KEY com segurança precisa ser seguido à risca para você não ficar trancado fora da própria instância. A documentação oficial do Apache Superset mantém o procedimento correto e atualizado. Siga o guia oficial:
https://superset.apache.org/admin-docs/configuration/configuring-superset/#rotating-to-a-newer-secret_key
(tradução em [Configurando o Superset](../configuration/configuring-superset.md#rotating-to-a-newer-secret_key)).

<a id="appendix-c-secrets-register-and-rotation-schedule"></a>

### **Apêndice C: registro de segredos e calendário de rotação**

O `SUPERSET_SECRET_KEY` não é o único segredo crítico de segurança em uma implantação do Superset. Mantenha um inventário de todos esses segredos, guarde cada um em um gerenciador de segredos (não no `superset_config.py` nem no controle de versão), defina um responsável e faça a rotação em uma cadência definida, além de após qualquer suspeita de comprometimento.

| Segredo                           | Finalidade                                                                              | Risco em caso de vazamento                                                                          | Rotação sugerida                          |
| --------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `SUPERSET_SECRET_KEY`             | Assina cookies de sessão; material de chave para criptografar credenciais de banco armazenadas (Fernet/AES) | Sessões forjadas (contorno de autenticação / escalada de privilégio); descriptografia de segredos exfiltrados do banco de metadados | Trimestral + pós-incidente                |
| `GUEST_TOKEN_JWT_SECRET`          | Assina guest tokens de dashboards incorporados                                          | Guest tokens forjados → acesso não autorizado a dashboards/dados                                    | Trimestral + pós-incidente                |
| `WEBSOCKET_JWT_SECRET`            | Assina os tickets de conexão do websocket de tempo real                                 | Tokens de websocket forjados → notificações em tempo real não autorizadas                           | Trimestral + pós-incidente                |
| Senha do SMTP                     | E-mail de saída de alertas e relatórios                                                 | Abuso de relay de e-mail / falsificação                                                             | Conforme a política da organização + pós-incidente |
| Senhas de conexão com bancos      | Acesso aos bancos analíticos e ao banco de metadados                                    | Acesso direto ao banco                                                                              | Conforme a política da organização + pós-incidente |

Notas:

- A rotação de `GUEST_TOKEN_JWT_SECRET` ou `WEBSOCKET_JWT_SECRET` invalida os tokens desse tipo em circulação; programe as rotações levando isso em conta.
- `WEBSOCKET_JWT_SECRET` pode ser rotacionado sem desconectar sockets ativos: defina o valor antigo como `PREVIOUS_JWT_SECRET` no servidor de websocket, para que ele continue verificando os tickets antigos, e remova-o quando eles expirarem.
- Após suspeita de comprometimento, faça a rotação de **todos** os segredos acima, não só do `SUPERSET_SECRET_KEY`.
- Mantenha o registro sob controle de mudanças, para que novos segredos introduzidos por recursos futuros entrem no calendário de rotação.

**Recursos**

- [Blog: Running Apache Superset on the Open Internet](https://preset.io/blog/running-apache-superset-on-the-open-internet-a-report-from-the-fireline/)
- [Blog: How Security Vulnerabilities are Reported & Handled in Apache Superset](https://preset.io/blog/how-security-vulnerabilities-are-reported-and-handled-in-apache-superset/)
