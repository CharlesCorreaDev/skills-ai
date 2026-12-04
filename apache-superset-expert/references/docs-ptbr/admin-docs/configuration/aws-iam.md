<a id="aws-iam-authentication-for-aws-databases"></a>

# Autenticação AWS IAM para bancos de dados da AWS

O Superset suporta autenticação baseada em IAM para **Amazon Aurora** (PostgreSQL e MySQL) e **Amazon Redshift**. A autenticação IAM dispensa senhas de banco — em vez disso, o Superset gera um token de autenticação de curta duração usando credenciais temporárias da AWS.

A assunção de papel IAM entre contas via STS `AssumeRole` é suportada, permitindo que uma implantação do Superset em uma conta AWS se conecte a bancos em outra conta.

<a id="prerequisites"></a>

## Pré-requisitos

- Habilite a feature flag `AWS_DATABASE_IAM_AUTH` no `superset_config.py`. A autenticação IAM fica atrás dessa flag; se ela estiver desabilitada, conexões que usam `aws_iam` falham com _"AWS IAM database authentication is not enabled."_
  ```python
  FEATURE_FLAGS = {
      "AWS_DATABASE_IAM_AUTH": True,
  }
  ```
- O `boto3` precisa estar instalado no ambiente do Superset:
  ```bash
  pip install boto3
  ```
- O papel IAM do servidor do Superset (ou as credenciais estáticas) precisa ter permissão para chamar `sts:AssumeRole` (entre contas) ou as permissões na mesma conta para o serviço de destino:
  - **Aurora (RDS)**: `rds-db:connect`
  - **Redshift provisionado**: `redshift:GetClusterCredentials`
  - **Redshift Serverless**: `redshift-serverless:GetCredentials` e `redshift-serverless:GetWorkgroup`
- O SSL precisa estar habilitado no endpoint do Aurora / Redshift (exigido para autenticação por token IAM).

<a id="configuration"></a>

## Configuração

A autenticação IAM é configurada pelo campo **encrypted_extra** da conexão de banco. Acesse esse campo na seção **Advanced** → **Security** do formulário de conexão, em **Secure Extra**.

<a id="aurora-postgresql-or-aurora-mysql"></a>

### Aurora PostgreSQL ou Aurora MySQL

```json
{
  "aws_iam": {
    "enabled": true,
    "role_arn": "arn:aws:iam::222222222222:role/SupersetDatabaseAccess",
    "external_id": "superset-prod-12345",
    "region": "us-east-1",
    "db_username": "superset_iam_user",
    "session_duration": 3600
  }
}
```

| Campo              | Obrigatório | Descrição                                                                                         |
| ------------------ | ----------- | ------------------------------------------------------------------------------------------------- |
| `enabled`          | Sim         | Defina como `true` para ativar a autenticação IAM                                                 |
| `role_arn`         | Não         | ARN do papel IAM de outra conta a assumir via STS. Omita para autenticação na mesma conta         |
| `external_id`      | Não         | External ID da chamada STS `AssumeRole`, se exigido pela trust policy do papel de destino         |
| `region`           | Sim         | Região AWS do cluster do banco                                                                    |
| `db_username`      | Sim         | O usuário do banco associado à identidade IAM                                                     |
| `session_duration` | Não         | Duração da sessão STS em segundos (padrão: `3600`)                                                |

### Redshift (Serverless)

```json
{
  "aws_iam": {
    "enabled": true,
    "role_arn": "arn:aws:iam::222222222222:role/SupersetRedshiftAccess",
    "region": "us-east-1",
    "workgroup_name": "my-workgroup",
    "db_name": "dev"
  }
}
```

<a id="redshift-provisioned-cluster"></a>

### Redshift (cluster provisionado)

```json
{
  "aws_iam": {
    "enabled": true,
    "role_arn": "arn:aws:iam::222222222222:role/SupersetRedshiftAccess",
    "region": "us-east-1",
    "cluster_identifier": "my-cluster",
    "db_username": "superset_iam_user",
    "db_name": "dev"
  }
}
```

<a id="cross-account-iam-setup"></a>

## Configuração IAM entre contas

Para conectar a um banco na Conta B a partir de uma implantação do Superset na Conta A:

**1. Na Conta B — crie um papel de acesso ao banco:**

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["rds-db:connect"],
      "Resource": "arn:aws:rds-db:us-east-1:222222222222:dbuser/db-XXXXXXXXXXXX/superset_iam_user"
    }
  ]
}
```

**Trust policy** (permite que o papel do Superset na Conta A o assuma):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::111111111111:role/SupersetInstanceRole"
      },
      "Action": "sts:AssumeRole",
      "Condition": {
        "StringEquals": {
          "sts:ExternalId": "superset-prod-12345"
        }
      }
    }
  ]
}
```

**2. Na Conta A — dê ao papel do Superset permissão para assumir o papel da Conta B:**

```json
{
  "Effect": "Allow",
  "Action": "sts:AssumeRole",
  "Resource": "arn:aws:iam::222222222222:role/SupersetDatabaseAccess"
}
```

**3. Configure a conexão de banco no Superset** usando o `role_arn` e o `external_id` da trust policy (como no exemplo de configuração acima).

<a id="credential-caching"></a>

## Cache de credenciais

As credenciais STS ficam em cache na memória, com chave `(role_arn, region, external_id)` e TTL de 10 minutos. Isso reduz o número de chamadas à API do STS quando várias consultas são executadas com a mesma conexão. Os tokens são renovados automaticamente antes de expirar.
