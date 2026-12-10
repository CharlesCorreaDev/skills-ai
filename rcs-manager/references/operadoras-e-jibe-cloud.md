# Documentação para Operadoras (MNOs) & Google Jibe Cloud

> **Portal Oficial:** [https://docs.jibemobile.com/?hl=pt](https://docs.jibemobile.com/?hl=pt) *(documentação técnica detalhada para operadoras e parceiros exige credenciais de domínio de operadora/parceiro).*
> **Carrier Console & Acesso:** [https://developers.google.com/business-communications/rcs-business-messaging/carriers/console?hl=pt-br](https://developers.google.com/business-communications/rcs-business-messaging/carriers/console?hl=pt-br) · [Solicitação de Acesso](https://developers.google.com/business-communications/rcs-business-messaging/carriers/console/access?hl=pt-br)

---

## 1. Arquitetura RCS para Operadoras (Jibe Cloud & Jibe Hub)

| Componente | O que é | Função na Rede da Operadora |
|---|---|---|
| **GSMA Universal Profile (UP)** | Padrão global da indústria para RCS | Garante interoperabilidade de chats em grupo, mídia em alta resolução, recibos de leitura, indicador de digitação e criptografia entre aparelhos e operadoras distintas. |
| **Google Jibe Cloud** | Plataforma SaaS hospedada pelo Google (certificada GSMA) | Permite que operadoras (MNOs) lancem e operem RCS nativamente sem precisar construir e manter um core **IMS (IP Multimedia Subsystem)** próprio do zero. |
| **Jibe Hub** | Hub global de interconexão e roteamento | Conecta redes de operadoras diferentes (tanto hospedadas no Jibe Cloud quanto cores IMS independentes), evitando "ilhas fechadas" e garantindo entrega RCS inter-operadoras. |
| **MaaP (Messaging as a Platform)** | Camada de negócios do GSMA Universal Profile | Conecta bots, empresas e plataformas CPaaS/BSP ao assinante da operadora, viabilizando o **RBM (RCS Business Messaging)** com marca verificada e cartões ricos. |

---

## 2. Fluxo de Onboarding de Operadoras (Carrier Onboarding)
1. **Infraestrutura (Jibe Cloud vs IMS Próprio):** a operadora opta por conectar sua rede ao Jibe Cloud ou interconectar seu próprio core IMS/RCS ao Jibe Hub.
2. **Provisionamento de Assinantes:** integração com bases de assinantes (HSS/HLR/IMS), configuração de DNS e roteamento para autenticar clientes nativos (ex.: Google Mensagens no Android e app Mensagens no iOS 18+).
3. **Provisionamento Android vs iOS:**
   - **Android (Google Mensagens):** pode operar via integração direta da operadora ou via nuvem Google Jibe.
   - **iOS (Apple iOS 18+):** exige **habilitação e bundle/provisionamento explícito da operadora** para ativar RCS no iPhone.
4. **Habilitação de RBM / MaaP & Rate Cards:** a operadora define políticas anti-spam, regras de aprovação de agentes de marcas e tabelas de tarifas (*rate cards* Non-Conversational e Conversational 24h) aplicadas aos parceiros/BSPs.

---

## 3. Impacto para Desenvolvedores e Empresas
- **Por que `capabilityCheck` varia por operadora?** Se uma MVNO ou operadora regional ainda não completou o onboarding do Jibe Hub ou do bundle iOS, usuários dessa operadora (especialmente em iOS) podem retornar `rbmEnabled: false` e exigir **fallback SMS**.
- **Por que a aprovação de agente demora?** Cada operadora (ex.: Vivo, TIM, Claro no Brasil) valida identidade da marca, caso de uso e opt-in antes de liberar o agente fora do modo Sandbox/Testers.

---

## 4. Acesso a Portais Restritos de Parceiros (Partner Domains & Issue Tracker)
> Guia oficial: [https://developers.google.com/issue-tracker/guides/partner-domains?hl=pt](https://developers.google.com/issue-tracker/guides/partner-domains?hl=pt)

Operadoras e parceiros homologados que colaboram com o Google (ex.: acesso ao `docs.jibemobile.com` ou ao **Partner Issue Tracker** em `https://partnerissuetracker.corp.google.com`) utilizam contas de domínio de parceiro emitidas pelo Google (`usuario@dominio.corp-partner.google.com`):
1. **Provisionamento:** iniciado pelo contato oficial do Google, que envia credenciais temporárias e código de backup.
2. **Primeiro login:** saia de contas Google pessoais, acesse `accounts.google.com`, aceite os termos e redefina a senha.
3. **Verificação em duas etapas (2SV) obrigatória:** precisa ser ativada no primeiro acesso para liberar o Partner Issue Tracker.
4. **Ciclo de vida & Grupos:** grupos de equipe podem ser gerenciados em `groups.google.com/a/<partner-domain>`; o acesso é revogado ao fim da colaboração/projeto. Contas públicas comuns (`@gmail.com`) não acessam esses portais.
