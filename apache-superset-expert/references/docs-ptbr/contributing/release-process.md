# Processo de release

Entenda o processo de release do Apache Superset, a estratégia de versionamento e como participar.

## Cadência de releases

### Calendário

- **Releases major (X.0.0)**: anualmente (aproximadamente)
- **Releases minor (X.Y.0)**: trimestralmente
- **Releases patch (X.Y.Z)**: conforme necessário, para correções críticas

### Numeração de versões

O Superset segue o [Versionamento Semântico](https://semver.org/lang/pt-BR/):

```
MAJOR.MINOR.PATCH
  ↓      ↓     ↓
  │      │     └── Bug fixes, security patches
  │      └────── New features, backwards compatible
  └──────────── Breaking changes
```

(MAJOR = mudanças incompatíveis; MINOR = novas funcionalidades retrocompatíveis; PATCH = correções de bugs e patches de segurança.)

### Exemplos

- `3.0.0`: release major com mudanças incompatíveis
- `3.1.0`: release minor com novas funcionalidades
- `3.1.1`: release patch com correções de bugs

## Tipos de release

### Releases major (X.0.0)

#### Incluem

- Mudanças incompatíveis na API
- Remoção de funcionalidades obsoletas
- Grandes mudanças de arquitetura
- Exigências de migração de banco

#### Processo

- Período de preparação de 2–3 meses
- Vários release candidates (RC)
- Período extenso de testes
- Guias de migração obrigatórios

### Releases minor (X.Y.0)

#### Incluem

- Novas funcionalidades
- Melhorias de desempenho
- Adições de API sem quebra
- Pequenas atualizações de UI/UX

#### Processo

- 1 mês de preparação
- 1–2 release candidates
- Período de testes padrão

### Releases patch (X.Y.Z)

#### Incluem

- Correções de bugs
- Patches de segurança
- Correções de documentação
- Atualizações de dependências (segurança)

#### Processo

- Via rápida para problemas críticos
- Pode pular o RC em correções de segurança urgentes
- Requisitos mínimos de teste

## Processo de release (para release managers)

### 1. Preparação pré-release

#### Congelamento de funcionalidades (feature freeze)

```bash
# Create release branch
git checkout -b release-X.Y
git push upstream release-X.Y

# Update version
# Edit setup.py and package.json
VERSION = "X.Y.0rc1"
```

#### Atualizar a documentação

- CHANGELOG.md
- UPDATING.md (para mudanças incompatíveis)
- Versão da documentação

#### Modelo de notas de release

```markdown
# Apache Superset X.Y.0

## 🎉 Highlights

- Major feature 1
- Major feature 2

## 🚀 New Features

- Feature 1 (#PR)
- Feature 2 (#PR)

## 🐛 Bug Fixes

- Fix 1 (#PR)
- Fix 2 (#PR)

## ⚠️ Breaking Changes

- Breaking change 1
- Migration required for X

## 📝 Documentation

- Doc update 1 (#PR)

## 🙏 Thank You

Thanks to all contributors!
```

### 2. Criar o release candidate

#### Construir o RC

```bash
# Tag release candidate
git tag -a vX.Y.Zrc1 -m "Apache Superset X.Y.Z RC1"
git push upstream vX.Y.Zrc1

# Build source distribution
python setup.py sdist

# Build wheel
python setup.py bdist_wheel

# Sign artifacts
gpg --armor --detach-sig dist/apache-superset-X.Y.Zrc1.tar.gz
```

#### Enviar para staging

```bash
# Upload to Apache staging
svn co https://dist.apache.org/repos/dist/dev/superset
cd superset
mkdir X.Y.Zrc1
cp /path/to/dist/* X.Y.Zrc1/
svn add X.Y.Zrc1
svn commit -m "Add Apache Superset X.Y.Z RC1"
```

### 3. Processo de votação

#### E-mail de convocação de votação

Enviar para dev@superset.apache.org:

```
Subject: [VOTE] Release Apache Superset X.Y.Z RC1

Hi all,

I'd like to call a vote to release Apache Superset version X.Y.Z RC1.

The release candidate:
- Git tag: vX.Y.Zrc1
- Git hash: abc123def456
- Source: https://dist.apache.org/repos/dist/dev/superset/X.Y.Zrc1/

Resources:
- Release notes: [link]
- CHANGELOG: [link]
- PR list: [link]

The vote will be open for at least 72 hours.

[ ] +1 approve
[ ] +0 no opinion
[ ] -1 disapprove (and reason why)

Thanks,
[Your name]
```

#### Regras de votação

- **Duração**: mínimo de 72 horas
- **Necessário**: 3 votos +1 de membros do PMC
- **Veto**: todo voto -1 precisa ser tratado

#### Checklist de testes

```markdown
- [ ] Source builds successfully
- [ ] Docker image builds
- [ ] Basic functionality works
- [ ] No critical bugs
- [ ] License check passes
- [ ] Security scan clean
```

### 4. Aprovação do release

#### Apuração dos votos

```
Subject: [RESULT][VOTE] Release Apache Superset X.Y.Z RC1

The vote to release Apache Superset X.Y.Z RC1 has passed.

+1 votes (binding):
- PMC Member 1
- PMC Member 2
- PMC Member 3

+1 votes (non-binding):
- Contributor 1
- Contributor 2

0 votes:
- None

-1 votes:
- None

Thank you to everyone who tested and voted!
```

### 5. Executar o release

#### Promover o RC a release

```bash
# Tag final release
git tag -a vX.Y.Z -m "Apache Superset X.Y.Z"
git push upstream vX.Y.Z

# Move from dev to release
svn mv https://dist.apache.org/repos/dist/dev/superset/X.Y.Zrc1 \
       https://dist.apache.org/repos/dist/release/superset/X.Y.Z
```

#### Publicar no PyPI

```bash
# Upload to PyPI
python -m twine upload dist/*X.Y.Z*
```

#### Construir as imagens Docker

```bash
# Build and push Docker images
docker build -t apache/superset:X.Y.Z .
docker push apache/superset:X.Y.Z
docker tag apache/superset:X.Y.Z apache/superset:latest
docker push apache/superset:latest
```

### 6. Tarefas pós-release

#### Atualizar a documentação

```bash
# Update docs version
cd docs
# Update docusaurus.config.js with new version
npm run build
```

#### E-mail de anúncio

Enviar para announce@apache.org e dev@superset.apache.org:

```
Subject: [ANNOUNCE] Apache Superset X.Y.Z Released

The Apache Superset team is pleased to announce the release of
Apache Superset X.Y.Z.

Apache Superset is a modern data exploration and visualization platform.

This release includes [number] commits from [number] contributors.

Highlights:
- Feature 1
- Feature 2
- Bug fixes and improvements

Download: https://superset.apache.org/docs/installation/
Release Notes: https://github.com/apache/superset/releases/tag/vX.Y.Z
PyPI: https://pypi.org/project/apache-superset/
Docker: docker pull apache/superset:X.Y.Z

Thanks to all contributors who made this release possible!

The Apache Superset Team
```

#### Atualizar o release no GitHub

```bash
# Create GitHub release
gh release create vX.Y.Z \
  --title "Apache Superset X.Y.Z" \
  --notes-file RELEASE_NOTES.md
```

## Para contribuidores

### Durante o feature freeze

#### O que é permitido

- ✅ Correções de bugs
- ✅ Atualizações de documentação
- ✅ Melhorias de testes
- ✅ Correções de segurança

#### O que não é permitido

- ❌ Novas funcionalidades
- ❌ Grandes refatorações
- ❌ Mudanças incompatíveis
- ❌ Mudanças arriscadas

### Testando RCs

#### Como testar

```bash
# Install RC from staging
pip install https://dist.apache.org/repos/dist/dev/superset/X.Y.Zrc1/apache-superset-X.Y.Zrc1.tar.gz

# Or use Docker
docker pull apache/superset:X.Y.Zrc1
```

#### O que testar

- Seus casos de uso
- Novas funcionalidades citadas nas notas de release
- Upgrade a partir da versão anterior
- Migrações de banco
- Fluxos críticos

#### Reportando problemas

```markdown
Found issue in RC1:

- Description: [what's wrong]
- Steps to reproduce: [how to trigger]
- Impact: [blocker/major/minor]
- Suggested fix: [if known]
```

### Manutenção do CHANGELOG

#### Formato

```markdown
## X.Y.Z (YYYY-MM-DD)

### Features

- feat: Description (#PR_NUMBER)

### Fixes

- fix: Description (#PR_NUMBER)

### Breaking Changes

- BREAKING: Description (#PR_NUMBER)
  Migration: Steps to migrate
```

#### Gerando o CHANGELOG

```bash
# Use git log to generate initial list
git log --oneline vX.Y-1.Z..vX.Y.Z | grep -E "^[a-f0-9]+ (feat|fix|perf|refactor|docs)"

# Group by type and format
```

## Processo para mudanças incompatíveis

### Documentação obrigatória

#### Entrada no UPDATING.md

> **Nota da tradução:** no original esta seção tem blocos de código aninhados com cercas desbalanceadas; abaixo está a mesma estrutura, corrigida.

````markdown
# X.Y.Z

## Breaking Change: [Title]

### Description

What changed and why.

### Before

```python
# Old way
old_function(param1, param2)
```

### After

```python
# New way
new_function(param1, param2, param3)
```

### Migration Steps

1. Update your code to...
2. Run migration script...
3. Test that...
````

### Processo de descontinuação (deprecation)

1. **Versão N**: marcar como obsoleto

   ```python
   @deprecated(version="3.0.0", remove_in="4.0.0")
   def old_function():
       warnings.warn("Use new_function instead", DeprecationWarning)
   ```

2. **Versão N+1**: manter obsoleto, com avisos

3. **Versão N+2**: remover completamente

## Releases de segurança

### Processo acelerado

- Sem RC para correções críticas de segurança
- Coordenar com security@apache.org
- Pode haver período de embargo
- Atribuição de CVE pela equipe de segurança da ASF

### Modelo de aviso de segurança

```markdown
CVE-YYYY-XXXXX: [Title]

Severity: [Critical/High/Medium/Low]
Affected Versions: < X.Y.Z
Fixed Version: X.Y.Z

Description:
[Vulnerability description]

Mitigation:
[How to fix or work around]

Credit:
[Reporter name/organization]
```

## Recursos

### Internos

- [Política de releases da Apache](https://www.apache.org/legal/release-policy.html)
- [Histórico de releases do Superset](https://github.com/apache/superset/releases)
- [Discussão sobre estratégia de versões](https://github.com/apache/superset/discussions)

### Ferramentas

- [Scripts de release](https://github.com/apache/superset/tree/master/scripts/release)
- [Scripts do repositório Superset](https://github.com/apache/superset/tree/master/scripts)

Próximo: voltar para a [Visão geral de contribuição](./overview.md)
