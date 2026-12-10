# SSH nas Grandes Clouds: OCI, AWS, GCP, Azure & Alibaba Cloud

## 1. Oracle Cloud Infrastructure (OCI)
- **Usuários padrão:**
  - Oracle Linux / RHEL: **`opc`**
  - Ubuntu: **`ubuntu`**
- **Rede & Firewall:** libere TCP `22` na **Security List** ou **NSG** da VCN *e* no firewall interno do SO (`firewalld` / `iptables` — imagens OCI vêm com regras restritivas por padrão).
- **Recuperação se perder acesso:** use **Instance Console Connection (Serial Console)** no painel da OCI ou Cloud Shell para corrigir `authorized_keys` ou `sshd_config`.
- **OCI DevOps Git SSH:** cadastre a chave pública no perfil do usuário OCI → *User Settings → Tokens & Keys* e use o formato `ssh://<OCID_OU_USER>@devops.scmservice.<region>.oci.oraclecloud.com/...`.

## 2. Amazon Web Services (AWS EC2 & Transfer Family)
- **Usuários padrão EC2:**
  - Amazon Linux / RHEL: **`ec2-user`**
  - Ubuntu: **`ubuntu`** · Debian: **`admin`** · Rocky/AlmaLinux: **`rocky` / `almalinux`**
- **Chave `.pem`:** no Linux/macOS rode `chmod 400 chave.pem`; no Windows use `icacls` removendo herança.
- **Sem abrir porta 22:** use **AWS Systems Manager Session Manager (`aws ssm start-session`)** ou **EC2 Instance Connect Endpoint**.
- **AWS Transfer Family (SFTP):** configure usuário e chave pública SSH no console do Transfer Family e conecte via `sftp -i chave.pem usuario@endpoint-sftp`.

## 3. Google Cloud Platform (GCP Compute Engine)
- **Formas oficiais de acesso:**
  1. **Browser SSH / Cloud Shell:** `https://ssh.cloud.google.com/cloudshell` ou botão **SSH** no Console Compute Engine (não exige gerenciar chave manual).
  2. **`gcloud` CLI:** `gcloud compute ssh NOME_VM --zone=southamerica-east1-b` (gera/gerencia chaves automaticamente).
  3. **OS Login (recomendado para equipes):** vincula permissões IAM (`roles/compute.osLogin` / `osAdminLogin`) às chaves SSH da conta Google.
  4. **Metadata SSH Keys:** para clientes tradicionais (`ssh -i`), adicione a chave pública nos metadados da instância/projeto com o usuário desejado no comentário da chave.

## 4. Microsoft Azure (VMs Linux & Azure DevOps)
- **Usuário padrão:** definido na criação da VM (comum: **`azureuser`**).
- **Portal Azure:** permite gerar novo par de chaves (`*.pem` baixado no ato) ou reutilizar chave pública armazenada no recurso **SSH Keys** do Azure.
- **Sem abrir porta 22:** use **Azure Bastion** ou **Just-In-Time (JIT) VM Access** no Microsoft Defender for Cloud.
- **Azure DevOps Git SSH:** adicione a chave pública em *User Settings → SSH public keys* (atenção: se o ambiente exigir RSA SHA-2 ou Ed25519, confirme os algoritmos suportados pela sua versão do OpenSSH).

## 5. Alibaba Cloud (ECS & Yunxiao)
- **Usuário padrão ECS Linux:** **`root`** (ou `ecs-user` dependendo da imagem).
- **Conexão:** vincule um *SSH Key Pair* no console ECS (`.pem`), libere porta `22` no **Security Group** da VPC e conecte via `ssh -i chave.pem root@<IP_PUBLICO>`.
- **Yunxiao (DevOps):** adicione a chave pública nas configurações de SSH do usuário para clone/push Git.
