<a id="granular-export-controls"></a>

# Controles granulares de exportação

O Superset oferece controles granulares, baseados em permissões, para exportação de dados, exportação de imagens e operações de área de transferência. Eles substituem a permissão legada `can_csv` por três permissões finas, que podem ser atribuídas aos papéis de forma independente.

## Feature flag

Os controles granulares de exportação ficam atrás da feature flag `GRANULAR_EXPORT_CONTROLS`. Com a flag desabilitada, o comportamento legado da permissão `can_csv` é preservado.

```python
FEATURE_FLAGS = {
    "GRANULAR_EXPORT_CONTROLS": True,
}
```

<a id="permissions"></a>

## Permissões

| Permissão            | Recurso    | Controla                                                                     |
| -------------------- | ---------- | ---------------------------------------------------------------------------- |
| `can_export_data`    | `Superset` | Exportações de dados em CSV, Excel e JSON a partir de gráficos, dashboards e SQL Lab |
| `can_export_image`   | `Superset` | Exportações de capturas de tela (JPEG/PNG) e PDF de gráficos e dashboards    |
| `can_copy_clipboard` | `Superset` | Operações de copiar para a área de transferência no SQL Lab e no painel de dados do Explore |

<a id="default-role-assignments"></a>

## Atribuições padrão aos papéis

A migração concede as três novas permissões (`can_export_data`, `can_export_image`, `can_copy_clipboard`) a todo papel que hoje tem `can_csv`. Isso preserva o comportamento existente — nenhum papel perde acesso durante o upgrade.

Depois da migração, os admins podem revogar seletivamente permissões de exportação individuais de qualquer papel para restringir o acesso. Por exemplo, para impedir que usuários Gamma exportem dados ou imagens, mas ainda permitir operações de área de transferência, revogue `can_export_data` e `can_export_image` do papel Gamma.

<a id="configuration-steps"></a>

## Passos de configuração

1. **Habilite a feature flag** no `superset_config.py`:

   ```python
   FEATURE_FLAGS = {
       "GRANULAR_EXPORT_CONTROLS": True,
   }
   ```

2. **Rode a migração do banco** para registrar as novas permissões:

   ```bash
   superset db upgrade
   ```

3. **Inicialize as permissões** para popular os papéis:

   ```bash
   superset init
   ```

4. **Verifique as atribuições** em **Settings > List Roles**. Confirme que cada papel tem as permissões esperadas, conforme a tabela acima.

5. **Customize conforme necessário**: conceda ou revogue permissões de exportação individuais em qualquer papel pelo editor de papéis.

<a id="user-experience"></a>

## Experiência do usuário

Quando o usuário não tem uma permissão de exportação necessária:

- **Itens de menu** (CSV, Excel, JSON, captura de tela) aparecem **desabilitados**, com um ícone de informação explicando a restrição
- **Botões** (download no SQL Lab, copiar para a área de transferência) aparecem **desabilitados**, com tooltip ao passar o mouse
- **Endpoints de API** retornam **403 Forbidden** quando a permissão correspondente falta

<a id="api-enforcement"></a>

## Aplicação na API

Os endpoints abaixo aplicam as permissões granulares de exportação quando a feature flag está habilitada:

| Endpoint                                                  | Permissão exigida   |
| --------------------------------------------------------- | ------------------- |
| `GET /api/v1/chart/{id}/data/` (formato CSV/Excel)        | `can_export_data`   |
| `GET /api/v1/chart/{id}/cache_screenshot/`                | `can_export_image`  |
| `POST /api/v1/dashboard/{id}/cache_dashboard_screenshot/` | `can_export_image`  |
| `GET /api/v1/sqllab/export/{client_id}/`                  | `can_export_data`   |
| `POST /api/v1/sqllab/export_streaming/`                   | `can_export_data`   |
