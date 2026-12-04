# Schemas (modelos de dados) da API

448 schemas definidos em `components.schemas`. Descrições dos campos mantidas como no original (inglês), pois vêm do código-fonte.

[← Índice da API](README.md)

<a id="activitychangedby"></a>

## ActivityChangedBy

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string |  |  |
| `id` | integer |  |  |
| `last_name` | string |  |  |

<a id="activityimpact"></a>

## ActivityImpact

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `affected_charts` | array<[`ActivityImpactChart`](schemas.md#activityimpactchart)> |  | The affected sibling charts (id + name), sorted by name — the detail behind the ``charts`` count, rendered as the rollup entry's hover tooltip. Capped at 50 entries per record; ``charts`` always carries the full count. |
| `charts` | integer |  | Number of sibling charts on the path entity affected by the same related-record change at this transaction. |

<a id="activityimpactchart"></a>

## ActivityImpactChart

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  | Chart id. |
| `name` | string |  | Chart name at the change's transaction — it may differ from the live name if the chart was renamed since. |

<a id="activityrecord"></a>

## ActivityRecord

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `action_kind` | string (enum: `clone`, `import`, `restore`, `None`) |  | Transaction-level avenue that produced this record's batch: ``restore`` / ``import`` / ``clone``. ``null`` for ordinary saves. All records sharing a ``transaction_id`` share the same action_kind. The schema's third ``*_kind`` column (entity_kind / kind / action_kind), at transaction scope. _(anulável)_ |
| `changed_by` | allOf([`ActivityChangedBy`](schemas.md#activitychangedby)) |  | User who produced the change, or ``null`` when the saving user no longer exists in ``ab_user``. _(anulável)_ |
| `creation_kind` | string (enum: `pre_tracking`, `created`, `imported`, `unknown`, `None`) |  | Set only on the synthetic starting-version record (``kind == "__creation__"``): how the entity came to exist. ``"pre_tracking"`` — a retroactive baseline for an entity that predates versioning; ``"created"`` — a creation with tracking on; ``"imported"`` — an import, attributed to the importing user; ``"unknown"`` — an unstamped starting version whose creation provenance cannot be established. Machine values: display copy is owned by the client. _(anulável)_ |
| `entity_deleted` | boolean |  | True iff the source entity is hard-deleted (no live row by ``entity_id``). False for live and soft-deleted entities. |
| `entity_deletion_state` | string (enum: `soft_deleted`, `None`) |  | Present when the source entity has non-null ``deleted_at`` Absent or ``null`` otherwise. _(anulável)_ |
| `entity_kind` | string (enum: `dashboard`, `chart`, `dataset`) |  | User-facing kind of the source entity: one of ``"dashboard"`` / ``"chart"`` / ``"dataset"``. |
| `entity_name` | string |  | Name of the source entity *at the time of the change* — denormalized from the validity-strategy shadow row, or from the capture-time payload for ``__archive__`` records. Preserved across renames; redacted for deleted related entities. |
| `entity_uuid` | string |  | UUID of the source entity; ``null`` only when ``entity_deleted: true`` (the entity has been hard-deleted since the change was recorded). _(anulável)_ |
| `first_tracked_save` | boolean |  | True when this record's transaction is the entity's FIRST tracked save (first UPDATE after the retroactive baseline). Such transactions can carry dozens of params-normalization records for entities that predate versioning; clients use the marker to collapse them rather than render each delta as a user edit. Matched against the LIVE row's (id, uuid), so it is always false for hard-deleted entities (no live row) and for shadow rows predating the entity's current uuid. |
| `from_value` | object |  | Prior value; ``null`` = didn't exist. _(anulável)_ |
| `impact` | allOf([`ActivityImpact`](schemas.md#activityimpact)) |  | Optional dependent-count for ``source: "related"`` records — e.g., ``{"charts": 4}`` for a dataset edit that affected 4 charts on the path dashboard at the change's transaction. Absent for ``source: "self"`` records and for related records without dependents. _(anulável)_ |
| `issued_at` | string (date-time) |  | UTC timestamp; primary ordering key (DESC). |
| `kind` | string (enum: `filter`, `metric`, `dimension`, `column`, `chart`, `row`, `tab`, `tabs`, `header`, `markdown`, `divider`, `time_range`, …) |  | Content category — what kind of thing changed. ``field`` is the fallback for scalar changes without a more specific category. Per-record. ``__archive__`` announces a chart archive in related dashboard activity only. |
| `operation` | string (enum: `add`, `remove`, `move`, `edit`, `update`, `announce`) |  | Per-record verb: ``add`` / ``remove`` / ``move`` / ``edit``. Explicit instead of inferred from ``from_value`` / ``to_value`` null-tests. ``move`` only fires for layout records. |
| `path` | array<string> |  | Pure navigation address — no verb or kind embedded. Examples: ``['slice_name']``, ``['params', 'adhoc_filters', 'country']``, ``['CHART-x']`` for a layout add/remove/move, ``['HEADER-y', 'text']`` for a layout edit leaf. The verb lives in ``operation``, the element type in ``kind``. _(anulável)_ |
| `source` | string (enum: `self`, `related`) |  | ``"self"`` if ``(entity_kind, entity_id)`` matches the path entity; else ``"related"``. Drives the frontend's no-group-under-save rendering rule. |
| `summary` | string |  | Synthesized headline for ``source: "related"`` records — e.g., ``"Dataset updated: Sales Transactions"`` or ``"Chart archived: Sales"``. Empty string for ``source: "self"`` records, except ``__meta__`` self records (e.g. restore announcements), which carry their own headline. |
| `to_value` | object |  | New value; ``null`` = removed. For ``__archive__``, an object with the archived chart's ``entity_uuid`` and capture-time ``entity_name``; null when related detail is redacted. _(anulável)_ |
| `transaction_id` | integer |  | Stable secondary ordering key; never reused. |
| `version_uuid` | string |  | Stable UUIDv5 identifier for the source version (``derive_version_uuid(entity_uuid, transaction_id)``). Identical to what ``/versions/<version_uuid>/`` would return for the same change. |

<a id="activityresponse"></a>

## ActivityResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer |  | Total record count across all pages (the filtered + denormalized stream), not just the current page. When ``truncated`` is true this is a floor (the count within the fetched window), not the absolute total. |
| `result` | array<[`ActivityRecord`](schemas.md#activityrecord)> |  |  |
| `truncated` | boolean |  | True when the request hit the per-request fetch ceiling and older records exist beyond the returned window. Narrow the time range (``since``/``until``) to see them. |

<a id="advanced-data-type-convert-schema"></a>

## advanced_data_type_convert_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `type` | string | sim |  _(padrão: `"port"`)_ |
| `values` | array<object> | sim |  |

<a id="advanceddatatypeschema"></a>

## AdvancedDataTypeSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `display_value` | string |  | The string representation of the parsed values |
| `error_message` | string |  |  |
| `valid_filter_operators` | array<string> |  |  |
| `values` | array<string> |  |  |

<a id="annotationlayer"></a>

## AnnotationLayer

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `annotationType` | string (enum: `FORMULA`, `INTERVAL`, `EVENT`, `TIME_SERIES`) |  | Type of annotation layer |
| `color` | string |  | Layer color _(anulável)_ |
| `descriptionColumns` | array<string> |  | Columns to use as the description. If none are provided, all will be shown. |
| `hideLine` | boolean |  | Should line be hidden. Only applies to line annotations _(anulável)_ |
| `intervalEndColumn` | string |  | Column containing end of interval. Only applies to interval layers _(anulável)_ |
| `name` | string | sim | Name of layer |
| `opacity` | string (enum: ``, `opacityLow`, `opacityMedium`, `opacityHigh`, `None`) |  | Opacity of layer _(anulável)_ |
| `overrides` | object |  | which properties should be overridable _(anulável)_ |
| `show` | boolean | sim | Should the layer be shown |
| `showLabel` | boolean |  | Should the label always be shown _(anulável)_ |
| `showMarkers` | boolean | sim | Should markers be shown. Only applies to line annotations. |
| `sourceType` | string (enum: ``, `line`, `NATIVE`, `table`) |  | Type of source for annotation data |
| `style` | string (enum: `dashed`, `dotted`, `solid`, `longDashed`) |  | Line style. Only applies to time-series annotations |
| `timeColumn` | string |  | Column with event date or interval start date _(anulável)_ |
| `titleColumn` | string |  | Column with title _(anulável)_ |
| `value` | object | sim | For formula annotations, this contains the formula. For other types, this is the primary key of the source object. |
| `width` | number |  | Width of annotation line |

<a id="annotationlayerrestapi-get"></a>

## AnnotationLayerRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `descr` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `name` | string |  |  _(anulável)_ |

<a id="annotationlayerrestapi-get-list"></a>

## AnnotationLayerRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`AnnotationLayerRestApi.get_list.User1`](schemas.md#annotationlayerrestapi-get-list-user1) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`AnnotationLayerRestApi.get_list.User`](schemas.md#annotationlayerrestapi-get-list-user) |  |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `descr` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `name` | string |  |  _(anulável)_ |

<a id="annotationlayerrestapi-get-list-user"></a>

## AnnotationLayerRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="annotationlayerrestapi-get-list-user1"></a>

## AnnotationLayerRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="annotationlayerrestapi-post"></a>

## AnnotationLayerRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `descr` | string |  | Give a description for this annotation layer _(anulável)_ |
| `name` | string | sim | The annotation layer name |

<a id="annotationlayerrestapi-put"></a>

## AnnotationLayerRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `descr` | string |  | Give a description for this annotation layer |
| `name` | string |  | The annotation layer name |

<a id="annotationrestapi-get"></a>

## AnnotationRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `end_dttm` | string (date-time) |  |  _(anulável)_ |
| `id` | integer |  |  |
| `json_metadata` | string |  |  _(anulável)_ |
| `layer` | [`AnnotationRestApi.get.AnnotationLayer`](schemas.md#annotationrestapi-get-annotationlayer) | sim |  |
| `long_descr` | string |  |  _(anulável)_ |
| `short_descr` | string |  |  _(anulável)_ |
| `start_dttm` | string (date-time) |  |  _(anulável)_ |

<a id="annotationrestapi-get-annotationlayer"></a>

## AnnotationRestApi.get.AnnotationLayer

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  _(anulável)_ |

<a id="annotationrestapi-get-list"></a>

## AnnotationRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`AnnotationRestApi.get_list.User`](schemas.md#annotationrestapi-get-list-user) |  |  |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`AnnotationRestApi.get_list.User1`](schemas.md#annotationrestapi-get-list-user1) |  |  |
| `end_dttm` | string (date-time) |  |  _(anulável)_ |
| `id` | integer |  |  |
| `long_descr` | string |  |  _(anulável)_ |
| `short_descr` | string |  |  _(anulável)_ |
| `start_dttm` | string (date-time) |  |  _(anulável)_ |

<a id="annotationrestapi-get-list-user"></a>

## AnnotationRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |

<a id="annotationrestapi-get-list-user1"></a>

## AnnotationRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |

<a id="annotationrestapi-post"></a>

## AnnotationRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `end_dttm` | string (date-time) | sim | The annotation end date time |
| `json_metadata` | string |  | JSON metadata _(anulável)_ |
| `long_descr` | string |  | A long description _(anulável)_ |
| `short_descr` | string | sim | A short description |
| `start_dttm` | string (date-time) | sim | The annotation start date time |

<a id="annotationrestapi-put"></a>

## AnnotationRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `end_dttm` | string (date-time) |  | The annotation end date time |
| `json_metadata` | string |  | JSON metadata _(anulável)_ |
| `long_descr` | string |  | A long description _(anulável)_ |
| `short_descr` | string |  | A short description |
| `start_dttm` | string (date-time) |  | The annotation start date time |

<a id="availabledomainsschema"></a>

## AvailableDomainsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `domains` | array<string> |  |  |

<a id="cacheinvalidationrequestschema"></a>

## CacheInvalidationRequestSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `datasource_uids` | array<string> |  | The uid of the dataset/datasource this new chart will use. A complete datasource identification needs `datasource_uid` |
| `datasources` | array<[`Datasource`](schemas.md#datasource)> |  | A list of the data source and database names |

<a id="cacherestapi-get"></a>

## CacheRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="cacherestapi-get-list"></a>

## CacheRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="cacherestapi-post"></a>

## CacheRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="cacherestapi-put"></a>

## CacheRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="canvasrestapi-get"></a>

## CanvasRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `certification_details` | string |  |  _(anulável)_ |
| `certified_by` | string |  |  _(anulável)_ |
| `changed_by` | [`CanvasRestApi.get.User`](schemas.md#canvasrestapi-get-user) |  |  |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`CanvasRestApi.get.User1`](schemas.md#canvasrestapi-get-user1) |  |  |
| `css` | string |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<[`CanvasRestApi.get.Subject`](schemas.md#canvasrestapi-get-subject)> |  |  |
| `external_url` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  |
| `revision` | integer |  |  |
| `slug` | string |  |  _(anulável)_ |
| `theme` | [`CanvasRestApi.get.Theme`](schemas.md#canvasrestapi-get-theme) |  |  |
| `theme_id` | object |  |  _(anulável, padrão: `null`)_ |
| `title` | string | sim |  |
| `url` | object |  |  _(somente leitura)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<[`CanvasRestApi.get.Subject1`](schemas.md#canvasrestapi-get-subject1)> |  |  |

<a id="canvasrestapi-get-subject"></a>

## CanvasRestApi.get.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="canvasrestapi-get-subject1"></a>

## CanvasRestApi.get.Subject1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="canvasrestapi-get-theme"></a>

## CanvasRestApi.get.Theme

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `json_data` | string |  |  _(anulável)_ |
| `theme_name` | string |  |  _(anulável)_ |

<a id="canvasrestapi-get-user"></a>

## CanvasRestApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="canvasrestapi-get-user1"></a>

## CanvasRestApi.get.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="canvasrestapi-get-list"></a>

## CanvasRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `certification_details` | string |  |  _(anulável)_ |
| `certified_by` | string |  |  _(anulável)_ |
| `changed_by` | [`CanvasRestApi.get_list.User`](schemas.md#canvasrestapi-get-list-user) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`CanvasRestApi.get_list.User1`](schemas.md#canvasrestapi-get-list-user1) |  |  |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<[`CanvasRestApi.get_list.Subject`](schemas.md#canvasrestapi-get-list-subject)> |  |  |
| `id` | integer |  |  |
| `slug` | string |  |  _(anulável)_ |
| `title` | string | sim |  |
| `url` | object |  |  _(somente leitura)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="canvasrestapi-get-list-subject"></a>

## CanvasRestApi.get_list.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="canvasrestapi-get-list-user"></a>

## CanvasRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="canvasrestapi-get-list-user1"></a>

## CanvasRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="canvasrestapi-post"></a>

## CanvasRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `certification_details` | string |  | Details of the certification. _(anulável)_ |
| `certified_by` | string |  | Person or group that has certified this canvas. _(anulável)_ |
| `css` | string |  | Custom CSS applied to the canvas page. _(anulável)_ |
| `definition` | object |  | Initial canvas definition. Changed afterwards only through the definition operations endpoint. _(anulável)_ |
| `description` | string |  | What the canvas shows, for readers and agents. _(anulável)_ |
| `editors` | array<integer> |  |  |
| `external_url` | string |  | Where the canvas is managed when managed externally. _(anulável)_ |
| `is_managed_externally` | boolean |  | Whether the canvas is managed by an external system, e.g. as code. _(anulável)_ |
| `slug` | string |  | Readable key for the canvas URL, e.g. /canvas/sales-overview/. Unique, not all digits, and not 'list'. _(anulável)_ |
| `theme_id` | integer |  | Theme applied to the canvas; the default theme when unset. _(anulável)_ |
| `title` | string | sim | The canvas' title. |
| `viewers` | array<integer> |  |  |

<a id="canvasrestapi-put"></a>

## CanvasRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `certification_details` | string |  | Details of the certification. _(anulável)_ |
| `certified_by` | string |  | Person or group that has certified this canvas. _(anulável)_ |
| `css` | string |  | Custom CSS applied to the canvas page. _(anulável)_ |
| `description` | string |  | What the canvas shows, for readers and agents. _(anulável)_ |
| `editors` | array<integer> |  |  |
| `external_url` | string |  | Where the canvas is managed when managed externally. _(anulável)_ |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `slug` | string |  | Readable key for the canvas URL, e.g. /canvas/sales-overview/. Unique, not all digits, and not 'list'. _(anulável)_ |
| `theme_id` | integer |  | Theme applied to the canvas; the default theme when unset. _(anulável)_ |
| `title` | string |  | The canvas' title. |
| `viewers` | array<integer> |  |  |

<a id="catalogsresponseschema"></a>

## CatalogsResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `result` | array<string> |  |  |

<a id="chart-get-list-schema"></a>

## chart_get_list_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `columns` | array<string> |  |  |
| `filters` | array<object> |  |  |
| `include_archived_dashboards` | boolean |  | Append archived dashboards the caller may enumerate to each returned chart's dashboards, marked archived. Ignored unless soft delete is enabled. _(padrão: `false`)_ |
| `keys` | array<string (enum: `list_columns`, `order_columns`, `label_columns`, `description_columns`, `list_title`, `none`)> |  |  |
| `order_column` | string |  |  |
| `order_direction` | string (enum: `asc`, `desc`) |  |  |
| `page` | integer |  |  |
| `page_size` | integer |  |  |
| `select_columns` | array<string> |  |  |
| `viz_type_order` | array<string> |  | Visualization type slugs in display-name order. Used only when order_column is viz_type. |

<a id="chartcachescreenshotresponseschema"></a>

## ChartCacheScreenshotResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_key` | string |  | The cache key |
| `chart_url` | string |  | The url to render the chart |
| `image_url` | string |  | The url to fetch the screenshot |
| `task_status` | string |  | The status of the async screenshot |
| `task_updated_at` | string |  | The timestamp of the last change in status |

<a id="chartcachewarmuprequestschema"></a>

## ChartCacheWarmUpRequestSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `chart_id` | integer | sim | The ID of the chart to warm up cache for |
| `dashboard_id` | integer |  | The ID of the dashboard to get filters for when warming cache |
| `extra_filters` | string |  | Extra filters to apply when warming up cache |

<a id="chartcachewarmupresponseschema"></a>

## ChartCacheWarmUpResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `result` | array<[`ChartCacheWarmUpResponseSingle`](schemas.md#chartcachewarmupresponsesingle)> |  | A list of each chart's warmup status and errors if any |

<a id="chartcachewarmupresponsesingle"></a>

## ChartCacheWarmUpResponseSingle

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `chart_id` | integer |  | The ID of the chart the status belongs to |
| `viz_error` | string |  | Error that occurred when warming cache for chart |
| `viz_status` | string |  | Status of the underlying query for the viz |

<a id="chartdataadhocmetricschema"></a>

## ChartDataAdhocMetricSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `aggregate` | string (enum: `AVG`, `COUNT`, `COUNT_DISTINCT`, `MAX`, `MIN`, `SUM`, `MEDIAN`, `STDDEV_SAMP`, `VAR_SAMP`) |  | Aggregation operator.Only required for simple expression types. |
| `column` | [`ChartDataColumn`](schemas.md#chartdatacolumn) |  |  |
| `expressionType` | string (enum: `SIMPLE`, `SQL`) | sim | Simple or SQL metric |
| `hasCustomLabel` | boolean |  | When false, the label will be automatically generated based on the aggregate expression. When true, a custom label has to be specified. |
| `isExtra` | boolean |  | Indicates if the filter has been added by a filter component as opposed to being a part of the original query. |
| `label` | string |  | Label for the metric. Is automatically generated unlesshasCustomLabel is true, in which case label must be defined. |
| `optionName` | string |  | Unique identifier. Can be any string value, as long as all metrics have a unique identifier. If undefined, a random namewill be generated. |
| `sqlExpression` | string |  | The metric as defined by a SQL aggregate expression. Only required for SQL expression type. |
| `timeGrain` | string |  | Optional time grain for temporal filters |

<a id="chartdataaggregateoptionsschema"></a>

## ChartDataAggregateOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `aggregates` | object |  | The keys are the name of the aggregate column to be created, and the values specify the details of how to apply the aggregation. If an operator requires additional options, these can be passed here to be unpacked in the operator call. The following numpy operators are supported: average, argmin, argmax, cumsum, cumprod, max, mean, median, nansum, nanmin, nanmax, nanmean, nanmedian, min, percentile, prod, product, std, sum, var. Any options required by the operator can be passed to the `options` object.  In the example, a new column `first_quantile` is created based on values in the column `my_col` using the `percentile` operator with the `q=0.25` parameter. |
| `groupby` | array<string> | sim |  |

<a id="chartdataasyncresponseschema"></a>

## ChartDataAsyncResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cursor` | string |  | Status-changes recovery cursor captured before any task was created. The client polls `/api/v1/task/status_changes` from it and is guaranteed to observe each task's completion. |
| `tab_id` | string |  | The per-client (e.g. browser-tab) id echoed back when the caller advertised one, so a later cancel detaches exactly that client. Absent when the caller supplied none. _(anulável)_ |
| `task_ids` | array<string> |  | UUIDs of the scheduled GTF tasks (one per QueryObject that missed the cache), in query order. The client polls `/api/v1/task/status_changes`, aggregates these tasks' statuses, and re-issues this request once they all succeed. |

<a id="chartdataboxplotoptionsschema"></a>

## ChartDataBoxplotOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `density_bandwidth` | number |  | Multiplier on the automatically chosen density bandwidth. Defaults to 1.0 and is used only when density_points is supplied. |
| `density_points` | integer |  | Number of density curve points per group and metric. Omit or use null to keep ordinary boxplot output. Violin chart requests use 100 points. _(anulável)_ |
| `groupby` | array<string> |  |  _(anulável)_ |
| `metrics` | array<object> |  | Aggregate expressions. Metrics can be passed as both references to datasource metrics (strings), or ad-hoc metricswhich are defined only within the query object. See `ChartDataAdhocMetricSchema` for the structure of ad-hoc metrics. When metrics is undefined or null, the query is executed without a groupby. However, when metrics is an array (length >= 0), a groupby clause is added to the query. _(anulável)_ |
| `percentiles` | object |  | Upper and lower percentiles for percentile whisker type. |
| `whisker_type` | string (enum: `tukey`, `min/max`, `percentile`) | sim | Whisker type. Any numpy function will work. |

<a id="chartdatacolumn"></a>

## ChartDataColumn

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `column_name` | string |  | The name of the target column |
| `type` | string |  | Type of target column |

<a id="chartdatacontributionoptionsschema"></a>

## ChartDataContributionOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `orientation` | string (enum: `row`, `column`) | sim | Should cell values be calculated across the row or column. |

<a id="chartdatadatasource"></a>

## ChartDataDatasource

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | object | sim | Datasource id or uuid |
| `type` | string (enum: `table`, `dataset`, `query`, `saved_query`, `view`, `semantic_view`) |  | Datasource type |

<a id="chartdataextras"></a>

## ChartDataExtras

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `column_order` | array<string> |  | Ordered list of column names for result ordering. Used to preserve user's column reordering (including mixed dimension columns and metrics) _(anulável)_ |
| `having` | string |  | HAVING clause to be added to aggregate queries using AND operator. |
| `instant_time_comparison_range` | string |  | This is only set using the new time comparison controls that is made available in some plugins behind the experimental feature flag. _(anulável)_ |
| `relative_end` | string (enum: `today`, `now`) |  | End time for relative time deltas. Default: `config["DEFAULT_RELATIVE_START_TIME"]` |
| `relative_start` | string (enum: `today`, `now`) |  | Start time for relative time deltas. Default: `config["DEFAULT_RELATIVE_START_TIME"]` |
| `semantic_selection_version` | string |  | Identity encoding used for semantic member selections. _(anulável)_ |
| `time_grain_sqla` | string |  | To what level of granularity should the temporal column be aggregated. Supports [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Durations) durations. _(anulável)_ |
| `transpile_to_dialect` | boolean |  | If true, WHERE/HAVING clauses will be transpiled to the target database dialect using SQLGlot. _(anulável)_ |
| `where` | string |  | WHERE clause to be added to queries using AND operator. |

<a id="chartdatafilter"></a>

## ChartDataFilter

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `col` | object | sim | The column to filter by. Can be either a string (physical or saved expression) or an object (adhoc column) |
| `grain` | string |  | Optional time grain for temporal filters |
| `isExtra` | boolean |  | Indicates if the filter has been added by a filter component as opposed to being a part of the original query. |
| `op` | string (enum: `==`, `!=`, `>`, `<`, `>=`, `<=`, `LIKE`, `NOT LIKE`, `ILIKE`, `NOT ILIKE`, `IS NULL`, `IS NOT NULL`, …) | sim | The comparison operator. |
| `val` | object |  | The value or values to compare against. Can be a string, integer, decimal, None or list, depending on the operator. _(anulável)_ |

<a id="chartdatageodeticparseoptionsschema"></a>

## ChartDataGeodeticParseOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `altitude` | string |  | Name of target column for decoded altitude. If omitted, altitude information in geodetic string is ignored. |
| `geodetic` | string | sim | Name of source column containing geodetic point strings |
| `latitude` | string | sim | Name of target column for decoded latitude |
| `longitude` | string | sim | Name of target column for decoded longitude |

<a id="chartdatageohashdecodeoptionsschema"></a>

## ChartDataGeohashDecodeOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `geohash` | string | sim | Name of source column containing geohash string |
| `latitude` | string | sim | Name of target column for decoded latitude |
| `longitude` | string | sim | Name of target column for decoded longitude |

<a id="chartdatageohashencodeoptionsschema"></a>

## ChartDataGeohashEncodeOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `geohash` | string | sim | Name of target column for encoded geohash string |
| `latitude` | string | sim | Name of source latitude column |
| `longitude` | string | sim | Name of source longitude column |

<a id="chartdatapivotoptionsschema"></a>

## ChartDataPivotOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `aggregates` | object |  | The keys are the name of the aggregate column to be created, and the values specify the details of how to apply the aggregation. If an operator requires additional options, these can be passed here to be unpacked in the operator call. The following numpy operators are supported: average, argmin, argmax, cumsum, cumprod, max, mean, median, nansum, nanmin, nanmax, nanmean, nanmedian, min, percentile, prod, product, std, sum, var. Any options required by the operator can be passed to the `options` object.  In the example, a new column `first_quantile` is created based on values in the column `my_col` using the `percentile` operator with the `q=0.25` parameter. |
| `column_fill_value` | string |  | Value to replace missing pivot columns names with. |
| `columns` | array<string> |  | Columns to group by on the table columns |
| `drop_missing_columns` | boolean |  | Do not include columns whose entries are all missing (default: `true`). |
| `index` | array<string> | sim | Columns to group by on the table index (=rows) |
| `marginal_distribution_name` | string |  | Name of marginal distribution row/column. (default: `All`) |
| `marginal_distributions` | boolean |  | Add totals for row/column. (default: `false`) |
| `metric_fill_value` | number |  | Value to replace missing values with in aggregate calculations. |

<a id="chartdatapostprocessingoperation"></a>

## ChartDataPostProcessingOperation

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `operation` | string | sim | Post processing operation type |
| `options` | object |  | Options specifying how to perform the operation. Please refer to the respective post processing operation option schemas. For example, `ChartDataPostProcessingOperationOptions` specifies the required options for the pivot operation. |

<a id="chartdataprophetoptionsschema"></a>

## ChartDataProphetOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `confidence_interval` | number | sim | Width of predicted confidence interval |
| `daily_seasonality` | object |  | Should daily seasonality be applied. An integer value will specify Fourier order of seasonality, `None` will automatically detect seasonality. |
| `index` | string |  | Name of the column holding the x-axis data. Defaults to `__timestamp`. |
| `periods` | integer | sim | Time periods (in units of `time_grain`) to predict into the future |
| `time_grain` | string (enum: `PT1S`, `PT5S`, `PT30S`, `PT1M`, `PT5M`, `PT10M`, `PT15M`, `PT30M`, `PT0.5H`, `PT1H`, `PT6H`, `P1D`, …) | sim | Time grain used to specify time period increments in prediction. Supports [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Durations) durations. |
| `weekly_seasonality` | object |  | Should weekly seasonality be applied. An integer value will specify Fourier order of seasonality, `None` will automatically detect seasonality. |
| `yearly_seasonality` | object |  | Should yearly seasonality be applied. An integer value will specify Fourier order of seasonality, `None` will automatically detect seasonality. |

<a id="chartdataquerycontextschema"></a>

## ChartDataQueryContextSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `async_mode` | boolean |  | Opt this request into asynchronous execution on the Global Task Framework (requires the GLOBAL_ASYNC_QUERIES feature flag). When true the response is HTTP 202 with the query task ids to poll; when absent or false the query runs synchronously (HTTP 200). Default: `false`. _(anulável)_ |
| `client_id` | string |  | Client-generated id identifying this chart query run. When the database supports query cancellation, it lets the client stop the running query via POST /api/v1/chart/data/stop. Scoped to the requesting user, so it can never address another user's query. _(anulável)_ |
| `custom_cache_timeout` | integer |  | Override the default cache timeout _(anulável)_ |
| `datasource` | [`ChartDataDatasource`](schemas.md#chartdatadatasource) | sim |  |
| `force` | boolean |  | Should the queries be forced to load from the source. Default: `false` _(anulável)_ |
| `force_nonce` | string |  | Forced-refresh idempotency token for a single-query request: the async task's UUID (as returned in the 202 `task_ids`). Sent on the synchronous read-back of a forced refresh so it reads the result the task warmed instead of recomputing; concurrent refreshes joining the same shared task read back under the same token. Multi-query requests set the per-query `force_nonce` on each query instead. Ignored when `force` is false. _(anulável)_ |
| `form_data` | object |  |  _(anulável)_ |
| `queries` | array<[`ChartDataQueryObject`](schemas.md#chartdataqueryobject)> | sim |  |
| `result_format` |  (enum: `csv`, `json`, `xlsx`, `arrow`) |  |  |
| `result_type` |  (enum: `columns`, `full`, `query`, `results`, `samples`, `timegrains`, `post_processed`, `drill_detail`) |  |  |
| `tab_id` | string |  | Opaque per-browser-tab id (see the frontend `getTabId`). On an async request it ref-counts this tab as a consumer of the shared chart-data task so a cancel/navigate-away from one tab doesn't abort a task another tab still awaits. Read by the API as a request-level routing hint; not part of the query context. _(anulável)_ |

<a id="chartdataqueryobject"></a>

## ChartDataQueryObject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `annotation_layers` | array<[`AnnotationLayer`](schemas.md#annotationlayer)> |  | Annotation layers to apply to chart _(anulável)_ |
| `applied_time_extras` | object |  | A mapping of temporal extras that have been applied to the query _(anulável)_ |
| `apply_fetch_values_predicate` | boolean |  | Add fetch values predicate (where clause) to query if defined in datasource _(anulável)_ |
| `columns` | array<object> |  | Columns which to select in the query. _(anulável)_ |
| `datasource` | allOf([`ChartDataDatasource`](schemas.md#chartdatadatasource)) |  |  _(anulável)_ |
| `extras` | allOf([`ChartDataExtras`](schemas.md#chartdataextras)) |  | Extra parameters to add to the query. _(anulável)_ |
| `filters` | array<[`ChartDataFilter`](schemas.md#chartdatafilter)> |  |  _(anulável)_ |
| `force_nonce` | string |  | Per-query forced-refresh idempotency token: the async task's UUID (as returned in the 202 `task_ids`, in query order). Sent on the synchronous read-back of a forced refresh so it reads the result the task warmed instead of recomputing. Because the token is the task's identity, concurrent refreshes joining the same shared task read back under the same token. Ignored when `force` is false. _(anulável)_ |
| `granularity` | string |  | Name of temporal column used for time filtering. _(anulável)_ |
| `granularity_sqla` | string |  | Name of temporal column used for time filtering for SQL datasources. This field is deprecated, use `granularity` instead. _(anulável)_ |
| `group_others_when_limit_reached` | boolean |  | When true, groups remaining series into an 'Others' category when series limit is reached. Prevents incomplete data. _(anulável, padrão: `false`)_ |
| `groupby` | array<object> |  | Columns by which to group the query. This field is deprecated, use `columns` instead. _(anulável)_ |
| `grouping_sets` | array<array<string>> |  | Rollup levels for non-additive totals: each entry is the list of groupby columns to group at that level (e.g. the empty list is the grand total). When set and the engine supports it, the levels are computed in a single GROUPING SETS query. _(anulável, padrão: `null`)_ |
| `having` | string |  | HAVING clause to be added to aggregate queries using AND operator. This field is deprecated and should be passed to `extras`. _(anulável)_ |
| `is_rowcount` | boolean |  | Should the rowcount of the actual query be returned _(anulável)_ |
| `is_timeseries` | boolean |  | Is the `query_object` a timeseries. _(anulável)_ |
| `is_window_totals` | boolean |  | Return the sum of each metric over the first `row_limit` rows of the query. Used as the denominator of percentages over the row limit when the chart is paged; see the `window_row_limit` option of the `contribution` post-processing operation. _(anulável)_ |
| `metrics` | array<object> |  | Aggregate expressions. Metrics can be passed as both references to datasource metrics (strings), or ad-hoc metricswhich are defined only within the query object. See `ChartDataAdhocMetricSchema` for the structure of ad-hoc metrics. _(anulável)_ |
| `order_desc` | boolean |  | Reverse order. Default: `false` _(anulável)_ |
| `orderby` | array<object> |  | Expects a list of lists where the first element is the column name which to sort by, and the second element is a boolean. _(anulável)_ |
| `post_processing` | array<allOf([`ChartDataPostProcessingOperation`](schemas.md#chartdatapostprocessingoperation))> |  | Post processing operations to be applied to the result set. Operations are applied to the result set in sequential order. _(anulável)_ |
| `result_type` |  (enum: `columns`, `full`, `query`, `results`, `samples`, `timegrains`, `post_processed`, `drill_detail`, `None`) |  |  _(anulável)_ |
| `row_limit` | integer |  | Maximum row count (0=disabled). Default: `config["ROW_LIMIT"]` _(anulável)_ |
| `row_offset` | integer |  | Number of rows to skip. Default: `0` _(anulável)_ |
| `series_columns` | array<object> |  | Columns to use when limiting series count. All columns must be present in the `columns` property. Requires `series_limit` and `series_limit_metric` to be set. _(anulável)_ |
| `series_limit` | integer |  | Maximum number of series. Requires `series` and `series_limit_metric` to be set. _(anulável)_ |
| `series_limit_metric` | object |  | Metric used to limit timeseries queries by. Requires `series` and `series_limit` to be set. _(anulável)_ |
| `time_compare_full_range` | boolean |  | When using a time comparison (time_offsets), plot each shifted series across its full time range instead of truncating it to the main series' range. Useful for comparing a partial current period against complete prior periods. _(anulável)_ |
| `time_offsets` | array<string> |  |  _(anulável)_ |
| `time_range` | string |  | A time rage, either expressed as a colon separated string `since : until` or human readable freeform. Valid formats for `since` and `until` are:  - ISO 8601 - X days/years/hours/day/year/weeks - X days/years/hours/day/year/weeks ago - X days/years/hours/day/year/weeks from now  Additionally, the following freeform can be used:  - Last day - Last week - Last month - Last quarter - Last year - No filter - Last X seconds/minutes/hours/days/weeks/months/years - Next X seconds/minutes/hours/days/weeks/months/years _(anulável)_ |
| `time_shift` | string |  | A human-readable date/time string. Please refer to [parsdatetime](https://github.com/bear/parsedatetime) documentation for details on valid values. _(anulável)_ |
| `timeseries_limit` | integer |  | Maximum row count for timeseries queries. This field is deprecated, use `series_limit` instead.Default: `0` _(anulável)_ |
| `timeseries_limit_metric` | object |  | Metric used to limit timeseries queries by. This field is deprecated, use `series_limit_metric` instead. _(anulável)_ |
| `url_params` | object |  | Optional query parameters passed to a dashboard or Explore  view _(anulável)_ |
| `where` | string |  | WHERE clause to be added to queries using AND operator.This field is deprecated and should be passed to `extras`. _(anulável)_ |

<a id="chartdataquerytiming"></a>

## ChartDataQueryTiming

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_resolution_ms` | number | sim |  _(anulável)_ |
| `data_acquisition_ms` | number | sim |  _(anulável)_ |
| `payload_assembly_ms` | number | sim |  _(anulável)_ |
| `query_planning_ms` | number | sim |  _(anulável)_ |
| `total_ms` | number | sim |  |

<a id="chartdataresponseresult"></a>

## ChartDataResponseResult

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `annotation_data` | array<object> |  | All requested annotation data _(anulável)_ |
| `applied_filters` | array<object> |  | A list with applied filters |
| `cache_key` | string | sim | Unique cache key for query object _(anulável)_ |
| `cache_timeout` | integer | sim | Cache timeout in following order: custom timeout, datasource timeout, cache default timeout, config default cache timeout. _(anulável)_ |
| `cached_dttm` | string | sim | Cache timestamp _(anulável)_ |
| `colnames` | array<string> |  | A list of column names |
| `coltypes` | array<integer> |  | A list of generic data types of each column |
| `data` | array<object> |  | A list with results |
| `detected_currency` | string |  | Detected ISO 4217 currency code when AUTO mode is used. Returns the currency code if all filtered data contains a single currency or null if multiple currencies are present. _(anulável, padrão: `null`)_ |
| `error` | string |  | Error _(anulável)_ |
| `from_dttm` | integer |  | Start timestamp of time range _(anulável)_ |
| `is_cached` | boolean | sim | Is the result cached |
| `queried_dttm` | string | sim | UTC timestamp when the query was executed (ISO 8601 format) _(anulável)_ |
| `query` | string |  | The executed query statement. May be absent when validation errors occur. _(anulável)_ |
| `rejected_filters` | array<object> |  | A list with rejected filters |
| `rowcount` | integer |  | Amount of rows in result set |
| `semantic_cache_status` | string (enum: `HIT`, `MISS`, `MIXED`, `None`) |  | Semantic containment cache provenance of this query: HIT when every semantic query behind it was served from containment, MISS when none was, MIXED when only some were (for example a time-comparison offset). _(anulável)_ |
| `stacktrace` | string |  | Stacktrace if there was an error _(anulável)_ |
| `status` | string (enum: `stopped`, `failed`, `pending`, `running`, `scheduled`, `success`, `timed_out`) |  | Status of the query |
| `timing` | allOf([`ChartDataTiming`](schemas.md#chartdatatiming)) |  | Optional versioned query lifecycle timing breakdown in milliseconds. Present only when CHART_DATA_INCLUDE_TIMING is enabled; disabled by default. |
| `to_dttm` | integer |  | End timestamp of time range _(anulável)_ |
| `warning` | string |  | Warning message when results were truncated _(anulável)_ |

<a id="chartdataresponseschema"></a>

## ChartDataResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `dashboard_filters` | allOf([`DashboardFiltersResponseSchema`](schemas.md#dashboardfiltersresponseschema)) |  | Metadata about dashboard native filters applied to the query. Only present when filters_dashboard_id is provided. |
| `result` | array<[`ChartDataResponseResult`](schemas.md#chartdataresponseresult)> |  | A list of results for each corresponding query in the request. |

<a id="chartdatarestapi-get"></a>

## ChartDataRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="chartdatarestapi-get-list"></a>

## ChartDataRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  |  _(anulável)_ |
| `certification_details` | string |  |  _(anulável)_ |
| `certified_by` | string |  |  _(anulável)_ |
| `changed_by` | [`ChartDataRestApi.get_list.User`](schemas.md#chartdatarestapi-get-list-user) |  |  |
| `changed_by_name` | object |  |  _(somente leitura)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `changed_on_dttm` | object |  |  _(somente leitura)_ |
| `changed_on_utc` | object |  |  _(somente leitura)_ |
| `created_by` | [`ChartDataRestApi.get_list.User1`](schemas.md#chartdatarestapi-get-list-user1) |  |  |
| `created_by_name` | object |  |  _(somente leitura)_ |
| `created_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `dashboards` | array<[`ChartDataRestApi.get_list.Dashboard`](schemas.md#chartdatarestapi-get-list-dashboard)> |  |  |
| `datasource_id` | integer |  |  _(anulável)_ |
| `datasource_name_text` | object |  |  _(somente leitura)_ |
| `datasource_type` | string |  |  _(anulável)_ |
| `datasource_url` | object |  |  _(somente leitura)_ |
| `description` | string |  |  _(anulável)_ |
| `description_markeddown` | object |  |  _(somente leitura)_ |
| `edit_url` | object |  |  _(somente leitura)_ |
| `editors` | array<[`ChartDataRestApi.get_list.Subject`](schemas.md#chartdatarestapi-get-list-subject)> |  |  |
| `form_data` | object |  |  _(somente leitura)_ |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  |
| `last_saved_at` | string (date-time) |  |  _(anulável)_ |
| `last_saved_by` | [`ChartDataRestApi.get_list.User2`](schemas.md#chartdatarestapi-get-list-user2) |  |  |
| `localized_name` | object |  |  _(somente leitura)_ |
| `params` | string |  |  _(anulável)_ |
| `slice_name` | string |  |  _(anulável)_ |
| `slice_url` | object |  |  _(somente leitura)_ |
| `table` | [`ChartDataRestApi.get_list.SqlaTable`](schemas.md#chartdatarestapi-get-list-sqlatable) |  |  |
| `tags` | array<[`ChartDataRestApi.get_list.Tag`](schemas.md#chartdatarestapi-get-list-tag)> |  |  |
| `thumbnail_url` | object |  |  _(somente leitura)_ |
| `url` | object |  |  _(somente leitura)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<[`ChartDataRestApi.get_list.Subject1`](schemas.md#chartdatarestapi-get-list-subject1)> |  |  |
| `viz_type` | string |  |  _(anulável)_ |

<a id="chartdatarestapi-get-list-dashboard"></a>

## ChartDataRestApi.get_list.Dashboard

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `dashboard_title` | string |  |  _(anulável)_ |
| `id` | integer |  |  |

<a id="chartdatarestapi-get-list-sqlatable"></a>

## ChartDataRestApi.get_list.SqlaTable

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `default_endpoint` | string |  |  _(anulável)_ |
| `table_name` | string | sim |  |

<a id="chartdatarestapi-get-list-subject"></a>

## ChartDataRestApi.get_list.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="chartdatarestapi-get-list-subject1"></a>

## ChartDataRestApi.get_list.Subject1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="chartdatarestapi-get-list-tag"></a>

## ChartDataRestApi.get_list.Tag

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  _(anulável)_ |
| `type` |  (enum: `1`, `2`, `3`, `4`) |  |  |

<a id="chartdatarestapi-get-list-user"></a>

## ChartDataRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="chartdatarestapi-get-list-user1"></a>

## ChartDataRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="chartdatarestapi-get-list-user2"></a>

## ChartDataRestApi.get_list.User2

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="chartdatarestapi-post"></a>

## ChartDataRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. Note this defaults to the datasource/table timeout if undefined. _(anulável)_ |
| `certification_details` | string |  | Details of the certification _(anulável)_ |
| `certified_by` | string |  | Person or group that has certified this chart _(anulável)_ |
| `dashboards` | array<integer> |  |  |
| `datasource_id` | integer | sim | The id of the dataset/datasource this new chart will use. A complete datasource identification needs `datasource_id` and `datasource_type`. |
| `datasource_name` | string |  | The datasource name. _(anulável)_ |
| `datasource_type` | string (enum: `table`, `dataset`, `query`, `saved_query`, `view`, `semantic_view`) | sim | The type of dataset/datasource identified on `datasource_id`. |
| `description` | string |  | A description of the chart propose. _(anulável)_ |
| `editors` | array<oneOf(integer, object)> |  |  |
| `external_url` | string |  |  _(anulável)_ |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `params` | string |  | Parameters are generated dynamically when clicking the save or overwrite button in the explore view. This JSON object for power users who may want to alter specific parameters. _(anulável)_ |
| `query_context` | string |  | The query context represents the queries that need to run in order to generate the data the visualization, and in what format the data should be returned. _(anulável)_ |
| `query_context_generation` | boolean |  | The query context generation represents whether the query_contextis user generated or not so that it does not update user modifiedstate. _(anulável)_ |
| `slice_name` | string | sim | The name of the chart. |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<oneOf(integer, object)> |  |  |
| `viz_type` | string |  | The type of chart visualization used. |

<a id="chartdatarestapi-put"></a>

## ChartDataRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. Note this defaults to the datasource/table timeout if undefined. _(anulável)_ |
| `certification_details` | string |  | Details of the certification _(anulável)_ |
| `certified_by` | string |  | Person or group that has certified this chart _(anulável)_ |
| `dashboards` | array<integer> |  |  |
| `datasource_id` | integer |  | The id of the dataset/datasource this new chart will use. A complete datasource identification needs `datasource_id` and `datasource_type`. _(anulável)_ |
| `datasource_type` | string (enum: `table`, `dataset`, `query`, `saved_query`, `view`, `semantic_view`, `None`) |  | The type of dataset/datasource identified on `datasource_id`. _(anulável)_ |
| `description` | string |  | A description of the chart propose. _(anulável)_ |
| `editors` | array<oneOf(integer, object)> |  |  |
| `external_url` | string |  |  _(anulável)_ |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `normalization_changes` | array<object> |  | Optional advisory Explore hydration transitions used only to remove exact automatic normalization changes from human-readable version history. Invalid metadata is ignored. _(anulável)_ |
| `params` | string |  | Parameters are generated dynamically when clicking the save or overwrite button in the explore view. This JSON object for power users who may want to alter specific parameters. _(anulável)_ |
| `query_context` | string |  | The query context represents the queries that need to run in order to generate the data the visualization, and in what format the data should be returned. _(anulável)_ |
| `query_context_generation` | boolean |  | The query context generation represents whether the query_contextis user generated or not so that it does not update user modifiedstate. _(anulável)_ |
| `slice_name` | string |  | The name of the chart. _(anulável)_ |
| `tags` | array<integer> |  |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<oneOf(integer, object)> |  |  |
| `viz_type` | string |  | The type of chart visualization used. _(anulável)_ |

<a id="chartdatarollingoptionsschema"></a>

## ChartDataRollingOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `center` | boolean |  | Should the label be at the center of the window.Default: `false` |
| `columns` | object | sim | columns on which to perform rolling, mapping source column to target column. For instance, `{'y': 'y'}` will replace the column `y` with the rolling value in `y`, while `{'y': 'y2'}` will add a column `y2` based on rolling values calculated from `y`, leaving the original column `y` unchanged. |
| `min_periods` | integer |  | The minimum amount of periods required for a row to be included in the result set. |
| `rolling_type` | string (enum: `average`, `argmin`, `argmax`, `cumsum`, `cumprod`, `max`, `mean`, `median`, `nansum`, `nanmin`, `nanmax`, `nanmean`, …) | sim | Type of rolling window. Any numpy function will work. |
| `rolling_type_options` | object |  | Optional options to pass to rolling method. Needed for e.g. quantile operation. |
| `win_type` | string (enum: `boxcar`, `triang`, `blackman`, `hamming`, `bartlett`, `parzen`, `bohman`, `blackmanharris`, `nuttall`, `barthann`, `kaiser`, `gaussian`, …) |  | Type of window function. See [SciPy window functions](https://docs.scipy.org/doc/scipy/reference /signal.windows.html#module-scipy.signal.windows) for more details. Some window functions require passing additional parameters to `rolling_type_options`. For instance, to use `gaussian`, the parameter `std` needs to be provided. |
| `window` | integer | sim | Size of the rolling window in days. |

<a id="chartdataselectoptionsschema"></a>

## ChartDataSelectOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `columns` | array<string> |  | Columns which to select from the input data, in the desired order. If columns are renamed, the original column name should be referenced here. |
| `exclude` | array<string> |  | Columns to exclude from selection. |
| `rename` | array<object> |  | columns which to rename, mapping source column to target column. For instance, `{'y': 'y2'}` will rename the column `y` to `y2`. |

<a id="chartdatasortoptionsschema"></a>

## ChartDataSortOptionsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ascending` | object |  | Sort ascending (the default) or descending. A list of booleans may be given to set the direction per entry in `by`. |
| `by` | object |  | Name, or list of names, of the columns to sort by. Ignored when `is_sort_index` is set. |
| `is_sort_index` | boolean |  | Whether to sort by the index rather than by column values. |

<a id="chartdatastopschema"></a>

## ChartDataStopSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `client_id` | string | sim | The `client_id` sent with the chart-data request whose query should be cancelled. Resolved within the requesting user's own in-flight queries only. |

<a id="chartdatatiming"></a>

## ChartDataTiming

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `query` | [`ChartDataQueryTiming`](schemas.md#chartdataquerytiming) | sim |  |
| `version` | integer (enum: `1`) | sim |  |

<a id="chartentityresponseschema"></a>

## ChartEntityResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. Note this defaults to the datasource/table timeout if undefined. |
| `certification_details` | string |  | Details of the certification |
| `certified_by` | string |  | Person or group that has certified this chart |
| `changed_on` | string (date-time) |  | The ISO date that the chart was last changed. |
| `description` | string |  | A description of the chart propose. |
| `description_markeddown` | string |  | Sanitized HTML version of the chart description. |
| `form_data` | object |  | Form data from the Explore controls used to form the chart's data query. |
| `id` | integer |  | The id of the chart. |
| `localized_name` | string |  | The chart name resolved for the viewer's locale (read-only). Falls back to slice_name when no translation applies. _(anulável, somente leitura)_ |
| `slice_name` | string |  | The name of the chart. |
| `slice_url` | string |  | The URL of the chart. |

<a id="chartfavstarresponseresult"></a>

## ChartFavStarResponseResult

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  | The Chart id |
| `value` | boolean |  | The FaveStar value |

<a id="chartgetdatasourceobjectdataresponse"></a>

## ChartGetDatasourceObjectDataResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `datasource_id` | integer |  | The datasource identifier |
| `datasource_type` | integer |  | The datasource type |

<a id="chartgetdatasourceobjectresponse"></a>

## ChartGetDatasourceObjectResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `label` | string |  | The name of the datasource |
| `value` | [`ChartGetDatasourceObjectDataResponse`](schemas.md#chartgetdatasourceobjectdataresponse) |  |  |

<a id="chartgetdatasourceresponseschema"></a>

## ChartGetDatasourceResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer |  | The total number of datasources |
| `result` | [`ChartGetDatasourceObjectResponse`](schemas.md#chartgetdatasourceobjectresponse) |  |  |

<a id="chartgetresponseschema"></a>

## ChartGetResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | string |  |  |
| `certification_details` | string |  |  |
| `certified_by` | string |  |  |
| `changed_on_delta_humanized` | string |  |  |
| `dashboards` | array<[`Dashboard`](schemas.md#dashboard)> |  |  |
| `datasource_id` | integer |  |  |
| `datasource_name_text` | object |  |  _(somente leitura)_ |
| `datasource_type` | string |  |  |
| `datasource_url` | object |  |  _(somente leitura)_ |
| `datasource_uuid` | string (uuid) |  |  |
| `description` | string |  |  |
| `editors` | array<[`SubjectResponse`](schemas.md#subjectresponse)> |  |  |
| `id` | integer |  | The id of the chart. |
| `is_managed_externally` | boolean |  |  |
| `localized_name` | string |  |  _(anulável, somente leitura)_ |
| `params` | string |  |  |
| `query_context` | string |  |  |
| `slice_name` | string |  |  |
| `tags` | array<[`Tag`](schemas.md#tag)> |  |  |
| `thumbnail_url` | string |  |  |
| `url` | string |  |  |
| `uuid` | string (uuid) |  |  |
| `viewers` | array<[`SubjectResponse`](schemas.md#subjectresponse)> |  |  |
| `viz_type` | string |  |  |

<a id="chartrestapi-get"></a>

## ChartRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="chartrestapi-get-list"></a>

## ChartRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  |  _(anulável)_ |
| `certification_details` | string |  |  _(anulável)_ |
| `certified_by` | string |  |  _(anulável)_ |
| `changed_by` | [`ChartRestApi.get_list.User`](schemas.md#chartrestapi-get-list-user) |  |  |
| `changed_by_name` | object |  |  _(somente leitura)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `changed_on_dttm` | object |  |  _(somente leitura)_ |
| `changed_on_utc` | object |  |  _(somente leitura)_ |
| `created_by` | [`ChartRestApi.get_list.User1`](schemas.md#chartrestapi-get-list-user1) |  |  |
| `created_by_name` | object |  |  _(somente leitura)_ |
| `created_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `dashboards` | array<[`ChartRestApi.get_list.Dashboard`](schemas.md#chartrestapi-get-list-dashboard)> |  |  |
| `datasource_id` | integer |  |  _(anulável)_ |
| `datasource_name_text` | object |  |  _(somente leitura)_ |
| `datasource_type` | string |  |  _(anulável)_ |
| `datasource_url` | object |  |  _(somente leitura)_ |
| `description` | string |  |  _(anulável)_ |
| `description_markeddown` | object |  |  _(somente leitura)_ |
| `edit_url` | object |  |  _(somente leitura)_ |
| `editors` | array<[`ChartRestApi.get_list.Subject`](schemas.md#chartrestapi-get-list-subject)> |  |  |
| `form_data` | object |  |  _(somente leitura)_ |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  |
| `last_saved_at` | string (date-time) |  |  _(anulável)_ |
| `last_saved_by` | [`ChartRestApi.get_list.User2`](schemas.md#chartrestapi-get-list-user2) |  |  |
| `localized_name` | object |  |  _(somente leitura)_ |
| `params` | string |  |  _(anulável)_ |
| `slice_name` | string |  |  _(anulável)_ |
| `slice_url` | object |  |  _(somente leitura)_ |
| `table` | [`ChartRestApi.get_list.SqlaTable`](schemas.md#chartrestapi-get-list-sqlatable) |  |  |
| `tags` | array<[`ChartRestApi.get_list.Tag`](schemas.md#chartrestapi-get-list-tag)> |  |  |
| `thumbnail_url` | object |  |  _(somente leitura)_ |
| `url` | object |  |  _(somente leitura)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<[`ChartRestApi.get_list.Subject1`](schemas.md#chartrestapi-get-list-subject1)> |  |  |
| `viz_type` | string |  |  _(anulável)_ |

<a id="chartrestapi-get-list-dashboard"></a>

## ChartRestApi.get_list.Dashboard

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `dashboard_title` | string |  |  _(anulável)_ |
| `id` | integer |  |  |

<a id="chartrestapi-get-list-sqlatable"></a>

## ChartRestApi.get_list.SqlaTable

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `default_endpoint` | string |  |  _(anulável)_ |
| `table_name` | string | sim |  |

<a id="chartrestapi-get-list-subject"></a>

## ChartRestApi.get_list.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="chartrestapi-get-list-subject1"></a>

## ChartRestApi.get_list.Subject1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="chartrestapi-get-list-tag"></a>

## ChartRestApi.get_list.Tag

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  _(anulável)_ |
| `type` |  (enum: `1`, `2`, `3`, `4`) |  |  |

<a id="chartrestapi-get-list-user"></a>

## ChartRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="chartrestapi-get-list-user1"></a>

## ChartRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="chartrestapi-get-list-user2"></a>

## ChartRestApi.get_list.User2

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="chartrestapi-post"></a>

## ChartRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. Note this defaults to the datasource/table timeout if undefined. _(anulável)_ |
| `certification_details` | string |  | Details of the certification _(anulável)_ |
| `certified_by` | string |  | Person or group that has certified this chart _(anulável)_ |
| `dashboards` | array<integer> |  |  |
| `datasource_id` | integer | sim | The id of the dataset/datasource this new chart will use. A complete datasource identification needs `datasource_id` and `datasource_type`. |
| `datasource_name` | string |  | The datasource name. _(anulável)_ |
| `datasource_type` | string (enum: `table`, `dataset`, `query`, `saved_query`, `view`, `semantic_view`) | sim | The type of dataset/datasource identified on `datasource_id`. |
| `description` | string |  | A description of the chart propose. _(anulável)_ |
| `editors` | array<oneOf(integer, object)> |  |  |
| `external_url` | string |  |  _(anulável)_ |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `params` | string |  | Parameters are generated dynamically when clicking the save or overwrite button in the explore view. This JSON object for power users who may want to alter specific parameters. _(anulável)_ |
| `query_context` | string |  | The query context represents the queries that need to run in order to generate the data the visualization, and in what format the data should be returned. _(anulável)_ |
| `query_context_generation` | boolean |  | The query context generation represents whether the query_contextis user generated or not so that it does not update user modifiedstate. _(anulável)_ |
| `slice_name` | string | sim | The name of the chart. |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<oneOf(integer, object)> |  |  |
| `viz_type` | string |  | The type of chart visualization used. |

<a id="chartrestapi-put"></a>

## ChartRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. Note this defaults to the datasource/table timeout if undefined. _(anulável)_ |
| `certification_details` | string |  | Details of the certification _(anulável)_ |
| `certified_by` | string |  | Person or group that has certified this chart _(anulável)_ |
| `dashboards` | array<integer> |  |  |
| `datasource_id` | integer |  | The id of the dataset/datasource this new chart will use. A complete datasource identification needs `datasource_id` and `datasource_type`. _(anulável)_ |
| `datasource_type` | string (enum: `table`, `dataset`, `query`, `saved_query`, `view`, `semantic_view`, `None`) |  | The type of dataset/datasource identified on `datasource_id`. _(anulável)_ |
| `description` | string |  | A description of the chart propose. _(anulável)_ |
| `editors` | array<oneOf(integer, object)> |  |  |
| `external_url` | string |  |  _(anulável)_ |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `normalization_changes` | array<object> |  | Optional advisory Explore hydration transitions used only to remove exact automatic normalization changes from human-readable version history. Invalid metadata is ignored. _(anulável)_ |
| `params` | string |  | Parameters are generated dynamically when clicking the save or overwrite button in the explore view. This JSON object for power users who may want to alter specific parameters. _(anulável)_ |
| `query_context` | string |  | The query context represents the queries that need to run in order to generate the data the visualization, and in what format the data should be returned. _(anulável)_ |
| `query_context_generation` | boolean |  | The query context generation represents whether the query_contextis user generated or not so that it does not update user modifiedstate. _(anulável)_ |
| `slice_name` | string |  | The name of the chart. _(anulável)_ |
| `tags` | array<integer> |  |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<oneOf(integer, object)> |  |  |
| `viz_type` | string |  | The type of chart visualization used. _(anulável)_ |

<a id="csstemplaterestapi-get"></a>

## CssTemplateRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`CssTemplateRestApi.get.User`](schemas.md#csstemplaterestapi-get-user) |  |  |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`CssTemplateRestApi.get.User1`](schemas.md#csstemplaterestapi-get-user1) |  |  |
| `css` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `template_name` | string |  |  _(anulável)_ |

<a id="csstemplaterestapi-get-user"></a>

## CssTemplateRestApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="csstemplaterestapi-get-user1"></a>

## CssTemplateRestApi.get.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="csstemplaterestapi-get-list"></a>

## CssTemplateRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`CssTemplateRestApi.get_list.User`](schemas.md#csstemplaterestapi-get-list-user) |  |  |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`CssTemplateRestApi.get_list.User1`](schemas.md#csstemplaterestapi-get-list-user1) |  |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `css` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `template_name` | string |  |  _(anulável)_ |

<a id="csstemplaterestapi-get-list-user"></a>

## CssTemplateRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="csstemplaterestapi-get-list-user1"></a>

## CssTemplateRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="csstemplaterestapi-post"></a>

## CssTemplateRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `css` | string |  |  _(anulável)_ |
| `template_name` | string |  |  _(anulável)_ |

<a id="csstemplaterestapi-put"></a>

## CssTemplateRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `css` | string |  |  _(anulável)_ |
| `template_name` | string |  |  _(anulável)_ |

<a id="currentuserputschema"></a>

## CurrentUserPutSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `current_password` | string |  | The current user's existing password; required when the account has one |
| `first_name` | string |  | The current user's first name |
| `last_name` | string |  | The current user's last name |
| `password` | string |  | The current user's new password; requires current_password when the account already has one |

<a id="dashboard"></a>

## Dashboard

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `dashboard_title` | string |  |  |
| `id` | integer |  |  |
| `json_metadata` | string |  |  |

<a id="dashboardcachescreenshotresponseschema"></a>

## DashboardCacheScreenshotResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_key` | string |  | The cache key |
| `dashboard_url` | string |  | The url to render the dashboard |
| `image_url` | string |  | The url to fetch the screenshot |
| `task_status` | string |  | The status of the async screenshot |
| `task_timeout_seconds` | integer |  | The client wait budget for the Pending and Computing task states |
| `task_updated_at` | string |  | The timestamp of the last change in status |

<a id="dashboardchartcustomizationsconfigupdateschema"></a>

## DashboardChartCustomizationsConfigUpdateSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `deleted` | array<string> |  |  |
| `modified` | array<object> |  |  |
| `reordered` | array<string> |  |  |

<a id="dashboardcolorsconfigupdateschema"></a>

## DashboardColorsConfigUpdateSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `color_namespace` | string |  |  _(anulável)_ |
| `color_scheme` | string |  |  _(anulável)_ |
| `color_scheme_domain` | array<string> |  |  |
| `label_colors` | object |  |  |
| `map_label_colors` | object |  |  |
| `shared_label_colors` | array<string> |  |  |

<a id="dashboardcopyschema"></a>

## DashboardCopySchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `css` | string |  | Override CSS for the dashboard. |
| `dashboard_title` | string |  | A title for the dashboard. _(anulável)_ |
| `duplicate_slices` | boolean |  | Whether or not to also copy all charts on the dashboard |
| `json_metadata` | string | sim | This JSON object is generated dynamically when clicking the save or overwrite button in the dashboard view. It is exposed here for reference and for power users who may want to alter  specific parameters. |
| `replace_metadata` | boolean |  | Use json_metadata as the complete copy settings instead of merging with the source dashboard's settings. Defaults to false. Chart-specific settings are pruned and remapped in both modes. _(padrão: `false`)_ |

<a id="dashboarddatasetschema"></a>

## DashboardDatasetSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `always_filter_main_dttm` | boolean |  |  |
| `cache_timeout` | integer |  |  |
| `chart_display_labels` | object |  | Display labels keyed by member chart ID, then by the raw column or metric ID that chart uses. Only charts the caller can access and labels configured for their saved dimensions and metrics are included; omitted for semantic views, when there are none, or when the caller has datasource access and already receives verbose_map. |
| `column_formats` | object |  |  |
| `column_names` | array<string> |  |  |
| `column_types` | array<integer> |  |  |
| `columns` | array<object> |  |  |
| `currency_code_column` | string |  |  |
| `database` | [`Database`](schemas.md#database) |  |  |
| `datasource_name` | string |  |  |
| `default_endpoint` | string |  |  |
| `edit_url` | string |  |  |
| `editors` | array<[`SubjectResponse`](schemas.md#subjectresponse)> |  |  |
| `fetch_values_predicate` | string |  |  |
| `filter_select` | boolean |  |  |
| `filter_select_enabled` | boolean |  |  |
| `granularity_sqla` | array<array<string>> |  |  |
| `health_check_message` | string |  |  |
| `id` | integer |  |  |
| `is_sqllab_view` | boolean |  |  |
| `main_dttm_col` | string |  |  |
| `metadata_error` | string |  | Validation error for this dataset only. |
| `metrics` | array<object> |  |  |
| `name` | string |  |  |
| `normalize_columns` | boolean |  |  |
| `offset` | integer |  |  |
| `order_by_choices` | array<array<string>> |  |  |
| `params` | string |  |  |
| `parent` | object |  |  |
| `partition_column` | string |  |  _(anulável)_ |
| `partition_filter_mapping` | object |  |  _(anulável)_ |
| `partition_mapped_column` | string |  |  _(anulável)_ |
| `perm` | string |  |  |
| `schema` | string |  |  |
| `select_star` | string |  |  |
| `semantic_view_features` | array<string> |  |  |
| `sql` | string |  |  |
| `supports_drill_to_detail` | boolean |  |  |
| `supports_samples` | boolean |  |  |
| `table_name` | string |  |  |
| `template_params` | string |  |  |
| `time_grain_sqla` | array<array<string>> |  |  |
| `type` | string |  |  |
| `uid` | string |  |  |
| `verbose_map` | object |  |  |

<a id="dashboardexportxlsxpostschema"></a>

## DashboardExportXlsxPostSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active_data_mask` | object |  | Live dashboard filter state keyed by native filter id, each carrying an extraFormData object. |
| `mode` | string (enum: `data`, `images`) |  | Export mode: 'data' streams each chart's tabular result (default); 'images' embeds non-table charts as rendered images and keeps table charts tabular. _(padrão: `"data"`)_ |

<a id="dashboardexportxlsxresponseschema"></a>

## DashboardExportXlsxResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `job_id` | string |  | Correlation id for the async export task |

<a id="dashboardfilterinfo"></a>

## DashboardFilterInfo

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `column` | string |  | Target column name for the filter _(anulável)_ |
| `id` | string | sim | The native filter ID |
| `name` | string | sim | The native filter name |
| `status` | string | sim | Filter status: 'applied' (default value was included in the query), 'not_applied' (filter had no default value and was omitted, matching dashboard initial-load behavior), or 'not_applied_uses_default_to_first_item_prequery' (filter uses defaultToFirstItem which requires a pre-query to resolve and cannot be applied server-side) |

<a id="dashboardfiltersresponseschema"></a>

## DashboardFiltersResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `filters` | array<[`DashboardFilterInfo`](schemas.md#dashboardfilterinfo)> |  | Metadata about each in-scope dashboard native filter and whether its default value was applied to the query |

<a id="dashboardgetresponseschema"></a>

## DashboardGetResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `certification_details` | string |  | Details of the certification |
| `certified_by` | string |  | Person or group that has certified this dashboard |
| `changed_by` | [`User`](schemas.md#user) |  |  |
| `changed_by_name` | string |  |  |
| `changed_on` | string (date-time) |  |  |
| `changed_on_delta_humanized` | string |  |  |
| `charts` | array<string> |  |  |
| `created_by` | [`User`](schemas.md#user) |  |  |
| `created_on_delta_humanized` | string |  |  |
| `css` | string |  | Override CSS for the dashboard. |
| `custom_tags` | array<[`Tag1`](schemas.md#tag1)> |  |  |
| `dashboard_title` | string |  | A title for the dashboard. |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<[`SubjectResponse`](schemas.md#subjectresponse)> |  |  |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `json_metadata` | string |  | This JSON object is generated dynamically when clicking the save or overwrite button in the dashboard view. It is exposed here for reference and for power users who may want to alter  specific parameters. |
| `localized_title` | string |  | The dashboard title resolved for the viewer's locale (read-only). Falls back to dashboard_title when no translation applies. _(anulável, somente leitura)_ |
| `position_json` | string |  | This json object describes the positioning of the widgets in the dashboard. It is dynamically generated when adjusting the widgets size and positions by using drag & drop in the dashboard view |
| `published` | boolean |  |  |
| `slug` | string |  |  |
| `tags` | array<[`Tag1`](schemas.md#tag1)> |  |  |
| `theme` | allOf([`Theme`](schemas.md#theme)) |  |  _(anulável)_ |
| `thumbnail_url` | string |  |  _(anulável)_ |
| `url` | string |  |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<[`SubjectResponse`](schemas.md#subjectresponse)> |  |  |

<a id="dashboardnativefiltersconfigupdateschema"></a>

## DashboardNativeFiltersConfigUpdateSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `deleted` | array<string> |  |  |
| `modified` | array<object> |  |  |
| `reordered` | array<string> |  |  |

<a id="dashboardpermalinkstateschema"></a>

## DashboardPermalinkStateSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `activeTabs` | array<string> |  | Current active dashboard tabs _(anulável)_ |
| `anchor` | string |  | Optional anchor link added to url hash _(anulável)_ |
| `chartStates` | object |  | Chart-level state for stateful tables (column order, sorting, filtering) _(anulável)_ |
| `dataMask` | object |  | Data mask used for native filter state _(anulável)_ |
| `urlParams` | array<object> |  | URL Parameters _(anulável)_ |

<a id="dashboardrestapi-get"></a>

## DashboardRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="dashboardrestapi-get-list"></a>

## DashboardRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `certification_details` | string |  |  _(anulável)_ |
| `certified_by` | string |  |  _(anulável)_ |
| `changed_by` | [`DashboardRestApi.get_list.User`](schemas.md#dashboardrestapi-get-list-user) |  |  |
| `changed_by_name` | object |  |  _(somente leitura)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `changed_on_utc` | object |  |  _(somente leitura)_ |
| `created_by` | [`DashboardRestApi.get_list.User1`](schemas.md#dashboardrestapi-get-list-user1) |  |  |
| `created_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `dashboard_title` | string |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<[`DashboardRestApi.get_list.Subject`](schemas.md#dashboardrestapi-get-list-subject)> |  |  |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  |
| `localized_title` | object |  |  _(somente leitura)_ |
| `published` | boolean |  |  _(anulável)_ |
| `slug` | string |  |  _(anulável)_ |
| `status` | object |  |  _(somente leitura)_ |
| `tags` | array<[`DashboardRestApi.get_list.Tag`](schemas.md#dashboardrestapi-get-list-tag)> |  |  |
| `url` | object |  |  _(somente leitura)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<[`DashboardRestApi.get_list.Subject1`](schemas.md#dashboardrestapi-get-list-subject1)> |  |  |

<a id="dashboardrestapi-get-list-subject"></a>

## DashboardRestApi.get_list.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="dashboardrestapi-get-list-subject1"></a>

## DashboardRestApi.get_list.Subject1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="dashboardrestapi-get-list-tag"></a>

## DashboardRestApi.get_list.Tag

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  _(anulável)_ |
| `type` |  (enum: `1`, `2`, `3`, `4`) |  |  |

<a id="dashboardrestapi-get-list-user"></a>

## DashboardRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="dashboardrestapi-get-list-user1"></a>

## DashboardRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="dashboardrestapi-post"></a>

## DashboardRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `certification_details` | string |  | Details of the certification _(anulável)_ |
| `certified_by` | string |  | Person or group that has certified this dashboard _(anulável)_ |
| `css` | string |  | Override CSS for the dashboard. |
| `dashboard_title` | string |  | A title for the dashboard. _(anulável)_ |
| `description` | string |  | A description for the dashboard. _(anulável)_ |
| `editors` | array<oneOf(integer, object)> |  |  |
| `external_url` | string |  |  _(anulável)_ |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `json_metadata` | string |  | This JSON object is generated dynamically when clicking the save or overwrite button in the dashboard view. It is exposed here for reference and for power users who may want to alter  specific parameters. |
| `position_json` | string |  | This json object describes the positioning of the widgets in the dashboard. It is dynamically generated when adjusting the widgets size and positions by using drag & drop in the dashboard view |
| `published` | boolean |  | Determines whether or not this dashboard is visible in the list of all dashboards. |
| `slug` | string |  | Unique identifying part for the web address of the dashboard. _(anulável)_ |
| `theme_id` | integer |  | Theme ID for the dashboard _(anulável)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<oneOf(integer, object)> |  |  |

<a id="dashboardrestapi-put"></a>

## DashboardRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `certification_details` | string |  | Details of the certification _(anulável)_ |
| `certified_by` | string |  | Person or group that has certified this dashboard _(anulável)_ |
| `css` | string |  | Override CSS for the dashboard. _(anulável)_ |
| `dashboard_title` | string |  | A title for the dashboard. _(anulável)_ |
| `description` | string |  | A description for the dashboard. _(anulável)_ |
| `editors` | array<oneOf(integer, object)> |  |  |
| `external_url` | string |  |  _(anulável)_ |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `json_metadata` | string |  | This JSON object is generated dynamically when clicking the save or overwrite button in the dashboard view. It is exposed here for reference and for power users who may want to alter  specific parameters. _(anulável)_ |
| `position_json` | string |  | This json object describes the positioning of the widgets in the dashboard. It is dynamically generated when adjusting the widgets size and positions by using drag & drop in the dashboard view _(anulável)_ |
| `published` | boolean |  | Determines whether or not this dashboard is visible in the list of all dashboards. _(anulável)_ |
| `slug` | string |  | Unique identifying part for the web address of the dashboard. _(anulável)_ |
| `tags` | array<integer> |  |  |
| `theme_id` | integer |  | Theme ID for the dashboard _(anulável)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<oneOf(integer, object)> |  |  |

<a id="dashboardscreenshotpostschema"></a>

## DashboardScreenshotPostSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `activeTabs` | array<string> |  | A list representing active tabs. |
| `anchor` | string |  | A string representing the anchor. |
| `dataMask` | object |  | An object representing the data mask. |
| `urlParams` | array<object> |  | A list of tuples, each containing two strings. |

<a id="database"></a>

## Database

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `allow_multi_catalog` | boolean |  |  |
| `allows_cost_estimate` | boolean |  |  |
| `allows_subquery` | boolean |  |  |
| `allows_virtual_table_explore` | boolean |  |  |
| `backend` | string |  |  |
| `disable_data_preview` | boolean |  |  |
| `disable_drill_to_detail` | boolean |  |  |
| `explore_database_id` | integer |  |  |
| `id` | integer |  |  |
| `name` | string |  |  |

<a id="database1"></a>

## Database1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `database_name` | string |  |  |

<a id="database-catalogs-query-schema"></a>

## database_catalogs_query_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `force` | boolean |  |  |

<a id="database-schemas-query-schema"></a>

## database_schemas_query_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | string |  |  |
| `force` | boolean |  |  |
| `upload_allowed` | boolean |  |  |

<a id="database-tables-query-schema"></a>

## database_tables_query_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog_name` | string |  |  |
| `force` | boolean |  |  |
| `schema_name` | string | sim |  |

<a id="databaseconnectionschema"></a>

## DatabaseConnectionSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `allow_ctas` | boolean |  | Allow CREATE TABLE AS option in SQL Lab |
| `allow_cvas` | boolean |  | Allow CREATE VIEW AS option in SQL Lab |
| `allow_dml` | boolean |  | Allow users to run non-SELECT statements (UPDATE, DELETE, CREATE, ...) in SQL Lab |
| `allow_file_upload` | boolean |  | Allow to upload CSV file data into this databaseIf selected, please set the schemas allowed for csv upload in Extra. |
| `allow_run_async` | boolean |  | Operate the database in asynchronous mode, meaning that the queries are executed on remote workers as opposed to on the web server itself. This assumes that you have a Celery worker setup as well as a results backend. Refer to the installation docs for more information. |
| `backend` | string |  | SQLAlchemy engine to use _(anulável)_ |
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for charts of this database. A timeout of 0 indicates that the cache never expires, and -1 bypasses the cache. Note this defaults to the global timeout if undefined. _(anulável)_ |
| `configuration_method` | string |  | Configuration_method is used on the frontend to inform the backend whether to explode parameters or to provide only a sqlalchemy_uri. |
| `database_name` | string |  | A database name to identify this connection. _(anulável)_ |
| `driver` | string |  | SQLAlchemy driver to use _(anulável)_ |
| `engine_information` | [`EngineInformation`](schemas.md#engineinformation) |  |  |
| `expose_in_sqllab` | boolean |  | Expose this database to SQLLab |
| `extra` | string |  | <p>JSON string containing extra configuration elements.<br>1. The <code>engine_params</code> object gets unpacked into the <a href="https://docs.sqlalchemy.org/en/latest/core/engines.html#sqlalchemy.create_engine" rel="noopener noreferrer">sqlalchemy.create_engine</a> call, while the <code>metadata_params</code> gets unpacked into the <a href="https://docs.sqlalchemy.org/en/rel_1_0/core/metadata.html#sqlalchemy.schema.MetaData" rel="noopener noreferrer">sqlalchemy.MetaData</a> call.<br>2. The <code>metadata_cache_timeout</code> is a cache timeout setting in seconds for metadata fetch of this database. Specify it as <strong>"metadata_cache_timeout": {"schema_cache_timeout": 600, "table_cache_timeout": 600}</strong>. If unset, cache will not be enabled for the functionality. A timeout of 0 indicates that the cache never expires.<br>3. The <code>schemas_allowed_for_file_upload</code> is a comma separated list of schemas that CSVs are allowed to upload to. Specify it as <strong>"schemas_allowed_for_file_upload": ["public", "csv_upload"]</strong>. If database flavor does not support schema or any schema is allowed to be accessed, just leave the list empty<br>4. The <code>version</code> field is a string specifying the this db's version. This should be used with Presto DBs so that the syntax is correct<br>5. The <code>allows_virtual_table_explore</code> field is a boolean specifying whether or not the Explore button in SQL Lab results is shown.<br>6. The <code>disable_data_preview</code> field is a boolean specifying whether or not data preview queries will be run when fetching table metadata in SQL Lab.<br>7. The <code>disable_drill_to_detail</code> field is a boolean specifying whether or not drill to detail is disabled for the database.<br>8. The <code>allow_multi_catalog</code> indicates if the database allows changing the default catalog when running queries and creating datasets.<br>9. The <code>disable_sampling_read_limit_override</code> field is a boolean specifying whether system-generated sampling queries (filter values, samples/preview, datetime format detection) that an engine rejects with a read-limit error should fail outright instead of being retried once with the engine's bounded-read override. Only affects engines that implement such an override.</p> |
| `force_ctas_schema` | string |  | When allowing CREATE TABLE AS option in SQL Lab, this option forces the table to be created in this schema _(anulável)_ |
| `id` | integer |  | Database ID (for updates) |
| `impersonate_user` | boolean |  | If Presto, all the queries in SQL Lab are going to be executed as the currently logged on user who must have permission to run them.<br/>If Hive and hive.server2.enable.doAs is enabled, will run the queries as service account, but impersonate the currently logged on user via hive.server2.proxy.user property. |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `masked_encrypted_extra` | string |  | <p>JSON string containing additional connection configuration.<br>This is used to provide connection information for systems like Hive, Presto, and BigQuery, which do not conform to the username:password syntax normally used by SQLAlchemy.</p> _(anulável)_ |
| `parameters` | object |  | DB-specific parameters for configuration |
| `parameters_schema` | object |  | JSONSchema for configuring the database by parameters instead of SQLAlchemy URI |
| `server_cert` | string |  | <p>Optional CA_BUNDLE contents to validate HTTPS requests. Only available on certain database engines.</p> _(anulável)_ |
| `sqlalchemy_uri` | string |  | <p>Refer to the <a href="https://docs.sqlalchemy.org/en/rel_1_2/core/engines.html#database-urls" rel="noopener noreferrer">SqlAlchemy docs</a> for more information on how to structure your URI.</p> |
| `ssh_tunnel` | allOf([`DatabaseSSHTunnel`](schemas.md#databasesshtunnel)) |  |  _(anulável)_ |
| `uuid` | string |  |  |

<a id="databasefunctionnamesresponse"></a>

## DatabaseFunctionNamesResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `function_names` | array<string> |  |  |

<a id="databaseoauth2tokensdeleteschema"></a>

## DatabaseOAuth2TokensDeleteSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `token_ids` | array<integer> | sim |  |

<a id="databaseoauth2tokensrestapi-get"></a>

## DatabaseOAuth2TokensRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="databaseoauth2tokensrestapi-get-list"></a>

## DatabaseOAuth2TokensRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `access_token_expiration` | string (date-time) |  |  _(anulável)_ |
| `id` | integer |  |  |
| `user` | [`DatabaseOAuth2TokensRestApi.get_list.User`](schemas.md#databaseoauth2tokensrestapi-get-list-user) | sim |  |

<a id="databaseoauth2tokensrestapi-get-list-user"></a>

## DatabaseOAuth2TokensRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `email` | string | sim |  |
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |
| `username` | string | sim |  |

<a id="databaseoauth2tokensrestapi-post"></a>

## DatabaseOAuth2TokensRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="databaseoauth2tokensrestapi-put"></a>

## DatabaseOAuth2TokensRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="databaserelatedchart"></a>

## DatabaseRelatedChart

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `slice_name` | string |  |  |
| `viz_type` | string |  |  |

<a id="databaserelatedcharts"></a>

## DatabaseRelatedCharts

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer |  | Chart count |
| `result` | array<[`DatabaseRelatedChart`](schemas.md#databaserelatedchart)> |  | A list of dashboards |

<a id="databaserelateddashboard"></a>

## DatabaseRelatedDashboard

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `json_metadata` | object |  |  |
| `slug` | string |  |  |
| `title` | string |  |  |

<a id="databaserelateddashboards"></a>

## DatabaseRelatedDashboards

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer |  | Dashboard count |
| `result` | array<[`DatabaseRelatedDashboard`](schemas.md#databaserelateddashboard)> |  | A list of dashboards |

<a id="databaserelateddataset"></a>

## DatabaseRelatedDataset

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `schema` | string |  |  |
| `table_name` | string |  |  |

<a id="databaserelateddatasets"></a>

## DatabaseRelatedDatasets

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer |  | Dataset count |
| `result` | array<[`DatabaseRelatedDataset`](schemas.md#databaserelateddataset)> |  | A list of datasets |

<a id="databaserelatedobjectsresponse"></a>

## DatabaseRelatedObjectsResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `charts` | [`DatabaseRelatedCharts`](schemas.md#databaserelatedcharts) |  |  |
| `dashboards` | [`DatabaseRelatedDashboards`](schemas.md#databaserelateddashboards) |  |  |
| `datasets` | [`DatabaseRelatedDatasets`](schemas.md#databaserelateddatasets) |  |  |

<a id="databaserestapi-get"></a>

## DatabaseRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `allow_ctas` | boolean |  |  _(anulável)_ |
| `allow_cvas` | boolean |  |  _(anulável)_ |
| `allow_dml` | boolean |  |  _(anulável)_ |
| `allow_file_upload` | boolean |  |  _(anulável)_ |
| `allow_run_async` | boolean |  |  _(anulável)_ |
| `backend` | object |  |  _(somente leitura)_ |
| `cache_timeout` | integer |  |  _(anulável)_ |
| `configuration_method` | string |  |  _(anulável)_ |
| `database_name` | string | sim |  |
| `driver` | object |  |  _(somente leitura)_ |
| `engine_information` | object |  |  _(somente leitura)_ |
| `expose_in_sqllab` | boolean |  |  _(anulável)_ |
| `force_ctas_schema` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `impersonate_user` | boolean |  |  _(anulável)_ |
| `is_managed_externally` | boolean |  |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="databaserestapi-get-list"></a>

## DatabaseRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `allow_ctas` | boolean |  |  _(anulável)_ |
| `allow_cvas` | boolean |  |  _(anulável)_ |
| `allow_dml` | boolean |  |  _(anulável)_ |
| `allow_file_upload` | boolean |  |  _(anulável)_ |
| `allow_multi_catalog` | object |  |  _(somente leitura)_ |
| `allow_run_async` | boolean |  |  _(anulável)_ |
| `allows_cost_estimate` | object |  |  _(somente leitura)_ |
| `allows_subquery` | object |  |  _(somente leitura)_ |
| `allows_virtual_table_explore` | object |  |  _(somente leitura)_ |
| `backend` | object |  |  _(somente leitura)_ |
| `changed_by` | [`DatabaseRestApi.get_list.User`](schemas.md#databaserestapi-get-list-user) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `configuration_method` | string |  |  _(anulável)_ |
| `created_by` | [`DatabaseRestApi.get_list.User1`](schemas.md#databaserestapi-get-list-user1) |  |  |
| `database_name` | string | sim |  |
| `disable_data_preview` | object |  |  _(somente leitura)_ |
| `disable_drill_to_detail` | object |  |  _(somente leitura)_ |
| `engine_information` | object |  |  _(somente leitura)_ |
| `explore_database_id` | object |  |  _(somente leitura)_ |
| `expose_in_sqllab` | boolean |  |  _(anulável)_ |
| `extra` | string |  |  _(anulável)_ |
| `force_ctas_schema` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="databaserestapi-get-list-user"></a>

## DatabaseRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="databaserestapi-get-list-user1"></a>

## DatabaseRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="databaserestapi-post"></a>

## DatabaseRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `allow_ctas` | boolean |  | Allow CREATE TABLE AS option in SQL Lab |
| `allow_cvas` | boolean |  | Allow CREATE VIEW AS option in SQL Lab |
| `allow_dml` | boolean |  | Allow users to run non-SELECT statements (UPDATE, DELETE, CREATE, ...) in SQL Lab |
| `allow_file_upload` | boolean |  | Allow to upload CSV file data into this databaseIf selected, please set the schemas allowed for csv upload in Extra. |
| `allow_run_async` | boolean |  | Operate the database in asynchronous mode, meaning that the queries are executed on remote workers as opposed to on the web server itself. This assumes that you have a Celery worker setup as well as a results backend. Refer to the installation docs for more information. |
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for charts of this database. A timeout of 0 indicates that the cache never expires, and -1 bypasses the cache. Note this defaults to the global timeout if undefined. _(anulável)_ |
| `configuration_method` |  (enum: `sqlalchemy_form`, `dynamic_form`) |  | Configuration_method is used on the frontend to inform the backend whether to explode parameters or to provide only a sqlalchemy_uri. _(padrão: `"sqlalchemy_form"`)_ |
| `database_name` | string | sim | A database name to identify this connection. |
| `driver` | string |  | SQLAlchemy driver to use _(anulável)_ |
| `engine` | string |  | SQLAlchemy engine to use _(anulável)_ |
| `expose_in_sqllab` | boolean |  | Expose this database to SQLLab |
| `external_url` | string |  |  _(anulável)_ |
| `extra` | string |  | <p>JSON string containing extra configuration elements.<br>1. The <code>engine_params</code> object gets unpacked into the <a href="https://docs.sqlalchemy.org/en/latest/core/engines.html#sqlalchemy.create_engine" rel="noopener noreferrer">sqlalchemy.create_engine</a> call, while the <code>metadata_params</code> gets unpacked into the <a href="https://docs.sqlalchemy.org/en/rel_1_0/core/metadata.html#sqlalchemy.schema.MetaData" rel="noopener noreferrer">sqlalchemy.MetaData</a> call.<br>2. The <code>metadata_cache_timeout</code> is a cache timeout setting in seconds for metadata fetch of this database. Specify it as <strong>"metadata_cache_timeout": {"schema_cache_timeout": 600, "table_cache_timeout": 600}</strong>. If unset, cache will not be enabled for the functionality. A timeout of 0 indicates that the cache never expires.<br>3. The <code>schemas_allowed_for_file_upload</code> is a comma separated list of schemas that CSVs are allowed to upload to. Specify it as <strong>"schemas_allowed_for_file_upload": ["public", "csv_upload"]</strong>. If database flavor does not support schema or any schema is allowed to be accessed, just leave the list empty<br>4. The <code>version</code> field is a string specifying the this db's version. This should be used with Presto DBs so that the syntax is correct<br>5. The <code>allows_virtual_table_explore</code> field is a boolean specifying whether or not the Explore button in SQL Lab results is shown.<br>6. The <code>disable_data_preview</code> field is a boolean specifying whether or not data preview queries will be run when fetching table metadata in SQL Lab.<br>7. The <code>disable_drill_to_detail</code> field is a boolean specifying whether or not drill to detail is disabled for the database.<br>8. The <code>allow_multi_catalog</code> indicates if the database allows changing the default catalog when running queries and creating datasets.<br>9. The <code>disable_sampling_read_limit_override</code> field is a boolean specifying whether system-generated sampling queries (filter values, samples/preview, datetime format detection) that an engine rejects with a read-limit error should fail outright instead of being retried once with the engine's bounded-read override. Only affects engines that implement such an override.</p> |
| `force_ctas_schema` | string |  | When allowing CREATE TABLE AS option in SQL Lab, this option forces the table to be created in this schema _(anulável)_ |
| `impersonate_user` | boolean |  | If Presto, all the queries in SQL Lab are going to be executed as the currently logged on user who must have permission to run them.<br/>If Hive and hive.server2.enable.doAs is enabled, will run the queries as service account, but impersonate the currently logged on user via hive.server2.proxy.user property. |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `masked_encrypted_extra` | string |  | <p>JSON string containing additional connection configuration.<br>This is used to provide connection information for systems like Hive, Presto, and BigQuery, which do not conform to the username:password syntax normally used by SQLAlchemy.</p> _(anulável)_ |
| `parameters` | object |  | DB-specific parameters for configuration |
| `server_cert` | string |  | <p>Optional CA_BUNDLE contents to validate HTTPS requests. Only available on certain database engines.</p> _(anulável)_ |
| `sqlalchemy_uri` | string |  | <p>Refer to the <a href="https://docs.sqlalchemy.org/en/rel_1_2/core/engines.html#database-urls" rel="noopener noreferrer">SqlAlchemy docs</a> for more information on how to structure your URI.</p> |
| `ssh_tunnel` | allOf([`DatabaseSSHTunnel`](schemas.md#databasesshtunnel)) |  |  _(anulável)_ |
| `uuid` | string |  |  |

<a id="databaserestapi-put"></a>

## DatabaseRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `allow_ctas` | boolean |  | Allow CREATE TABLE AS option in SQL Lab |
| `allow_cvas` | boolean |  | Allow CREATE VIEW AS option in SQL Lab |
| `allow_dml` | boolean |  | Allow users to run non-SELECT statements (UPDATE, DELETE, CREATE, ...) in SQL Lab |
| `allow_file_upload` | boolean |  | Allow to upload CSV file data into this databaseIf selected, please set the schemas allowed for csv upload in Extra. |
| `allow_run_async` | boolean |  | Operate the database in asynchronous mode, meaning that the queries are executed on remote workers as opposed to on the web server itself. This assumes that you have a Celery worker setup as well as a results backend. Refer to the installation docs for more information. |
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for charts of this database. A timeout of 0 indicates that the cache never expires, and -1 bypasses the cache. Note this defaults to the global timeout if undefined. _(anulável)_ |
| `configuration_method` |  (enum: `sqlalchemy_form`, `dynamic_form`) |  | Configuration_method is used on the frontend to inform the backend whether to explode parameters or to provide only a sqlalchemy_uri. _(padrão: `"sqlalchemy_form"`)_ |
| `database_name` | string |  | A database name to identify this connection. _(anulável)_ |
| `driver` | string |  | SQLAlchemy driver to use _(anulável)_ |
| `engine` | string |  | SQLAlchemy engine to use _(anulável)_ |
| `expose_in_sqllab` | boolean |  | Expose this database to SQLLab |
| `external_url` | string |  |  _(anulável)_ |
| `extra` | string |  | <p>JSON string containing extra configuration elements.<br>1. The <code>engine_params</code> object gets unpacked into the <a href="https://docs.sqlalchemy.org/en/latest/core/engines.html#sqlalchemy.create_engine" rel="noopener noreferrer">sqlalchemy.create_engine</a> call, while the <code>metadata_params</code> gets unpacked into the <a href="https://docs.sqlalchemy.org/en/rel_1_0/core/metadata.html#sqlalchemy.schema.MetaData" rel="noopener noreferrer">sqlalchemy.MetaData</a> call.<br>2. The <code>metadata_cache_timeout</code> is a cache timeout setting in seconds for metadata fetch of this database. Specify it as <strong>"metadata_cache_timeout": {"schema_cache_timeout": 600, "table_cache_timeout": 600}</strong>. If unset, cache will not be enabled for the functionality. A timeout of 0 indicates that the cache never expires.<br>3. The <code>schemas_allowed_for_file_upload</code> is a comma separated list of schemas that CSVs are allowed to upload to. Specify it as <strong>"schemas_allowed_for_file_upload": ["public", "csv_upload"]</strong>. If database flavor does not support schema or any schema is allowed to be accessed, just leave the list empty<br>4. The <code>version</code> field is a string specifying the this db's version. This should be used with Presto DBs so that the syntax is correct<br>5. The <code>allows_virtual_table_explore</code> field is a boolean specifying whether or not the Explore button in SQL Lab results is shown.<br>6. The <code>disable_data_preview</code> field is a boolean specifying whether or not data preview queries will be run when fetching table metadata in SQL Lab.<br>7. The <code>disable_drill_to_detail</code> field is a boolean specifying whether or not drill to detail is disabled for the database.<br>8. The <code>allow_multi_catalog</code> indicates if the database allows changing the default catalog when running queries and creating datasets.<br>9. The <code>disable_sampling_read_limit_override</code> field is a boolean specifying whether system-generated sampling queries (filter values, samples/preview, datetime format detection) that an engine rejects with a read-limit error should fail outright instead of being retried once with the engine's bounded-read override. Only affects engines that implement such an override.</p> |
| `force_ctas_schema` | string |  | When allowing CREATE TABLE AS option in SQL Lab, this option forces the table to be created in this schema _(anulável)_ |
| `impersonate_user` | boolean |  | If Presto, all the queries in SQL Lab are going to be executed as the currently logged on user who must have permission to run them.<br/>If Hive and hive.server2.enable.doAs is enabled, will run the queries as service account, but impersonate the currently logged on user via hive.server2.proxy.user property. |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `masked_encrypted_extra` | string |  | <p>JSON string containing additional connection configuration.<br>This is used to provide connection information for systems like Hive, Presto, and BigQuery, which do not conform to the username:password syntax normally used by SQLAlchemy.</p> _(anulável)_ |
| `parameters` | object |  | DB-specific parameters for configuration |
| `server_cert` | string |  | <p>Optional CA_BUNDLE contents to validate HTTPS requests. Only available on certain database engines.</p> _(anulável)_ |
| `sqlalchemy_uri` | string |  | <p>Refer to the <a href="https://docs.sqlalchemy.org/en/rel_1_2/core/engines.html#database-urls" rel="noopener noreferrer">SqlAlchemy docs</a> for more information on how to structure your URI.</p> |
| `ssh_tunnel` | allOf([`DatabaseSSHTunnel`](schemas.md#databasesshtunnel)) |  |  _(anulável)_ |
| `uuid` | string |  |  |

<a id="databaseschemaaccessforfileuploadresponse"></a>

## DatabaseSchemaAccessForFileUploadResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `schemas` | array<string> |  | The list of schemas allowed for the database to upload information |

<a id="databasesshtunnel"></a>

## DatabaseSSHTunnel

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  | SSH Tunnel ID (for updates) _(anulável)_ |
| `password` | string |  |  |
| `private_key` | string |  |  |
| `private_key_password` | string |  |  |
| `server_address` | string |  |  |
| `server_host_key` | string |  | Expected SSH server host key in authorized-key form (e.g. 'ssh-ed25519 AAAA...'). When set, the server's host key is verified against it before the tunnel is opened. _(anulável)_ |
| `server_port` | integer |  |  |
| `username` | string |  |  |

<a id="databasesshtunnelvalidation"></a>

## DatabaseSSHTunnelValidation

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  | SSH Tunnel ID (for updates) _(anulável)_ |
| `password` | string |  |  _(anulável)_ |
| `private_key` | string |  |  _(anulável)_ |
| `private_key_password` | string |  |  _(anulável)_ |
| `server_address` | string |  |  _(anulável)_ |
| `server_host_key` | string |  |  _(anulável)_ |
| `server_port` | integer |  |  _(anulável)_ |
| `username` | string |  |  _(anulável)_ |

<a id="databasetablesresponse"></a>

## DatabaseTablesResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `extra` | object |  | Extra data used to specify column metadata |
| `type` | string |  | table or view |
| `value` | string |  | The table or view name |

<a id="databasetestconnectionschema"></a>

## DatabaseTestConnectionSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `configuration_method` |  (enum: `sqlalchemy_form`, `dynamic_form`) |  | Configuration_method is used on the frontend to inform the backend whether to explode parameters or to provide only a sqlalchemy_uri. _(padrão: `"sqlalchemy_form"`)_ |
| `database_name` | string |  | A database name to identify this connection. _(anulável)_ |
| `driver` | string |  | SQLAlchemy driver to use _(anulável)_ |
| `engine` | string |  | SQLAlchemy engine to use _(anulável)_ |
| `extra` | string |  | <p>JSON string containing extra configuration elements.<br>1. The <code>engine_params</code> object gets unpacked into the <a href="https://docs.sqlalchemy.org/en/latest/core/engines.html#sqlalchemy.create_engine" rel="noopener noreferrer">sqlalchemy.create_engine</a> call, while the <code>metadata_params</code> gets unpacked into the <a href="https://docs.sqlalchemy.org/en/rel_1_0/core/metadata.html#sqlalchemy.schema.MetaData" rel="noopener noreferrer">sqlalchemy.MetaData</a> call.<br>2. The <code>metadata_cache_timeout</code> is a cache timeout setting in seconds for metadata fetch of this database. Specify it as <strong>"metadata_cache_timeout": {"schema_cache_timeout": 600, "table_cache_timeout": 600}</strong>. If unset, cache will not be enabled for the functionality. A timeout of 0 indicates that the cache never expires.<br>3. The <code>schemas_allowed_for_file_upload</code> is a comma separated list of schemas that CSVs are allowed to upload to. Specify it as <strong>"schemas_allowed_for_file_upload": ["public", "csv_upload"]</strong>. If database flavor does not support schema or any schema is allowed to be accessed, just leave the list empty<br>4. The <code>version</code> field is a string specifying the this db's version. This should be used with Presto DBs so that the syntax is correct<br>5. The <code>allows_virtual_table_explore</code> field is a boolean specifying whether or not the Explore button in SQL Lab results is shown.<br>6. The <code>disable_data_preview</code> field is a boolean specifying whether or not data preview queries will be run when fetching table metadata in SQL Lab.<br>7. The <code>disable_drill_to_detail</code> field is a boolean specifying whether or not drill to detail is disabled for the database.<br>8. The <code>allow_multi_catalog</code> indicates if the database allows changing the default catalog when running queries and creating datasets.<br>9. The <code>disable_sampling_read_limit_override</code> field is a boolean specifying whether system-generated sampling queries (filter values, samples/preview, datetime format detection) that an engine rejects with a read-limit error should fail outright instead of being retried once with the engine's bounded-read override. Only affects engines that implement such an override.</p> |
| `impersonate_user` | boolean |  | If Presto, all the queries in SQL Lab are going to be executed as the currently logged on user who must have permission to run them.<br/>If Hive and hive.server2.enable.doAs is enabled, will run the queries as service account, but impersonate the currently logged on user via hive.server2.proxy.user property. |
| `masked_encrypted_extra` | string |  | <p>JSON string containing additional connection configuration.<br>This is used to provide connection information for systems like Hive, Presto, and BigQuery, which do not conform to the username:password syntax normally used by SQLAlchemy.</p> _(anulável)_ |
| `parameters` | object |  | DB-specific parameters for configuration |
| `server_cert` | string |  | <p>Optional CA_BUNDLE contents to validate HTTPS requests. Only available on certain database engines.</p> _(anulável)_ |
| `sqlalchemy_uri` | string |  | <p>Refer to the <a href="https://docs.sqlalchemy.org/en/rel_1_2/core/engines.html#database-urls" rel="noopener noreferrer">SqlAlchemy docs</a> for more information on how to structure your URI.</p> |
| `ssh_tunnel` | allOf([`DatabaseSSHTunnel`](schemas.md#databasesshtunnel)) |  |  _(anulável)_ |

<a id="databasevalidateparametersschema"></a>

## DatabaseValidateParametersSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | object |  | Gsheets specific column for managing label to sheet urls |
| `configuration_method` |  (enum: `sqlalchemy_form`, `dynamic_form`) | sim | Configuration_method is used on the frontend to inform the backend whether to explode parameters or to provide only a sqlalchemy_uri. |
| `database_name` | string |  | A database name to identify this connection. _(anulável)_ |
| `driver` | string |  | SQLAlchemy driver to use _(anulável)_ |
| `engine` | string | sim | SQLAlchemy engine to use |
| `extra` | string |  | <p>JSON string containing extra configuration elements.<br>1. The <code>engine_params</code> object gets unpacked into the <a href="https://docs.sqlalchemy.org/en/latest/core/engines.html#sqlalchemy.create_engine" rel="noopener noreferrer">sqlalchemy.create_engine</a> call, while the <code>metadata_params</code> gets unpacked into the <a href="https://docs.sqlalchemy.org/en/rel_1_0/core/metadata.html#sqlalchemy.schema.MetaData" rel="noopener noreferrer">sqlalchemy.MetaData</a> call.<br>2. The <code>metadata_cache_timeout</code> is a cache timeout setting in seconds for metadata fetch of this database. Specify it as <strong>"metadata_cache_timeout": {"schema_cache_timeout": 600, "table_cache_timeout": 600}</strong>. If unset, cache will not be enabled for the functionality. A timeout of 0 indicates that the cache never expires.<br>3. The <code>schemas_allowed_for_file_upload</code> is a comma separated list of schemas that CSVs are allowed to upload to. Specify it as <strong>"schemas_allowed_for_file_upload": ["public", "csv_upload"]</strong>. If database flavor does not support schema or any schema is allowed to be accessed, just leave the list empty<br>4. The <code>version</code> field is a string specifying the this db's version. This should be used with Presto DBs so that the syntax is correct<br>5. The <code>allows_virtual_table_explore</code> field is a boolean specifying whether or not the Explore button in SQL Lab results is shown.<br>6. The <code>disable_data_preview</code> field is a boolean specifying whether or not data preview queries will be run when fetching table metadata in SQL Lab.<br>7. The <code>disable_drill_to_detail</code> field is a boolean specifying whether or not drill to detail is disabled for the database.<br>8. The <code>allow_multi_catalog</code> indicates if the database allows changing the default catalog when running queries and creating datasets.<br>9. The <code>disable_sampling_read_limit_override</code> field is a boolean specifying whether system-generated sampling queries (filter values, samples/preview, datetime format detection) that an engine rejects with a read-limit error should fail outright instead of being retried once with the engine's bounded-read override. Only affects engines that implement such an override.</p> |
| `id` | integer |  | Database ID (for updates) _(anulável)_ |
| `impersonate_user` | boolean |  | If Presto, all the queries in SQL Lab are going to be executed as the currently logged on user who must have permission to run them.<br/>If Hive and hive.server2.enable.doAs is enabled, will run the queries as service account, but impersonate the currently logged on user via hive.server2.proxy.user property. |
| `masked_encrypted_extra` | string |  | <p>JSON string containing additional connection configuration.<br>This is used to provide connection information for systems like Hive, Presto, and BigQuery, which do not conform to the username:password syntax normally used by SQLAlchemy.</p> _(anulável)_ |
| `parameters` | object |  | DB-specific parameters for configuration |
| `server_cert` | string |  | <p>Optional CA_BUNDLE contents to validate HTTPS requests. Only available on certain database engines.</p> _(anulável)_ |
| `ssh_tunnel` | allOf([`DatabaseSSHTunnelValidation`](schemas.md#databasesshtunnelvalidation)) |  |  _(anulável)_ |

<a id="dataset"></a>

## Dataset

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this dataset. |
| `column_formats` | object |  | Column formats. |
| `columns` | array<object> |  | Columns metadata. |
| `database` | object |  | Database associated with the dataset. |
| `datasource_name` | string |  | Dataset name. |
| `default_endpoint` | string |  | Default endpoint for the dataset. |
| `description` | string |  | Dataset description. |
| `edit_url` | string |  | The URL for editing the dataset. |
| `editors` | array<[`SubjectResponse`](schemas.md#subjectresponse)> |  | List of editors |
| `extra` | object |  | JSON string containing extra configuration elements. |
| `fetch_values_predicate` | string |  | Predicate used when fetching values from the dataset. |
| `filter_select` | boolean |  | SELECT filter applied to the dataset. |
| `filter_select_enabled` | boolean |  | If the SELECT filter is enabled. |
| `granularity_sqla` | array<array<object>> |  | Name of temporal column used for time filtering for SQL datasources. This field is deprecated, use `granularity` instead. |
| `health_check_message` | string |  | Health check message. |
| `id` | integer |  | Dataset ID. |
| `is_sqllab_view` | boolean |  | If the dataset is a SQL Lab view. |
| `main_dttm_col` | string |  | The main temporal column. |
| `metrics` | array<object> |  | Dataset metrics. |
| `name` | string |  | Dataset name. |
| `offset` | integer |  | Dataset offset. |
| `order_by_choices` | array<array<string>> |  | List of order by columns. |
| `params` | object |  | Extra params for the dataset. |
| `perm` | string |  | Permission expression. |
| `rls_filters` | array<[`RlsFilter`](schemas.md#rlsfilter)> |  | Row-level security filters applied to this dataset. _(padrão: `[]`)_ |
| `schema` | string |  | Dataset schema. |
| `select_star` | string |  | Select all clause. |
| `sql` | string |  | A SQL statement that defines the dataset. |
| `table_name` | string |  | The name of the table associated with the dataset. |
| `template_params` | object |  | Table template params. |
| `time_grain_sqla` | array<array<string>> |  | List of temporal granularities supported by the dataset. |
| `type` | string |  | Dataset type. |
| `uid` | string |  | Dataset unique identifier. |
| `verbose_map` | object |  | Mapping from raw name to verbose name. |

<a id="datasetcachewarmuprequestschema"></a>

## DatasetCacheWarmUpRequestSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `dashboard_id` | integer |  | The ID of the dashboard to get filters for when warming cache |
| `db_name` | string | sim | The name of the database where the table is located |
| `extra_filters` | string |  | Extra filters to apply when warming up cache |
| `table_name` | string | sim | The name of the table to warm up cache for |

<a id="datasetcachewarmupresponseschema"></a>

## DatasetCacheWarmUpResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `result` | array<[`DatasetCacheWarmUpResponseSingle`](schemas.md#datasetcachewarmupresponsesingle)> |  | A list of each chart's warmup status and errors if any |

<a id="datasetcachewarmupresponsesingle"></a>

## DatasetCacheWarmUpResponseSingle

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `chart_id` | integer |  | The ID of the chart the status belongs to |
| `viz_error` | string |  | Error that occurred when warming cache for chart |
| `viz_status` | string |  | Status of the underlying query for the viz |

<a id="datasetcolumnsput"></a>

## DatasetColumnsPut

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `advanced_data_type` | string |  |  _(anulável)_ |
| `certification_details` | string |  |  _(anulável)_ |
| `certified_by` | string |  |  _(anulável)_ |
| `column_name` | string | sim |  |
| `datetime_format` | string |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |
| `expression` | string |  |  _(anulável)_ |
| `extra` | string |  |  _(anulável)_ |
| `filterable` | boolean |  |  |
| `groupby` | boolean |  |  |
| `id` | integer |  |  |
| `is_active` | boolean |  |  _(anulável)_ |
| `is_certified` | boolean |  |  _(anulável)_ |
| `is_dttm` | boolean |  |  _(anulável)_ |
| `partition_transform_is_monotonic` | boolean |  |  _(anulável)_ |
| `partition_value_transform` | string |  | SQL expression containing a :value placeholder. Filters on this column are mirrored onto the dataset's partition column with the value passed through this transform. _(anulável)_ |
| `python_date_format` | string |  |  _(anulável)_ |
| `type` | string |  |  _(anulável)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `verbose_name` | string |  |  _(anulável)_ |
| `warning_markdown` | string |  |  _(anulável)_ |

<a id="datasetcolumnsrestapi-get"></a>

## DatasetColumnsRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="datasetcolumnsrestapi-get-list"></a>

## DatasetColumnsRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="datasetcolumnsrestapi-post"></a>

## DatasetColumnsRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="datasetcolumnsrestapi-put"></a>

## DatasetColumnsRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="datasetduplicateschema"></a>

## DatasetDuplicateSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `base_model_id` | integer | sim |  |
| `table_name` | string | sim |  |

<a id="datasetmetriccurrencyput"></a>

## DatasetMetricCurrencyPut

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `symbol` | string |  |  |
| `symbolPosition` | string |  |  |

<a id="datasetmetricrestapi-get"></a>

## DatasetMetricRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="datasetmetricrestapi-get-list"></a>

## DatasetMetricRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="datasetmetricrestapi-post"></a>

## DatasetMetricRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="datasetmetricrestapi-put"></a>

## DatasetMetricRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="datasetmetricsput"></a>

## DatasetMetricsPut

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `certification_details` | string |  |  _(anulável)_ |
| `certified_by` | string |  |  _(anulável)_ |
| `currency` | allOf([`DatasetMetricCurrencyPut`](schemas.md#datasetmetriccurrencyput)) |  |  _(anulável)_ |
| `d3format` | string |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |
| `expression` | string | sim |  |
| `extra` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `is_certified` | boolean |  |  _(anulável)_ |
| `metric_name` | string | sim |  |
| `metric_type` | string |  |  _(anulável)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `verbose_name` | string |  |  _(anulável)_ |
| `warning_markdown` | string |  |  _(anulável)_ |
| `warning_text` | string |  |  _(anulável)_ |

<a id="datasetpurgeimpactcollection"></a>

## DatasetPurgeImpactCollection

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer | sim |  |
| `restricted_count` | integer | sim |  |
| `result` | array<[`DatasetPurgeImpactObject`](schemas.md#datasetpurgeimpactobject)> | sim |  |

<a id="datasetpurgeimpactobject"></a>

## DatasetPurgeImpactObject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `archived` | boolean | sim |  |
| `name` | string | sim |  |
| `url` | string | sim |  _(anulável)_ |
| `uuid` | string (uuid) | sim |  |

<a id="datasetpurgeimpactschema"></a>

## DatasetPurgeImpactSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `charts` | [`DatasetPurgeImpactCollection`](schemas.md#datasetpurgeimpactcollection) | sim |  |
| `dashboards` | [`DatasetPurgeImpactCollection`](schemas.md#datasetpurgeimpactcollection) | sim |  |
| `impact_token` | string | sim |  |

<a id="datasetpurgerequestschema"></a>

## DatasetPurgeRequestSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `confirmed_impact_token` | string | sim |  |

<a id="datasetrelatedchart"></a>

## DatasetRelatedChart

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `slice_name` | string |  |  |
| `viz_type` | string |  |  |

<a id="datasetrelatedcharts"></a>

## DatasetRelatedCharts

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer |  | Chart count |
| `restricted_count` | integer |  | Charts the current user cannot access |
| `result` | array<[`DatasetRelatedChart`](schemas.md#datasetrelatedchart)> |  | A list of dashboards |

<a id="datasetrelateddashboard"></a>

## DatasetRelatedDashboard

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `json_metadata` | object |  |  |
| `slug` | string |  |  |
| `title` | string |  |  |

<a id="datasetrelateddashboards"></a>

## DatasetRelatedDashboards

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer |  | Dashboard count |
| `restricted_count` | integer |  | Dashboards the current user cannot access |
| `result` | array<[`DatasetRelatedDashboard`](schemas.md#datasetrelateddashboard)> |  | A list of dashboards |

<a id="datasetrelatedobjectsresponse"></a>

## DatasetRelatedObjectsResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `charts` | [`DatasetRelatedCharts`](schemas.md#datasetrelatedcharts) |  |  |
| `dashboards` | [`DatasetRelatedDashboards`](schemas.md#datasetrelateddashboards) |  |  |

<a id="datasetrestapi-get"></a>

## DatasetRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `always_filter_main_dttm` | boolean |  |  _(anulável)_ |
| `cache_timeout` | object |  |  _(somente leitura)_ |
| `catalog` | string |  |  _(anulável)_ |
| `changed_by` | [`DatasetRestApi.get.User1`](schemas.md#datasetrestapi-get-user1) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `changed_on_humanized` | object |  |  _(somente leitura)_ |
| `column_formats` | object |  |  _(somente leitura)_ |
| `columns` | array<[`DatasetRestApi.get.TableColumn`](schemas.md#datasetrestapi-get-tablecolumn)> | sim |  |
| `created_by` | [`DatasetRestApi.get.User`](schemas.md#datasetrestapi-get-user) |  |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `created_on_humanized` | object |  |  _(somente leitura)_ |
| `currency_code_column` | string |  |  _(anulável)_ |
| `database` | [`DatasetRestApi.get.Database`](schemas.md#datasetrestapi-get-database) | sim |  |
| `datasource_name` | object |  |  _(somente leitura)_ |
| `datasource_type` | object |  |  _(somente leitura)_ |
| `default_endpoint` | string |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<[`DatasetRestApi.get.Subject`](schemas.md#datasetrestapi-get-subject)> |  |  |
| `extra` | string |  |  _(anulável)_ |
| `fetch_values_predicate` | string |  |  _(anulável)_ |
| `filter_select_enabled` | boolean |  |  _(anulável)_ |
| `folders` | object |  |  _(anulável)_ |
| `granularity_sqla` | object |  |  _(somente leitura)_ |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  |
| `is_sqllab_view` | boolean |  |  _(anulável)_ |
| `kind` | object |  |  _(somente leitura)_ |
| `main_dttm_col` | string |  |  _(anulável)_ |
| `metrics` | array<[`DatasetRestApi.get.SqlMetric`](schemas.md#datasetrestapi-get-sqlmetric)> | sim |  |
| `name` | object |  |  _(somente leitura)_ |
| `normalize_columns` | boolean |  |  _(anulável)_ |
| `offset` | integer |  |  _(anulável)_ |
| `order_by_choices` | object |  |  _(somente leitura)_ |
| `partition_column` | string |  |  _(anulável)_ |
| `partition_filter_mapping` | object |  |  _(somente leitura)_ |
| `partition_mapped_column` | string |  |  _(anulável)_ |
| `partition_value_transform_default` | object |  |  _(somente leitura)_ |
| `schema` | string |  |  _(anulável)_ |
| `select_star` | object |  |  _(somente leitura)_ |
| `sql` | string |  |  _(anulável)_ |
| `supports_partition_filter_mapping` | object |  |  _(somente leitura)_ |
| `table_name` | string | sim |  |
| `template_params` | string |  |  _(anulável)_ |
| `time_grain_sqla` | object |  |  _(somente leitura)_ |
| `uid` | object |  |  _(somente leitura)_ |
| `url` | object |  |  _(somente leitura)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `verbose_map` | object |  |  _(somente leitura)_ |

<a id="datasetrestapi-get-database"></a>

## DatasetRestApi.get.Database

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `allow_multi_catalog` | object |  |  _(somente leitura)_ |
| `backend` | object |  |  _(somente leitura)_ |
| `database_name` | string | sim |  |
| `id` | integer |  |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="datasetrestapi-get-sqlmetric"></a>

## DatasetRestApi.get.SqlMetric

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `certification_details` | object |  |  _(somente leitura)_ |
| `certified_by` | object |  |  _(somente leitura)_ |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `currency` | object |  |  _(anulável)_ |
| `d3format` | string |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |
| `expression` | string | sim |  |
| `extra` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `is_certified` | object |  |  _(somente leitura)_ |
| `metric_name` | string | sim |  |
| `metric_type` | string |  |  _(anulável)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `verbose_name` | string |  |  _(anulável)_ |
| `warning_markdown` | object |  |  _(somente leitura)_ |
| `warning_text` | string |  |  _(anulável)_ |

<a id="datasetrestapi-get-subject"></a>

## DatasetRestApi.get.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="datasetrestapi-get-tablecolumn"></a>

## DatasetRestApi.get.TableColumn

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `advanced_data_type` | string |  |  _(anulável)_ |
| `certification_details` | object |  |  _(somente leitura)_ |
| `certified_by` | object |  |  _(somente leitura)_ |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `column_name` | string | sim |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |
| `expression` | string |  |  _(anulável)_ |
| `extra` | string |  |  _(anulável)_ |
| `filterable` | boolean |  |  _(anulável)_ |
| `groupby` | boolean |  |  _(anulável)_ |
| `id` | integer |  |  |
| `is_active` | boolean |  |  _(anulável)_ |
| `is_certified` | object |  |  _(somente leitura)_ |
| `is_dttm` | boolean |  |  _(anulável)_ |
| `partition_transform_is_monotonic` | boolean |  |  _(anulável)_ |
| `partition_value_transform` | string |  |  _(anulável)_ |
| `python_date_format` | string |  |  _(anulável)_ |
| `type` | string |  |  _(anulável)_ |
| `type_generic` | object |  |  _(somente leitura)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `verbose_name` | string |  |  _(anulável)_ |
| `warning_markdown` | object |  |  _(somente leitura)_ |

<a id="datasetrestapi-get-user"></a>

## DatasetRestApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="datasetrestapi-get-user1"></a>

## DatasetRestApi.get.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="datasetrestapi-get-list"></a>

## DatasetRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | string |  |  _(anulável)_ |
| `changed_by` | [`DatasetRestApi.get_list.User`](schemas.md#datasetrestapi-get-list-user) |  |  |
| `changed_by_name` | object |  |  _(somente leitura)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `changed_on_utc` | object |  |  _(somente leitura)_ |
| `database` | [`DatasetRestApi.get_list.Database`](schemas.md#datasetrestapi-get-list-database) | sim |  |
| `datasource_type` | object |  |  _(somente leitura)_ |
| `default_endpoint` | string |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<[`DatasetRestApi.get_list.Subject`](schemas.md#datasetrestapi-get-list-subject)> |  |  |
| `explore_url` | object |  |  _(somente leitura)_ |
| `extra` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `kind` | object |  |  _(somente leitura)_ |
| `schema` | string |  |  _(anulável)_ |
| `sql` | string |  |  _(anulável)_ |
| `table_name` | string | sim |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="datasetrestapi-get-list-database"></a>

## DatasetRestApi.get_list.Database

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `database_name` | string | sim |  |
| `id` | integer |  |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="datasetrestapi-get-list-subject"></a>

## DatasetRestApi.get_list.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="datasetrestapi-get-list-user"></a>

## DatasetRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="datasetrestapi-post"></a>

## DatasetRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `always_filter_main_dttm` | boolean |  |  _(padrão: `false`)_ |
| `catalog` | string |  |  _(anulável)_ |
| `currency_code_column` | string |  |  _(anulável)_ |
| `database` | integer | sim |  |
| `editors` | array<oneOf(integer, object)> |  |  |
| `external_url` | string |  |  _(anulável)_ |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `normalize_columns` | boolean |  |  _(padrão: `false`)_ |
| `partition_column` | string |  |  _(anulável)_ |
| `partition_mapped_column` | string |  |  _(anulável)_ |
| `schema` | string |  |  _(anulável)_ |
| `sql` | string |  |  _(anulável)_ |
| `table_name` | string | sim |  |
| `template_params` | string |  |  _(anulável)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="datasetrestapi-put"></a>

## DatasetRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `always_filter_main_dttm` | boolean |  |  _(padrão: `false`)_ |
| `cache_timeout` | integer |  |  _(anulável)_ |
| `catalog` | string |  |  _(anulável)_ |
| `columns` | array<[`DatasetColumnsPut`](schemas.md#datasetcolumnsput)> |  |  |
| `currency_code_column` | string |  |  _(anulável)_ |
| `database_id` | integer |  |  |
| `default_endpoint` | string |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<oneOf(integer, object)> |  |  |
| `external_url` | string |  |  _(anulável)_ |
| `extra` | string |  |  _(anulável)_ |
| `fetch_values_predicate` | string |  |  _(anulável)_ |
| `filter_select_enabled` | boolean |  |  _(anulável)_ |
| `folders` | array<[`Folder`](schemas.md#folder)> |  |  |
| `is_managed_externally` | boolean |  |  _(anulável)_ |
| `is_sqllab_view` | boolean |  |  _(anulável)_ |
| `main_dttm_col` | string |  |  _(anulável)_ |
| `metrics` | array<[`DatasetMetricsPut`](schemas.md#datasetmetricsput)> |  |  |
| `normalize_columns` | boolean |  |  _(anulável)_ |
| `offset` | integer |  |  _(anulável)_ |
| `partition_column` | string |  |  _(anulável)_ |
| `partition_mapped_column` | string |  |  _(anulável)_ |
| `schema` | string |  |  _(anulável)_ |
| `sql` | string |  |  _(anulável)_ |
| `table_name` | string |  |  _(anulável)_ |
| `template_params` | string |  |  _(anulável)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="datasource"></a>

## Datasource

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | string |  | Datasource catalog _(anulável)_ |
| `database_name` | string |  | Datasource name |
| `datasource_name` | string |  | The datasource name. |
| `datasource_type` | string (enum: `table`, `dataset`, `query`, `saved_query`, `view`, `semantic_view`) | sim | The type of dataset/datasource identified on `datasource_id`. |
| `schema` | string |  | Datasource schema |

<a id="datasourcequeryorder"></a>

## DatasourceQueryOrder

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `column` | string | sim | Metric or dimension name to sort by. |
| `descending` | boolean |  | Sort this column descending. _(padrão: `true`)_ |

<a id="datasourcequeryschema"></a>

## DatasourceQuerySchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  | Seconds to cache for; -1 disables caching. _(anulável, padrão: `null`)_ |
| `dimensions` | array<object> |  | Dimension/column names to group by. |
| `filters` | array<[`ChartDataFilter`](schemas.md#chartdatafilter)> |  | Filters to apply, AND-ed together. |
| `force` | boolean |  |  _(padrão: `false`)_ |
| `limit` | integer |  | Rows to return. Also clamped server-side by ROW_LIMIT. _(anulável, padrão: `null`)_ |
| `metrics` | array<object> |  | Saved metric names, or ad-hoc metric objects (datasets only). See ChartDataAdhocMetricSchema. |
| `offset` | integer |  | Rows to skip, for pagination. _(padrão: `0`)_ |
| `order` | array<[`DatasourceQueryOrder`](schemas.md#datasourcequeryorder)> |  | Ordering terms, applied in sequence. Each carries its own direction. |
| `result_format` |  (enum: `csv`, `json`, `xlsx`, `arrow`) |  | 'json' (default) or 'arrow' for an Arrow IPC stream. _(padrão: `"json"`)_ |
| `semantic_selection_version` | string |  | Identity version from datasource metadata, after selecting its current metric and dimension IDs. Never infer legacy IDs. _(anulável, padrão: `null`)_ |
| `time_column` | string |  | Temporal column the time range applies to. Inferred from the datasource when omitted. _(anulável, padrão: `null`)_ |
| `time_grain` | string |  | ISO 8601 duration, e.g. 'P1D' or 'PT1H'. _(anulável, padrão: `null`)_ |
| `time_range` | string |  | e.g. 'Last 30 days' or '2024-01-01 : 2024-12-31'. _(anulável, padrão: `null`)_ |
| `use_cache` | boolean |  |  _(padrão: `true`)_ |

<a id="delete-tags-schema"></a>

## delete_tags_schema

Tipo: array<string>

<a id="distincresponseschema"></a>

## DistincResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer |  | The total number of distinct values |
| `result` | array<[`DistinctResultResponse`](schemas.md#distinctresultresponse)> |  |  |

<a id="distinctresultresponse"></a>

## DistinctResultResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `text` | string |  | The distinct item |

<a id="embeddeddashboardconfig"></a>

## EmbeddedDashboardConfig

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `allowed_domains` | array<string> | sim |  |

<a id="embeddeddashboardresponseschema"></a>

## EmbeddedDashboardResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `allowed_domains` | array<string> |  |  |
| `changed_by` | [`User1`](schemas.md#user1) |  |  |
| `changed_on` | string (date-time) |  |  |
| `dashboard_id` | string |  |  |
| `uuid` | string |  |  |

<a id="embeddeddashboardrestapi-get"></a>

## EmbeddedDashboardRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `uuid` | string (uuid) |  |  |

<a id="embeddeddashboardrestapi-get-list"></a>

## EmbeddedDashboardRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `uuid` | string (uuid) |  |  |

<a id="embeddeddashboardrestapi-post"></a>

## EmbeddedDashboardRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `uuid` | string (uuid) |  |  |

<a id="embeddeddashboardrestapi-put"></a>

## EmbeddedDashboardRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `uuid` | string (uuid) |  |  |

<a id="encryptedextraexpiration"></a>

## EncryptedExtraExpiration

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `expired` | boolean |  | Whether the stored JWT has expired |
| `expires_at` | string (date-time) |  | When the stored JWT expires, from its exp claim, in UTC |

<a id="encryptedextrahintschema"></a>

## EncryptedExtraHintSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `expired` | boolean |  | Whether the stored JWT has expired; null when expires_at is null _(anulável)_ |
| `expires_at` | string (date-time) |  | When the stored JWT expires, from its exp claim, in UTC; null when the value is not a JWT with an exp claim _(anulável)_ |
| `label` | string | sim | Human readable name of the masked field |
| `path` | string | sim | JSONPath of the masked field |
| `suffix` | string |  | Last characters of the stored value (of the base64 body for a PEM key), null when the value is too short to reveal any _(anulável)_ |

<a id="encryptedextrahintsresponseschema"></a>

## EncryptedExtraHintsResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `result` | array<[`EncryptedExtraHintSchema`](schemas.md#encryptedextrahintschema)> |  |  |

<a id="engineinformation"></a>

## EngineInformation

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `disable_ssh_tunneling` | boolean |  | SSH tunnel is not available to the database |
| `encrypted_extra_expirations` | object |  | On `/connection` only: JSONPath of each stored sensitive encrypted_extra field holding a JWT with an exp claim, and when it expires. The signature is not verified. |
| `encrypted_extra_sensitive_fields` | object |  | JSONPath of each sensitive encrypted_extra field and its label. On the database GET and on `available`: the engine's declared patterns. On `/connection`: the fields present in the stored encrypted_extra. |
| `identifier_quote` | allOf([`IdentifierQuote`](schemas.md#identifierquote)) |  | Characters used to quote identifiers for this dialect |
| `oauth2_enabled` | boolean |  | OAuth2 authentication is enabled on this connection |
| `partition_value_transform_default` | string |  | Default partition value transform the dataset editor offers, or null for none _(anulável)_ |
| `supports_dynamic_catalog` | boolean |  | The database supports multiple catalogs in a single connection |
| `supports_file_upload` | boolean |  | Users can upload files to the database |
| `supports_oauth2` | boolean |  | The database supports OAuth2 |
| `supports_offset` | boolean |  | The database supports OFFSET in SQL queries. Engines like Elasticsearch SQL return False. |
| `supports_partition_filter_mapping` | boolean |  | The dataset editor offers partition filter mapping on this database's datasets |
| `supports_schemas` | boolean |  | The database uses schemas to organize tables |

<a id="estimatequerycostschema"></a>

## EstimateQueryCostSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | string |  | The database catalog _(anulável)_ |
| `database_id` | integer | sim | The database id |
| `schema` | string |  | The database schema _(anulável)_ |
| `sql` | string | sim | The SQL query to estimate |
| `template_params` | object |  | The SQL query template params |

<a id="executepayloadschema"></a>

## ExecutePayloadSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | string |  |  _(anulável)_ |
| `client_id` | string |  |  _(anulável)_ |
| `ctas_method` | string |  |  _(anulável)_ |
| `database_id` | integer | sim |  |
| `expand_data` | boolean |  |  _(anulável)_ |
| `queryLimit` | integer |  |  _(anulável)_ |
| `runAsync` | boolean |  |  _(anulável)_ |
| `schema` | string |  |  _(anulável)_ |
| `select_as_cta` | boolean |  |  _(anulável)_ |
| `sql` | string | sim |  |
| `sql_editor_id` | string |  |  _(anulável)_ |
| `tab` | string |  |  _(anulável)_ |
| `templateParams` | string |  |  _(anulável)_ |
| `tmp_table_name` | string |  |  _(anulável)_ |

<a id="explorecontextschema"></a>

## ExploreContextSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `dataset` | [`Dataset`](schemas.md#dataset) |  |  |
| `form_data` | object |  | Form data from the Explore controls used to form the chart's data query. |
| `message` | string |  | Any message related to the processed request. |
| `slice` | [`Slice`](schemas.md#slice) |  |  |

<a id="explorepermalinkstateschema"></a>

## ExplorePermalinkStateSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `chartState` | object |  | Chart-level state for stateful tables (column filters, sorting, column order) _(anulável)_ |
| `formData` | object | sim | Chart form data |
| `urlParams` | array<object> |  | URL Parameters _(anulável)_ |

<a id="folder"></a>

## Folder

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `children` | array<[`Folder`](schemas.md#folder)> |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |
| `name` | string |  |  |
| `type` | string (enum: `metric`, `column`, `folder`) |  |  |
| `uuid` | string (uuid) | sim |  |

<a id="formatquerypayloadschema"></a>

## FormatQueryPayloadSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `database_id` | integer |  | The database id _(anulável)_ |
| `engine` | string |  |  _(anulável)_ |
| `sql` | string | sim |  |
| `template_params` | string |  | The SQL query template params as JSON string _(anulável)_ |

<a id="formdatapostschema"></a>

## FormDataPostSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `chart_id` | integer |  | The chart ID |
| `datasource_id` | integer | sim | The datasource ID |
| `datasource_type` | string (enum: `table`, `dataset`, `query`, `saved_query`, `view`, `semantic_view`) | sim | The datasource type |
| `form_data` | string | sim | Any type of JSON supported text. |

<a id="formdataputschema"></a>

## FormDataPutSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `chart_id` | integer |  | The chart ID |
| `datasource_id` | integer | sim | The datasource ID |
| `datasource_type` | string (enum: `table`, `dataset`, `query`, `saved_query`, `view`, `semantic_view`) | sim | The datasource type |
| `form_data` | string | sim | Any type of JSON supported text. |

<a id="get-delete-ids-schema"></a>

## get_delete_ids_schema

Tipo: array<integer>

<a id="get-export-ids-schema"></a>

## get_export_ids_schema

Tipo: array<integer>

<a id="get-fav-star-ids-schema"></a>

## get_fav_star_ids_schema

Tipo: array<integer>

<a id="get-info-schema"></a>

## get_info_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `add_columns` | object |  |  |
| `edit_columns` | object |  |  |
| `keys` | array<string (enum: `add_columns`, `edit_columns`, `filters`, `permissions`, `add_title`, `edit_title`, `none`)> |  |  |

<a id="get-item-schema"></a>

## get_item_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `columns` | array<string> |  |  |
| `keys` | array<string (enum: `show_columns`, `description_columns`, `label_columns`, `show_title`, `none`)> |  |  |

<a id="get-list-schema"></a>

## get_list_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `columns` | array<string> |  |  |
| `filters` | array<object> |  |  |
| `keys` | array<string (enum: `list_columns`, `order_columns`, `label_columns`, `description_columns`, `list_title`, `none`)> |  |  |
| `order_column` | string |  |  |
| `order_direction` | string (enum: `asc`, `desc`) |  |  |
| `page` | integer |  |  |
| `page_size` | integer |  |  |
| `select_columns` | array<string> |  |  |

<a id="get-recent-activity-schema"></a>

## get_recent_activity_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `actions` | array<string> |  |  |
| `distinct` | boolean |  |  |
| `page` | number |  |  |
| `page_size` | number |  |  |

<a id="get-related-objects-ids-schema"></a>

## get_related_objects_ids_schema

Tipo: array<integer>

<a id="get-related-schema"></a>

## get_related_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `filter` | string |  |  |
| `include_ids` | array<integer> |  |  |
| `page` | integer |  |  |
| `page_size` | integer |  |  |

<a id="get-slack-channels-schema"></a>

## get_slack_channels_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `exact_match` | boolean |  |  |
| `force` | boolean |  |  |
| `page` | integer |  |  |
| `page_size` | integer |  |  |
| `search_string` | string |  |  |
| `types` | array<string (enum: `public_channel`, `private_channel`)> |  |  |

<a id="getfavstaridsschema"></a>

## GetFavStarIdsSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `result` | array<[`ChartFavStarResponseResult`](schemas.md#chartfavstarresponseresult)> |  | A list of results for each corresponding chart in the request |

<a id="getorcreatedatasetschema"></a>

## GetOrCreateDatasetSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `always_filter_main_dttm` | boolean |  |  _(padrão: `false`)_ |
| `catalog` | string |  | The catalog the table belongs to _(anulável)_ |
| `database_id` | integer | sim | ID of database table belongs to |
| `normalize_columns` | boolean |  |  _(padrão: `false`)_ |
| `schema` | string |  | The schema the table belongs to _(anulável)_ |
| `table_name` | string | sim | Name of table |
| `template_params` | string |  | Template params for the table |

<a id="grouppostschema"></a>

## GroupPostSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  | Group description _(anulável)_ |
| `label` | string |  | Group label _(anulável)_ |
| `name` | string | sim | Group name |
| `roles` | array<integer> |  | Group roles |
| `users` | array<integer> |  | Group users |

<a id="groupputschema"></a>

## GroupPutSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  | Group description _(anulável)_ |
| `label` | string |  | Group label _(anulável)_ |
| `name` | string |  | Group name |
| `roles` | array<integer> |  | Group roles |
| `users` | array<integer> |  | Group users |

<a id="guesttokencreate"></a>

## GuestTokenCreate

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `datasets` | array<integer> |  | Optional allowlist of dataset IDs the guest may access. When omitted all datasets linked to the embedded dashboard are accessible, preserving the default behaviour. _(anulável, padrão: `null`)_ |
| `resources` | array<[`Resource`](schemas.md#resource)> | sim |  |
| `rls` | array<[`RlsRule`](schemas.md#rlsrule)> | sim |  |
| `user` | [`User2`](schemas.md#user2) |  |  |

<a id="identifierquote"></a>

## IdentifierQuote

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `end` | string |  | Character that closes a quoted identifier |
| `escape_by_doubling` | boolean |  | Whether an embedded closing-quote character is escaped by doubling it (True) or with a backslash escape (False, e.g. BigQuery's GoogleSQL backtick identifiers) |
| `start` | string |  | Character that opens a quoted identifier |

<a id="logrestapi-get"></a>

## LogRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `action` | string |  |  _(anulável)_ |
| `canvas_id` | integer |  |  _(anulável)_ |
| `dashboard_id` | integer |  |  _(anulável)_ |
| `dttm` | string (date-time) |  |  _(anulável)_ |
| `duration_ms` | integer |  |  _(anulável)_ |
| `json` | string |  |  _(anulável)_ |
| `referrer` | string |  |  _(anulável)_ |
| `slice_id` | integer |  |  _(anulável)_ |
| `user` | [`LogRestApi.get.User`](schemas.md#logrestapi-get-user) |  |  |
| `user_id` | object |  |  _(anulável, padrão: `null`)_ |

<a id="logrestapi-get-user"></a>

## LogRestApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |
| `username` | string | sim |  |

<a id="logrestapi-get-list"></a>

## LogRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `action` | string |  |  _(anulável)_ |
| `canvas_id` | integer |  |  _(anulável)_ |
| `dashboard_id` | integer |  |  _(anulável)_ |
| `dttm` | string (date-time) |  |  _(anulável)_ |
| `duration_ms` | integer |  |  _(anulável)_ |
| `json` | string |  |  _(anulável)_ |
| `referrer` | string |  |  _(anulável)_ |
| `slice_id` | integer |  |  _(anulável)_ |
| `user` | [`LogRestApi.get_list.User`](schemas.md#logrestapi-get-list-user) |  |  |
| `user_id` | object |  |  _(anulável, padrão: `null`)_ |

<a id="logrestapi-get-list-user"></a>

## LogRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |
| `username` | string | sim |  |

<a id="logrestapi-post"></a>

## LogRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="logrestapi-put"></a>

## LogRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `action` | string |  |  _(anulável)_ |
| `dttm` | string (date-time) |  |  _(anulável)_ |
| `json` | string |  |  _(anulável)_ |
| `user` | object |  |  _(anulável)_ |

<a id="partitionmappingpreviewschema"></a>

## PartitionMappingPreviewSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `is_monotonic` | boolean |  | Whether the owner has declared the transform order-preserving. Range operators only mirror when they have. _(padrão: `false`)_ |
| `mapped_column` | string | sim | Column whose filters would be mirrored |
| `operator` | string (enum: `<`, `<=`, `==`, `>`, `>=`, `IN`) |  | Filter operator being mirrored. Only operators the preview can construct are accepted: TEMPORAL_RANGE is mirrored by the query path as two bounds decomposed from a since/until pair, which this request has no way to express. _(padrão: `"=="`)_ |
| `partition_column` | string |  | Candidate partition column. The editor previews a mapping before it is saved, so this overrides the stored value; omitted, the stored one is used. _(anulável, padrão: `null`)_ |
| `sample_values` | array<string> | sim | Values to evaluate the transform at. A comparison operator takes one; IN takes the whole list. |
| `validation_partition_values` | array<string> |  | One to three existing integer partition keys for explicit data validation _(anulável, padrão: `null`)_ |
| `value_transform` | string | sim | SQL expression containing a :value placeholder _(anulável)_ |

<a id="passwordrecoveryrequestschema"></a>

## PasswordRecoveryRequestSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `email` | string (email) | sim |  |

<a id="passwordrecoveryresetschema"></a>

## PasswordRecoveryResetSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `password` | string | sim |  |
| `token` | string | sim |  |

<a id="permissionapi-get"></a>

## PermissionApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="permissionapi-get-list"></a>

## PermissionApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="permissionapi-post"></a>

## PermissionApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `name` | string | sim |  |

<a id="permissionapi-put"></a>

## PermissionApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `name` | string | sim |  |

<a id="queries-get-updated-since-schema"></a>

## queries_get_updated_since_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `last_updated_ms` | number | sim |  |

<a id="queryexecutionresponseschema"></a>

## QueryExecutionResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `columns` | array<object> |  |  |
| `data` | array<object> |  |  |
| `expanded_columns` | array<object> |  |  |
| `query` | [`QueryResult`](schemas.md#queryresult) |  |  |
| `query_id` | integer |  |  |
| `selected_columns` | array<object> |  |  |
| `status` | string |  |  |

<a id="queryrestapi-get"></a>

## QueryRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `client_id` | string | sim |  |
| `database` | [`QueryRestApi.get.Database`](schemas.md#queryrestapi-get-database) | sim |  |
| `end_result_backend_time` | number |  |  _(anulável)_ |
| `end_time` | number |  |  _(anulável)_ |
| `error_message` | string |  |  _(anulável)_ |
| `executed_sql` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `limit` | integer |  |  _(anulável)_ |
| `progress` | integer |  |  _(anulável)_ |
| `results_key` | string |  |  _(anulável)_ |
| `rows` | integer |  |  _(anulável)_ |
| `schema` | string |  |  _(anulável)_ |
| `select_as_cta` | boolean |  |  _(anulável)_ |
| `select_as_cta_used` | boolean |  |  _(anulável)_ |
| `select_sql` | string |  |  _(anulável)_ |
| `sql` | string |  |  _(anulável)_ |
| `sql_editor_id` | string |  |  _(anulável)_ |
| `start_running_time` | number |  |  _(anulável)_ |
| `start_time` | number |  |  _(anulável)_ |
| `status` | string |  |  _(anulável)_ |
| `tab_name` | string |  |  _(anulável)_ |
| `tmp_schema_name` | string |  |  _(anulável)_ |
| `tmp_table_name` | string |  |  _(anulável)_ |
| `tracking_url` | object |  |  _(somente leitura)_ |

<a id="queryrestapi-get-database"></a>

## QueryRestApi.get.Database

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="queryrestapi-get-list"></a>

## QueryRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_on` | string (date-time) |  |  |
| `database` | [`Database1`](schemas.md#database1) |  |  |
| `end_time` | number |  |  |
| `executed_sql` | string |  |  |
| `id` | integer |  |  |
| `rows` | integer |  |  |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `sql_tables` | object |  |  _(somente leitura)_ |
| `start_running_time` | number |  |  |
| `start_time` | number |  |  |
| `status` | string |  |  |
| `tab_name` | string |  |  |
| `tmp_table_name` | string |  |  |
| `tracking_url` | string |  |  |
| `user` | [`User`](schemas.md#user) |  |  |

<a id="queryrestapi-post"></a>

## QueryRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="queryrestapi-put"></a>

## QueryRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="queryresult"></a>

## QueryResult

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_on` | string (date-time) |  |  |
| `ctas` | boolean |  |  |
| `db` | string |  |  |
| `dbId` | integer |  |  |
| `endDttm` | number |  |  |
| `errorMessage` | string |  |  _(anulável)_ |
| `executedSql` | string |  |  |
| `extra` | object |  |  |
| `id` | string |  |  |
| `limit` | integer |  |  |
| `limitingFactor` | string |  |  |
| `progress` | integer |  |  |
| `queryId` | integer |  |  |
| `resultsKey` | string |  |  |
| `rows` | integer |  |  |
| `schema` | string |  |  |
| `serverId` | integer |  |  |
| `sql` | string |  |  |
| `sqlEditorId` | string |  |  |
| `startDttm` | number |  |  |
| `state` | string |  |  |
| `tab` | string |  |  |
| `tempSchema` | string |  |  _(anulável)_ |
| `tempTable` | string |  |  _(anulável)_ |
| `trackingUrl` | string |  |  _(anulável)_ |
| `user` | string |  |  |
| `userId` | integer |  |  |

<a id="recentactivity"></a>

## RecentActivity

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `action` | string |  | Action taken describing type of activity |
| `item_title` | string |  | Title of item |
| `item_type` | string |  | Type of item, e.g. slice or dashboard |
| `item_url` | string |  | URL to item |
| `time` | number |  | Time of activity, in epoch milliseconds |
| `time_delta_humanized` | string |  | Human-readable description of how long ago activity took place. |

<a id="recentactivityresponseschema"></a>

## RecentActivityResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `result` | array<[`RecentActivity`](schemas.md#recentactivity)> |  | A list of recent activity objects |

<a id="recentactivityschema"></a>

## RecentActivitySchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `action` | string |  | Action taken describing type of activity |
| `item_title` | string |  | Title of item |
| `item_type` | string |  | Type of item, e.g. slice or dashboard |
| `item_url` | string |  | URL to item |
| `time` | number |  | Time of activity, in epoch milliseconds |
| `time_delta_humanized` | string |  | Human-readable description of how long ago activity took place. |

<a id="relatedresponseschema"></a>

## RelatedResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer |  | The total number of related values |
| `result` | array<[`RelatedResultResponse`](schemas.md#relatedresultresponse)> |  |  |

<a id="relatedresultresponse"></a>

## RelatedResultResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `extra` | object |  | The extra metadata for related item |
| `text` | string |  | The related item string representation |
| `value` | integer |  | The related item identifier |

<a id="reportconfigimpactedschema"></a>

## ReportConfigImpactedSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `detail` | string |  | The offending e-mail address or crontab |
| `id` | integer |  |  |
| `name` | string |  |  |
| `reason` | string |  | Either 'recipient' or 'frequency' |
| `type` | string |  |  |

<a id="reportconfigurationschema"></a>

## ReportConfigurationSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `alert_minimum_interval` | integer |  | Minimum interval between alert executions, in seconds. Values below 120 do not restrict schedules. Falls back to ALERT_MINIMUM_INTERVAL only before this setting has been saved. _(anulável)_ |
| `alerts_attach_reports` | boolean |  | Whether alerts deliver their attachment (screenshot, PDF, CSV or XLSX). When disabled, alerts only send the message and link. Falls back to the FF until a row has first been saved. _(anulável)_ |
| `allowed_email_domains` | array<string> |  | E-mail domains accepted as recipients. An empty list allows any domain. _(anulável)_ |
| `date_format_in_email_subject` | boolean |  | Render strftime date placeholders in email subjects. Falls back to the DATE_FORMAT_IN_EMAIL_SUBJECT FF until first saved. _(anulável)_ |
| `limit_recipients_to_users` | boolean |  | When enabled, only e-mail addresses of existing active users are accepted as recipients. _(anulável)_ |
| `report_minimum_interval` | integer |  | Minimum interval between report executions, in seconds. Values below 120 do not restrict schedules. Falls back to REPORT_MINIMUM_INTERVAL only before this setting has been saved. _(anulável)_ |

<a id="reportexecutionlogrestapi-get"></a>

## ReportExecutionLogRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `end_dttm` | string (date-time) |  |  _(anulável)_ |
| `error_message` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `scheduled_dttm` | string (date-time) | sim |  |
| `start_dttm` | string (date-time) |  |  _(anulável)_ |
| `state` | string | sim |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `value` | number |  |  _(anulável)_ |
| `value_row_json` | string |  |  _(anulável)_ |

<a id="reportexecutionlogrestapi-get-list"></a>

## ReportExecutionLogRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `end_dttm` | string (date-time) |  |  _(anulável)_ |
| `error_message` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `scheduled_dttm` | string (date-time) | sim |  |
| `start_dttm` | string (date-time) |  |  _(anulável)_ |
| `state` | string | sim |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `value` | number |  |  _(anulável)_ |
| `value_row_json` | string |  |  _(anulável)_ |

<a id="reportexecutionlogrestapi-post"></a>

## ReportExecutionLogRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="reportexecutionlogrestapi-put"></a>

## ReportExecutionLogRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="reportrecipient"></a>

## ReportRecipient

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `recipient_config_json` | [`ReportRecipientConfigJSON`](schemas.md#reportrecipientconfigjson) |  |  |
| `type` | string (enum: `Email`, `Slack`, `SlackV2`, `Webhook`, `Teams`) | sim | The recipient type, check spec for valid options |

<a id="reportrecipientconfigjson"></a>

## ReportRecipientConfigJSON

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `bccTarget` | string |  |  |
| `ccTarget` | string |  |  |
| `target` | string |  |  |

<a id="reportschedulerestapi-get"></a>

## ReportScheduleRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  |  _(anulável)_ |
| `chart` | [`ReportScheduleRestApi.get.Slice`](schemas.md#reportschedulerestapi-get-slice) |  |  |
| `context_markdown` | string |  |  _(anulável)_ |
| `creation_method` | string |  |  _(anulável)_ |
| `crontab` | string | sim |  |
| `custom_width` | integer |  |  _(anulável)_ |
| `dashboard` | [`ReportScheduleRestApi.get.Dashboard`](schemas.md#reportschedulerestapi-get-dashboard) |  |  |
| `database` | [`ReportScheduleRestApi.get.Database`](schemas.md#reportschedulerestapi-get-database) |  |  |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<[`ReportScheduleRestApi.get.Subject`](schemas.md#reportschedulerestapi-get-subject)> |  |  |
| `email_subject` | string |  |  _(anulável)_ |
| `extra` | object |  |  _(somente leitura)_ |
| `force_screenshot` | boolean |  |  _(anulável)_ |
| `grace_period` | integer |  |  _(anulável)_ |
| `id` | integer |  |  |
| `include_cta` | boolean |  |  _(anulável)_ |
| `last_eval_dttm` | string (date-time) |  |  _(anulável)_ |
| `last_state` | string |  |  _(anulável)_ |
| `last_value` | number |  |  _(anulável)_ |
| `last_value_row_json` | string |  |  _(anulável)_ |
| `log_retention` | integer |  |  _(anulável)_ |
| `name` | string | sim |  |
| `recipients` | array<[`ReportScheduleRestApi.get.ReportRecipients`](schemas.md#reportschedulerestapi-get-reportrecipients)> | sim |  |
| `report_format` | string |  |  _(anulável)_ |
| `retry_max_attempts` | integer |  |  |
| `retry_notify_owners` | boolean |  |  |
| `retry_notify_recipients` | boolean |  |  |
| `retry_on_failure` | boolean |  |  |
| `run_alert_query_as` | [`ReportScheduleRestApi.get.User`](schemas.md#reportschedulerestapi-get-user) |  |  |
| `run_alert_query_as_type` | string |  |  _(anulável)_ |
| `run_as` | [`ReportScheduleRestApi.get.User1`](schemas.md#reportschedulerestapi-get-user1) |  |  |
| `run_as_type` | string |  |  _(anulável)_ |
| `send_failed_reports` | boolean |  |  |
| `sql` | string |  |  _(anulável)_ |
| `timezone` | string |  |  |
| `type` | string | sim |  |
| `validator_config_json` | string |  |  _(anulável)_ |
| `validator_type` | string |  |  _(anulável)_ |
| `working_timeout` | integer |  |  _(anulável)_ |

<a id="reportschedulerestapi-get-dashboard"></a>

## ReportScheduleRestApi.get.Dashboard

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `dashboard_title` | string |  |  _(anulável)_ |
| `id` | integer |  |  |

<a id="reportschedulerestapi-get-database"></a>

## ReportScheduleRestApi.get.Database

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `database_name` | string | sim |  |
| `id` | integer |  |  |

<a id="reportschedulerestapi-get-reportrecipients"></a>

## ReportScheduleRestApi.get.ReportRecipients

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `recipient_config_json` | string |  |  _(anulável)_ |
| `type` | string | sim |  |

<a id="reportschedulerestapi-get-slice"></a>

## ReportScheduleRestApi.get.Slice

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `slice_name` | string |  |  _(anulável)_ |
| `viz_type` | string |  |  _(anulável)_ |

<a id="reportschedulerestapi-get-subject"></a>

## ReportScheduleRestApi.get.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="reportschedulerestapi-get-user"></a>

## ReportScheduleRestApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="reportschedulerestapi-get-user1"></a>

## ReportScheduleRestApi.get.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="reportschedulerestapi-get-list"></a>

## ReportScheduleRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  |  _(anulável)_ |
| `changed_by` | [`ReportScheduleRestApi.get_list.User`](schemas.md#reportschedulerestapi-get-list-user) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `chart_id` | object |  |  _(anulável, padrão: `null`)_ |
| `created_by` | [`ReportScheduleRestApi.get_list.User1`](schemas.md#reportschedulerestapi-get-list-user1) |  |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `creation_method` | string |  |  _(anulável)_ |
| `crontab` | string | sim |  |
| `crontab_humanized` | object |  |  _(somente leitura)_ |
| `dashboard_id` | object |  |  _(anulável, padrão: `null`)_ |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<[`ReportScheduleRestApi.get_list.Subject`](schemas.md#reportschedulerestapi-get-list-subject)> |  |  |
| `extra` | object |  |  _(somente leitura)_ |
| `id` | integer |  |  |
| `last_eval_dttm` | string (date-time) |  |  _(anulável)_ |
| `last_state` | string |  |  _(anulável)_ |
| `name` | string | sim |  |
| `recipients` | array<[`ReportScheduleRestApi.get_list.ReportRecipients`](schemas.md#reportschedulerestapi-get-list-reportrecipients)> | sim |  |
| `report_format` | string |  |  _(anulável)_ |
| `retry_max_attempts` | integer |  |  |
| `retry_notify_owners` | boolean |  |  |
| `retry_notify_recipients` | boolean |  |  |
| `retry_on_failure` | boolean |  |  |
| `run_as` | [`ReportScheduleRestApi.get_list.User2`](schemas.md#reportschedulerestapi-get-list-user2) |  |  |
| `run_as_type` | string |  |  _(anulável)_ |
| `send_failed_reports` | boolean |  |  |
| `timezone` | string |  |  |
| `type` | string | sim |  |

<a id="reportschedulerestapi-get-list-reportrecipients"></a>

## ReportScheduleRestApi.get_list.ReportRecipients

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `type` | string | sim |  |

<a id="reportschedulerestapi-get-list-subject"></a>

## ReportScheduleRestApi.get_list.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="reportschedulerestapi-get-list-user"></a>

## ReportScheduleRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="reportschedulerestapi-get-list-user1"></a>

## ReportScheduleRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="reportschedulerestapi-get-list-user2"></a>

## ReportScheduleRestApi.get_list.User2

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="reportschedulerestapi-post"></a>

## ReportScheduleRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  |  |
| `chart` | integer |  |  _(anulável)_ |
| `context_markdown` | string |  | Markdown description _(anulável)_ |
| `creation_method` |  (enum: `charts`, `dashboards`, `alerts_reports`) |  | Creation method is used to inform the frontend whether the report/alert was created in the dashboard, chart, or alerts and reports UI. |
| `crontab` | string | sim | A CRON expression.[Crontab Guru](https://crontab.guru/) is a helpful resource that can help you craft a CRON expression. |
| `custom_width` | integer |  | Custom width of the screenshot in pixels _(anulável)_ |
| `dashboard` | integer |  |  _(anulável)_ |
| `database` | integer |  |  |
| `description` | string |  | Use a nice description to give context to this Alert/Report _(anulável)_ |
| `editors` | array<oneOf(integer, object)> |  |  |
| `email_subject` | string |  | The report schedule subject line _(anulável)_ |
| `extra` | object |  |  |
| `force_screenshot` | boolean |  |  |
| `grace_period` | integer |  | Once an alert is triggered, how long, in seconds, before Superset nags you again. (in seconds) |
| `include_cta` | boolean |  | Whether to include the call-to-action link back to Superset (e.g. 'Explore in Superset') in the delivered notifications _(anulável)_ |
| `log_retention` | integer |  | How long to keep the logs around for this report (in days) |
| `name` | string | sim | The report schedule name. |
| `recipients` | array<[`ReportRecipient`](schemas.md#reportrecipient)> |  |  |
| `report_format` | string (enum: `PDF`, `PNG`, `CSV`, `XLSX`, `TEXT`, `NONE`) |  | Attachment format. NONE disables attachments for alerts and makes chart/dashboard optional. Omitted attachment settings are preserved on update. |
| `retry_max_attempts` | integer |  | Maximum number of retry attempts (1–10) _(padrão: `3`)_ |
| `retry_notify_owners` | boolean |  | Notify report owners on each retry attempt _(padrão: `true`)_ |
| `retry_notify_recipients` | boolean |  | Notify report recipients on each retry attempt _(padrão: `false`)_ |
| `retry_on_failure` | boolean |  | Enable automatic retries on report failure _(padrão: `false`)_ |
| `run_alert_query_as` | integer |  | ID of the user whose credentials are used when running the alert condition SQL query, useful when the audience of the alert does not have access to the database. Null inherits the content executor at execution time. _(anulável)_ |
| `run_alert_query_as_type` | string (enum: `fixed_user`, `None`) |  | Alert query executor type; null inherits run_as. _(anulável)_ |
| `run_as` | integer |  | ID of the user whose credentials (RBAC permissions, database OAuth2 tokens) are used when rendering the content (screenshot, PDF, CSV, XLSX or text). Admins can set any active user; non-admins can only set themselves. Onlyhonored when the ALERT_REPORT_DYNAMIC_EXECUTOR feature flag is enabled. Admins can set this and run_as_type to null to use ALERT_REPORTS_EXECUTORS. _(anulável)_ |
| `run_as_type` | string (enum: `fixed_user`, `None`) |  | Explicit executor type; fixed_user requires run_as. _(anulável)_ |
| `send_failed_reports` | boolean |  | Send the failed report to all recipients after retries are exhausted _(padrão: `false`)_ |
| `sql` | string |  | A SQL statement that defines whether the alert should get triggered or not. The query is expected to return either NULL or a number value. |
| `timezone` | string (enum: `Africa/Abidjan`, `Africa/Accra`, `Africa/Addis_Ababa`, `Africa/Algiers`, `Africa/Asmara`, `Africa/Asmera`, `Africa/Bamako`, `Africa/Bangui`, `Africa/Banjul`, `Africa/Bissau`, `Africa/Blantyre`, `Africa/Brazzaville`, …) |  | A timezone string that represents the location of the timezone. |
| `type` | string (enum: `Alert`, `Report`) | sim | The report schedule type |
| `validator_config_json` | [`ValidatorConfigJSON`](schemas.md#validatorconfigjson) |  |  |
| `validator_type` | string (enum: `not null`, `operator`) |  | Determines when to trigger alert based off value from alert query. Alerts will be triggered with these validator types: - Not Null - When the return value is Not NULL, Empty, or 0 - Operator - When `sql_return_value comparison_operator threshold` is True e.g. `50 <= 75`<br>Supports the comparison operators <, <=, >, >=, ==, and != |
| `working_timeout` | integer |  | If an alert is staled at a working state, how long until it's state is reset to error |

<a id="reportschedulerestapi-put"></a>

## ReportScheduleRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  |  |
| `chart` | integer |  |  _(anulável)_ |
| `context_markdown` | string |  | Markdown description _(anulável)_ |
| `creation_method` |  (enum: `charts`, `dashboards`, `alerts_reports`, `None`) |  | Creation method is used to inform the frontend whether the report/alert was created in the dashboard, chart, or alerts and reports UI. _(anulável)_ |
| `crontab` | string |  | A CRON expression.[Crontab Guru](https://crontab.guru/) is a helpful resource that can help you craft a CRON expression. |
| `custom_width` | integer |  | Custom width of the screenshot in pixels _(anulável)_ |
| `dashboard` | integer |  |  _(anulável)_ |
| `database` | integer |  |  _(anulável)_ |
| `description` | string |  | Use a nice description to give context to this Alert/Report _(anulável)_ |
| `editors` | array<oneOf(integer, object)> |  |  |
| `email_subject` | string |  | The report schedule subject line _(anulável)_ |
| `extra` | object |  |  |
| `force_screenshot` | boolean |  |  |
| `grace_period` | integer |  | Once an alert is triggered, how long, in seconds, before Superset nags you again. (in seconds) |
| `include_cta` | boolean |  | Whether to include the call-to-action link back to Superset (e.g. 'Explore in Superset') in the delivered notifications _(anulável)_ |
| `log_retention` | integer |  | How long to keep the logs around for this report (in days) |
| `name` | string |  | The report schedule name. |
| `recipients` | array<[`ReportRecipient`](schemas.md#reportrecipient)> |  |  |
| `report_format` | string (enum: `PDF`, `PNG`, `CSV`, `XLSX`, `TEXT`, `NONE`) |  | Attachment format. NONE disables attachments for alerts and makes chart/dashboard optional. Omitted attachment settings are preserved on update. |
| `retry_max_attempts` | integer |  | Maximum number of retry attempts (1–10) |
| `retry_notify_owners` | boolean |  | Notify report owners on each retry attempt |
| `retry_notify_recipients` | boolean |  | Notify report recipients on each retry attempt |
| `retry_on_failure` | boolean |  | Enable automatic retries on report failure |
| `run_alert_query_as` | integer |  | ID of the user whose credentials are used when running the alert condition SQL query, useful when the audience of the alert does not have access to the database. Null inherits the content executor at execution time. _(anulável)_ |
| `run_alert_query_as_type` | string (enum: `fixed_user`, `None`) |  | Alert query executor type; null inherits run_as. _(anulável)_ |
| `run_as` | integer |  | ID of the user whose credentials (RBAC permissions, database OAuth2 tokens) are used when rendering the content (screenshot, PDF, CSV, XLSX or text). Admins can set any active user; non-admins can only set themselves. Onlyhonored when the ALERT_REPORT_DYNAMIC_EXECUTOR feature flag is enabled. Admins can set this and run_as_type to null to use ALERT_REPORTS_EXECUTORS. _(anulável)_ |
| `run_as_type` | string (enum: `fixed_user`, `None`) |  | Explicit executor type; fixed_user requires run_as. _(anulável)_ |
| `send_failed_reports` | boolean |  | Send the failed report to all recipients after retries are exhausted |
| `sql` | string |  | A SQL statement that defines whether the alert should get triggered or not. The query is expected to return either NULL or a number value. _(anulável)_ |
| `timezone` | string (enum: `Africa/Abidjan`, `Africa/Accra`, `Africa/Addis_Ababa`, `Africa/Algiers`, `Africa/Asmara`, `Africa/Asmera`, `Africa/Bamako`, `Africa/Bangui`, `Africa/Banjul`, `Africa/Bissau`, `Africa/Blantyre`, `Africa/Brazzaville`, …) |  | A timezone string that represents the location of the timezone. |
| `type` | string (enum: `Alert`, `Report`) |  | The report schedule type |
| `validator_config_json` | [`ValidatorConfigJSON`](schemas.md#validatorconfigjson) |  |  |
| `validator_type` | string (enum: `not null`, `operator`, `None`) |  | Determines when to trigger alert based off value from alert query. Alerts will be triggered with these validator types: - Not Null - When the return value is Not NULL, Empty, or 0 - Operator - When `sql_return_value comparison_operator threshold` is True e.g. `50 <= 75`<br>Supports the comparison operators <, <=, >, >=, ==, and != _(anulável)_ |
| `working_timeout` | integer |  | If an alert is staled at a working state, how long until it's state is reset to error _(anulável)_ |

<a id="resource"></a>

## Resource

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | string | sim |  |
| `type` |  (enum: `dashboard`) | sim |  |

<a id="rlsfilter"></a>

## RlsFilter

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `clause` | string |  | RLS filter clause. _(anulável)_ |
| `filter_type` | string |  | RLS filter type. _(anulável)_ |
| `group_key` | string |  | RLS filter group key. _(anulável)_ |
| `id` | integer |  | RLS filter ID. |
| `inherited` | boolean |  | If the filter is inherited from underlying physical tables. _(padrão: `false`)_ |
| `name` | string |  | RLS filter name. |
| `roles` | array<[`RlsRole`](schemas.md#rlsrole)> |  | Roles associated with the RLS filter. _(padrão: `[]`)_ |

<a id="rlsrestapi-get"></a>

## RLSRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `clause` | string |  | clause_description |
| `description` | string |  | description_description |
| `filter_type` | string (enum: `Regular`, `Base`) |  | filter_type_description |
| `group_key` | string |  | group_key_description |
| `id` | integer |  | id_description |
| `name` | string |  | name_description |
| `subjects` | array<[`SubjectResponse`](schemas.md#subjectresponse)> |  |  |
| `tables` | array<[`Tables`](schemas.md#tables)> |  |  |

<a id="rlsrestapi-get-list"></a>

## RLSRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`User`](schemas.md#user) |  |  |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `clause` | string |  | clause_description |
| `description` | string |  | description_description |
| `filter_type` | string (enum: `Regular`, `Base`) |  | filter_type_description |
| `group_key` | string |  | group_key_description |
| `id` | integer |  | id_description |
| `name` | string |  | name_description |
| `subjects` | array<[`SubjectResponse`](schemas.md#subjectresponse)> |  |  |
| `tables` | array<[`Tables`](schemas.md#tables)> |  |  |

<a id="rlsrestapi-post"></a>

## RLSRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `clause` | string | sim | clause_description |
| `description` | string |  | description_description _(anulável)_ |
| `filter_type` | string (enum: `Regular`, `Base`) | sim | filter_type_description |
| `group_key` | string |  | group_key_description _(anulável)_ |
| `name` | string | sim | name_description |
| `subjects` | array<integer> |  | Subjects (users, roles, groups) associated with this RLS rule. For regular filters, the rule applies to these subjects. For base filters, these subjects are excluded from the filter. |
| `tables` | array<integer> | sim | tables_description |

<a id="rlsrestapi-put"></a>

## RLSRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `clause` | string |  | clause_description |
| `description` | string |  | description_description _(anulável)_ |
| `filter_type` | string (enum: `Regular`, `Base`) |  | filter_type_description |
| `group_key` | string |  | group_key_description _(anulável)_ |
| `name` | string |  | name_description |
| `subjects` | array<integer> |  | Subjects (users, roles, groups) associated with this RLS rule. For regular filters, the rule applies to these subjects. For base filters, these subjects are excluded from the filter. |
| `tables` | array<integer> |  | tables_description |

<a id="rlsrole"></a>

## RlsRole

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  | Role ID. |
| `name` | string |  | Role name. |

<a id="rlsrule"></a>

## RlsRule

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `clause` | string | sim |  |
| `dataset` | integer |  |  |

<a id="rolegroupputschema"></a>

## RoleGroupPutSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `group_ids` | array<integer> | sim | List of group ids |

<a id="rolepermissionlistschema"></a>

## RolePermissionListSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `permission_name` | string |  |  |
| `view_menu_name` | string |  |  |

<a id="rolepermissionpostschema"></a>

## RolePermissionPostSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `permission_view_menu_ids` | array<integer> | sim | List of permission view menu id |

<a id="roleresponseschema"></a>

## RoleResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `permission_ids` | array<integer> |  |  |
| `user_ids` | array<integer> |  |  |

<a id="rolesresponseschema"></a>

## RolesResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `count` | integer |  |  |
| `ids` | array<integer> |  |  |
| `result` | array<[`RoleResponseSchema`](schemas.md#roleresponseschema)> |  |  |

<a id="roleuserputschema"></a>

## RoleUserPutSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `user_ids` | array<integer> | sim | List of user ids |

<a id="savedqueryrestapi-get"></a>

## SavedQueryRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | string |  |  _(anulável)_ |
| `changed_by` | [`SavedQueryRestApi.get.User`](schemas.md#savedqueryrestapi-get-user) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`SavedQueryRestApi.get.User1`](schemas.md#savedqueryrestapi-get-user1) |  |  |
| `database` | [`SavedQueryRestApi.get.Database`](schemas.md#savedqueryrestapi-get-database) |  |  |
| `description` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `label` | string |  |  _(anulável)_ |
| `schema` | string |  |  _(anulável)_ |
| `sql` | string |  |  _(anulável)_ |
| `sql_tables` | object |  |  _(somente leitura)_ |
| `template_parameters` | string |  |  _(anulável)_ |

<a id="savedqueryrestapi-get-database"></a>

## SavedQueryRestApi.get.Database

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `database_name` | string | sim |  |
| `id` | integer |  |  |

<a id="savedqueryrestapi-get-user"></a>

## SavedQueryRestApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="savedqueryrestapi-get-user1"></a>

## SavedQueryRestApi.get.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="savedqueryrestapi-get-list"></a>

## SavedQueryRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | string |  |  _(anulável)_ |
| `changed_by` | [`SavedQueryRestApi.get_list.User`](schemas.md#savedqueryrestapi-get-list-user) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`SavedQueryRestApi.get_list.User1`](schemas.md#savedqueryrestapi-get-list-user1) |  |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `database` | [`SavedQueryRestApi.get_list.Database`](schemas.md#savedqueryrestapi-get-list-database) |  |  |
| `db_id` | object |  |  _(anulável, padrão: `null`)_ |
| `description` | string |  |  _(anulável)_ |
| `extra` | object |  |  _(somente leitura)_ |
| `id` | integer |  |  |
| `label` | string |  |  _(anulável)_ |
| `last_run_delta_humanized` | object |  |  _(somente leitura)_ |
| `rows` | integer |  |  _(anulável)_ |
| `schema` | string |  |  _(anulável)_ |
| `sql` | string |  |  _(anulável)_ |
| `sql_tables` | object |  |  _(somente leitura)_ |
| `tags` | array<[`SavedQueryRestApi.get_list.Tag`](schemas.md#savedqueryrestapi-get-list-tag)> |  |  |

<a id="savedqueryrestapi-get-list-database"></a>

## SavedQueryRestApi.get_list.Database

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `database_name` | string | sim |  |
| `id` | integer |  |  |

<a id="savedqueryrestapi-get-list-tag"></a>

## SavedQueryRestApi.get_list.Tag

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  _(anulável)_ |
| `type` |  (enum: `1`, `2`, `3`, `4`) |  |  |

<a id="savedqueryrestapi-get-list-user"></a>

## SavedQueryRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="savedqueryrestapi-get-list-user1"></a>

## SavedQueryRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="savedqueryrestapi-post"></a>

## SavedQueryRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | string |  |  _(anulável)_ |
| `db_id` | object |  |  _(anulável, padrão: `null`)_ |
| `description` | string |  |  _(anulável)_ |
| `extra_json` | string |  |  _(anulável)_ |
| `label` | string |  |  _(anulável)_ |
| `schema` | string |  |  _(anulável)_ |
| `sql` | string |  |  _(anulável)_ |
| `template_parameters` | string |  |  _(anulável)_ |

<a id="savedqueryrestapi-put"></a>

## SavedQueryRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | string |  |  _(anulável)_ |
| `db_id` | object |  |  _(anulável, padrão: `null`)_ |
| `description` | string |  |  _(anulável)_ |
| `extra_json` | string |  |  _(anulável)_ |
| `label` | string |  |  _(anulável)_ |
| `schema` | string |  |  _(anulável)_ |
| `sql` | string |  |  _(anulável)_ |
| `template_parameters` | string |  |  _(anulável)_ |

<a id="schemasresponseschema"></a>

## SchemasResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `result` | array<string> |  |  |

<a id="screenshot-query-schema"></a>

## screenshot_query_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `force` | boolean |  |  |
| `thumb_size` | array<integer> |  |  |
| `window_size` | array<integer> |  |  |

<a id="selectstarresponseschema"></a>

## SelectStarResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `result` | string |  | SQL select star |

<a id="semanticviewrestapi-get"></a>

## SemanticViewRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="semanticviewrestapi-get-list"></a>

## SemanticViewRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="semanticviewrestapi-post"></a>

## SemanticViewRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="semanticviewrestapi-put"></a>

## SemanticViewRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  |  _(anulável)_ |
| `description` | string |  |  _(anulável)_ |

<a id="slice"></a>

## Slice

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. |
| `certification_details` | string |  | Details of the certification. |
| `certified_by` | string |  | Person or group that has certified this dashboard. |
| `changed_on` | string (date-time) |  | Timestamp of the last modification. |
| `changed_on_humanized` | string |  | Timestamp of the last modification in human readable form. |
| `datasource` | string |  | Datasource identifier. |
| `description` | string |  | Slice description. |
| `description_markeddown` | string |  | Sanitized HTML version of the chart description. |
| `edit_url` | string |  | The URL for editing the slice. |
| `editors` | array<[`SubjectResponse`](schemas.md#subjectresponse)> |  | List of editors |
| `form_data` | object |  | Form data associated with the slice. |
| `is_managed_externally` | boolean |  | If the chart is managed outside externally. |
| `localized_name` | string |  | The slice name resolved for the viewer's locale (read-only). Falls back to slice_name when no translation applies. _(anulável, somente leitura)_ |
| `modified` | string |  | Last modification in human readable form. |
| `query_context` | object |  | The context associated with the query. |
| `slice_id` | integer |  | The slice ID. |
| `slice_name` | string |  | The slice name. |
| `slice_url` | string |  | The slice URL. |

<a id="sql-lab-get-results-schema"></a>

## sql_lab_get_results_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `key` | string | sim |  |

<a id="sqllabbootstrapdatabase"></a>

## SQLLabBootstrapDatabase

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `allow_ctas` | boolean |  |  |
| `allow_cvas` | boolean |  |  |
| `allow_dml` | boolean |  |  |
| `allow_file_upload` | boolean |  |  |
| `allow_multi_catalog` | boolean |  |  |
| `allow_run_async` | boolean |  |  |
| `allows_cost_estimate` | boolean |  |  _(anulável)_ |
| `allows_subquery` | boolean |  |  |
| `allows_virtual_table_explore` | boolean |  |  |
| `backend` | string |  | The database backend |
| `database_name` | string |  | The database name |
| `disable_data_preview` | boolean |  |  |
| `disable_drill_to_detail` | boolean |  |  |
| `engine_information` | allOf([`EngineInformation`](schemas.md#engineinformation)) |  | Dialect capabilities, including identifier_quote |
| `expose_in_sqllab` | boolean |  |  |
| `force_ctas_schema` | string |  |  _(anulável)_ |
| `id` | integer |  | The database id |

<a id="sqllabbootstrapschema"></a>

## SQLLabBootstrapSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active_tab` | [`TabState`](schemas.md#tabstate) |  |  |
| `databases` | object |  |  |
| `queries` | object |  |  |
| `tab_state_ids` | array<string> |  |  |

<a id="sqllabpermalinkschema"></a>

## SqlLabPermalinkSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `autorun` | boolean |  |  |
| `catalog` | string |  | The catalog name of the query _(anulável)_ |
| `dbId` | integer | sim | The id of the database |
| `name` | string | sim | The label of the editor tab |
| `schema` | string |  | The schema name of the query _(anulável)_ |
| `sql` | string | sim | SQL query text |
| `templateParams` | string |  | stringfied JSON string for template parameters _(anulável)_ |

<a id="stopqueryschema"></a>

## StopQuerySchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `client_id` | string | sim |  |

<a id="subjectresponse"></a>

## SubjectResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `img` | string |  |  |
| `label` | string |  |  |
| `secondary_label` | string |  |  |
| `type` | integer |  |  |

<a id="subjectrestapi-get"></a>

## SubjectRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  |  _(anulável)_ |
| `changed_by` | [`SubjectRestApi.get.User1`](schemas.md#subjectrestapi-get-user1) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `extra_search` | string |  |  _(anulável)_ |
| `group` | [`SubjectRestApi.get.Group`](schemas.md#subjectrestapi-get-group) |  |  |
| `group_id` | object |  |  _(anulável, padrão: `null`)_ |
| `id` | integer |  |  |
| `img` | object |  |  _(somente leitura)_ |
| `label` | string | sim |  |
| `role` | [`SubjectRestApi.get.Role`](schemas.md#subjectrestapi-get-role) |  |  |
| `role_id` | object |  |  _(anulável, padrão: `null`)_ |
| `secondary_label` | string |  |  _(anulável)_ |
| `type` | integer | sim |  |
| `user` | [`SubjectRestApi.get.User`](schemas.md#subjectrestapi-get-user) |  |  |
| `user_id` | object |  |  _(anulável, padrão: `null`)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="subjectrestapi-get-group"></a>

## SubjectRestApi.get.Group

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `label` | string |  |  _(anulável)_ |
| `name` | string | sim |  |

<a id="subjectrestapi-get-role"></a>

## SubjectRestApi.get.Role

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="subjectrestapi-get-user"></a>

## SubjectRestApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  |  _(anulável)_ |
| `email` | string | sim |  |
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |
| `username` | string | sim |  |

<a id="subjectrestapi-get-user1"></a>

## SubjectRestApi.get.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="subjectrestapi-get-list"></a>

## SubjectRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  |  _(anulável)_ |
| `changed_by` | [`SubjectRestApi.get_list.User`](schemas.md#subjectrestapi-get-list-user) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `extra_search` | string |  |  _(anulável)_ |
| `group_id` | object |  |  _(anulável, padrão: `null`)_ |
| `id` | integer |  |  |
| `img` | object |  |  _(somente leitura)_ |
| `label` | string | sim |  |
| `role_id` | object |  |  _(anulável, padrão: `null`)_ |
| `secondary_label` | string |  |  _(anulável)_ |
| `type` | integer | sim |  |
| `user_id` | object |  |  _(anulável, padrão: `null`)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="subjectrestapi-get-list-user"></a>

## SubjectRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="subjectrestapi-post"></a>

## SubjectRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="subjectrestapi-put"></a>

## SubjectRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="supersetgroupapi-get"></a>

## SupersetGroupApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `label` | string |  |  _(anulável)_ |
| `name` | string | sim |  |
| `roles` | array<[`SupersetGroupApi.get.Role`](schemas.md#supersetgroupapi-get-role)> |  |  |
| `users` | array<[`SupersetGroupApi.get.User`](schemas.md#supersetgroupapi-get-user)> |  |  |

<a id="supersetgroupapi-get-role"></a>

## SupersetGroupApi.get.Role

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="supersetgroupapi-get-user"></a>

## SupersetGroupApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `username` | string | sim |  |

<a id="supersetgroupapi-get-list"></a>

## SupersetGroupApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `label` | string |  |  _(anulável)_ |
| `name` | string | sim |  |
| `roles` | array<[`SupersetGroupApi.get_list.Role`](schemas.md#supersetgroupapi-get-list-role)> |  |  |
| `users` | array<[`SupersetGroupApi.get_list.User`](schemas.md#supersetgroupapi-get-list-user)> |  |  |

<a id="supersetgroupapi-get-list-role"></a>

## SupersetGroupApi.get_list.Role

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="supersetgroupapi-get-list-user"></a>

## SupersetGroupApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `username` | string | sim |  |

<a id="supersetgroupapi-post"></a>

## SupersetGroupApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  | Group description _(anulável)_ |
| `label` | string |  | Group label _(anulável)_ |
| `name` | string | sim | Group name |
| `roles` | array<integer> |  | Group roles |
| `users` | array<integer> |  | Group users |

<a id="supersetgroupapi-put"></a>

## SupersetGroupApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  | Group description _(anulável)_ |
| `label` | string |  | Group label _(anulável)_ |
| `name` | string |  | Group name |
| `roles` | array<integer> |  | Group roles |
| `users` | array<integer> |  | Group users |

<a id="supersetpermissionviewmenuapi-get"></a>

## SupersetPermissionViewMenuApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `permission` | [`SupersetPermissionViewMenuApi.get.Permission`](schemas.md#supersetpermissionviewmenuapi-get-permission) | sim |  |
| `view_menu` | [`SupersetPermissionViewMenuApi.get.ViewMenu`](schemas.md#supersetpermissionviewmenuapi-get-viewmenu) | sim |  |

<a id="supersetpermissionviewmenuapi-get-permission"></a>

## SupersetPermissionViewMenuApi.get.Permission

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `name` | string | sim |  |

<a id="supersetpermissionviewmenuapi-get-viewmenu"></a>

## SupersetPermissionViewMenuApi.get.ViewMenu

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `name` | string | sim |  |

<a id="supersetpermissionviewmenuapi-get-list"></a>

## SupersetPermissionViewMenuApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `permission` | [`SupersetPermissionViewMenuApi.get_list.Permission`](schemas.md#supersetpermissionviewmenuapi-get-list-permission) | sim |  |
| `view_menu` | [`SupersetPermissionViewMenuApi.get_list.ViewMenu`](schemas.md#supersetpermissionviewmenuapi-get-list-viewmenu) | sim |  |

<a id="supersetpermissionviewmenuapi-get-list-permission"></a>

## SupersetPermissionViewMenuApi.get_list.Permission

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `name` | string | sim |  |

<a id="supersetpermissionviewmenuapi-get-list-viewmenu"></a>

## SupersetPermissionViewMenuApi.get_list.ViewMenu

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `name` | string | sim |  |

<a id="supersetpermissionviewmenuapi-post"></a>

## SupersetPermissionViewMenuApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `permission_id` | object |  |  _(anulável, padrão: `null`)_ |
| `view_menu_id` | object |  |  _(anulável, padrão: `null`)_ |

<a id="supersetpermissionviewmenuapi-put"></a>

## SupersetPermissionViewMenuApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `permission_id` | object |  |  _(anulável, padrão: `null`)_ |
| `view_menu_id` | object |  |  _(anulável, padrão: `null`)_ |

<a id="supersetroleapi-get"></a>

## SupersetRoleApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="supersetroleapi-get-list"></a>

## SupersetRoleApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="supersetroleapi-post"></a>

## SupersetRoleApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `name` | string | sim |  |

<a id="supersetroleapi-put"></a>

## SupersetRoleApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `name` | string | sim |  |

<a id="supersetuserapi-get"></a>

## SupersetUserApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  |  _(anulável)_ |
| `changed_by` | [`SupersetUserApi.get.User1`](schemas.md#supersetuserapi-get-user1) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `created_by` | [`SupersetUserApi.get.User`](schemas.md#supersetuserapi-get-user) |  |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `email` | string | sim |  |
| `fail_login_count` | integer |  |  _(anulável)_ |
| `first_name` | string | sim |  |
| `groups` | array<[`SupersetUserApi.get.Group`](schemas.md#supersetuserapi-get-group)> |  |  |
| `id` | integer |  |  |
| `last_login` | string (date-time) |  |  _(anulável)_ |
| `last_name` | string | sim |  |
| `login_count` | integer |  |  _(anulável)_ |
| `roles` | array<[`SupersetUserApi.get.Role`](schemas.md#supersetuserapi-get-role)> |  |  |
| `username` | string | sim |  |

<a id="supersetuserapi-get-group"></a>

## SupersetUserApi.get.Group

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `label` | string |  |  _(anulável)_ |
| `name` | string | sim |  |

<a id="supersetuserapi-get-role"></a>

## SupersetUserApi.get.Role

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="supersetuserapi-get-user"></a>

## SupersetUserApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="supersetuserapi-get-user1"></a>

## SupersetUserApi.get.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="supersetuserapi-get-list"></a>

## SupersetUserApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  |  _(anulável)_ |
| `changed_by` | [`SupersetUserApi.get_list.User1`](schemas.md#supersetuserapi-get-list-user1) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `created_by` | [`SupersetUserApi.get_list.User`](schemas.md#supersetuserapi-get-list-user) |  |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `email` | string | sim |  |
| `fail_login_count` | integer |  |  _(anulável)_ |
| `first_name` | string | sim |  |
| `groups` | array<[`SupersetUserApi.get_list.Group`](schemas.md#supersetuserapi-get-list-group)> |  |  |
| `id` | integer |  |  |
| `last_login` | string (date-time) |  |  _(anulável)_ |
| `last_name` | string | sim |  |
| `login_count` | integer |  |  _(anulável)_ |
| `roles` | array<[`SupersetUserApi.get_list.Role`](schemas.md#supersetuserapi-get-list-role)> |  |  |
| `username` | string | sim |  |

<a id="supersetuserapi-get-list-group"></a>

## SupersetUserApi.get_list.Group

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `label` | string |  |  _(anulável)_ |
| `name` | string | sim |  |

<a id="supersetuserapi-get-list-role"></a>

## SupersetUserApi.get_list.Role

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="supersetuserapi-get-list-user"></a>

## SupersetUserApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="supersetuserapi-get-list-user1"></a>

## SupersetUserApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="supersetuserapi-post"></a>

## SupersetUserApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  | Is user active?It's not a good policy to remove a user, just make it inactive |
| `email` | string | sim | The user's email |
| `first_name` | string | sim | The user's first name |
| `groups` | array<integer> |  | The user's roles |
| `last_name` | string | sim | The user's last name |
| `password` | string | sim | The user's password for authentication |
| `roles` | array<integer> |  | The user's roles |
| `username` | string | sim | The user's username |

<a id="supersetuserapi-put"></a>

## SupersetUserApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  | Is user active?It's not a good policy to remove a user, just make it inactive |
| `email` | string |  | The user's email |
| `first_name` | string |  | The user's first name |
| `groups` | array<integer> |  | The user's roles |
| `last_name` | string |  | The user's last name |
| `password` | string |  | The user's password for authentication |
| `roles` | array<integer> |  | The user's roles |
| `username` | string |  | The user's username |

<a id="tab"></a>

## Tab

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `children` | array<[`Tab`](schemas.md#tab)> |  |  |
| `parents` | array<string> |  |  |
| `title` | string |  |  |
| `value` | string |  |  |

<a id="table"></a>

## Table

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `database_id` | integer |  |  |
| `description` | string |  |  |
| `expanded` | boolean |  |  |
| `id` | integer |  |  |
| `schema` | string |  |  |
| `tab_state_id` | integer |  |  |
| `table` | string |  |  |

<a id="tableextrametadataresponseschema"></a>

## TableExtraMetadataResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `clustering` | object |  |  |
| `metadata` | object |  |  |
| `partitions` | object |  |  |

<a id="tablemetadatacolumnsresponse"></a>

## TableMetadataColumnsResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `duplicates_constraint` | string |  |  |
| `keys` | array<string> |  |  |
| `longType` | string |  | The actual backend long type for the column |
| `name` | string |  | The column name |
| `type` | string |  | The column type |

<a id="tablemetadataforeignkeysindexesresponse"></a>

## TableMetadataForeignKeysIndexesResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `column_names` | array<string> |  |  |
| `name` | string |  | The name of the foreign key or index |
| `options` | [`TableMetadataOptionsResponse`](schemas.md#tablemetadataoptionsresponse) |  |  |
| `referred_columns` | array<string> |  |  |
| `referred_schema` | string |  |  |
| `referred_table` | string |  |  |
| `type` | string |  |  |

<a id="tablemetadataoptionsresponse"></a>

## TableMetadataOptionsResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `deferrable` | boolean |  |  |
| `initially` | boolean |  |  |
| `match` | boolean |  |  |
| `ondelete` | boolean |  |  |
| `onupdate` | boolean |  |  |

<a id="tablemetadataprimarykeyresponse"></a>

## TableMetadataPrimaryKeyResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `column_names` | array<string> |  |  |
| `name` | string |  | The primary key index name |
| `type` | string |  |  |

<a id="tablemetadataresponseschema"></a>

## TableMetadataResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `columns` | array<[`TableMetadataColumnsResponse`](schemas.md#tablemetadatacolumnsresponse)> |  | A list of columns and their metadata |
| `foreignKeys` | array<[`TableMetadataForeignKeysIndexesResponse`](schemas.md#tablemetadataforeignkeysindexesresponse)> |  | A list of foreign keys and their metadata |
| `indexes` | array<[`TableMetadataForeignKeysIndexesResponse`](schemas.md#tablemetadataforeignkeysindexesresponse)> |  | A list of indexes and their metadata |
| `name` | string |  | The name of the table |
| `primaryKey` | allOf([`TableMetadataPrimaryKeyResponse`](schemas.md#tablemetadataprimarykeyresponse)) |  | Primary keys metadata |
| `selectStar` | string |  | SQL select star |

<a id="tables"></a>

## Tables

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `schema` | string |  |  |
| `table_name` | string |  |  |

<a id="tabspayloadschema"></a>

## TabsPayloadSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `all_tabs` | object |  |  |
| `tab_tree` | array<[`Tab`](schemas.md#tab)> |  |  |

<a id="tabstate"></a>

## TabState

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `active` | boolean |  |  |
| `autorun` | boolean |  |  |
| `database_id` | integer |  |  |
| `extra_json` | object |  |  |
| `hide_left_bar` | boolean |  |  |
| `id` | string |  |  |
| `label` | string |  |  |
| `latest_query` | [`QueryResult`](schemas.md#queryresult) |  |  |
| `query_limit` | integer |  |  |
| `saved_query` | object |  |  _(anulável)_ |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `table_schemas` | array<[`Table`](schemas.md#table)> |  |  |
| `user_id` | integer |  |  |

<a id="tag"></a>

## Tag

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` |  (enum: `1`, `2`, `3`, `4`) |  |  |

<a id="tag1"></a>

## Tag1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` |  (enum: `1`, `2`, `3`, `4`) |  |  |

<a id="taggedobjectentityresponseschema"></a>

## TaggedObjectEntityResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_on` | string (date-time) |  |  |
| `created_by` | [`User`](schemas.md#user) |  |  |
| `creator` | string |  |  |
| `editors` | array<[`SubjectResponse`](schemas.md#subjectresponse)> |  |  |
| `id` | integer |  |  |
| `name` | string |  |  |
| `tags` | array<[`TagGetResponseSchema`](schemas.md#taggetresponseschema)> |  |  |
| `type` | string |  |  |
| `url` | string |  |  |

<a id="taggetresponseschema"></a>

## TagGetResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` | string |  |  |

<a id="tagobject"></a>

## TagObject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  |  _(anulável)_ |
| `name` | string |  |  |
| `objects_to_tag` | array<object> |  | Objects to tag |

<a id="tagpostbulkresponseobject"></a>

## TagPostBulkResponseObject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `objects_skipped` | array<object> |  | Objects to tag |
| `objects_tagged` | array<object> |  | Objects to tag |

<a id="tagpostbulkresponseschema"></a>

## TagPostBulkResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `result` | [`TagPostBulkResponseObject`](schemas.md#tagpostbulkresponseobject) |  |  |

<a id="tagpostbulkschema"></a>

## TagPostBulkSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `tags` | array<[`TagObject`](schemas.md#tagobject)> |  |  |

<a id="tagrestapi-get"></a>

## TagRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`TagRestApi.get.User`](schemas.md#tagrestapi-get-user) |  |  |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`TagRestApi.get.User1`](schemas.md#tagrestapi-get-user1) |  |  |
| `created_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `description` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `name` | string |  |  _(anulável)_ |
| `type` |  (enum: `1`, `2`, `3`, `4`) |  |  |

<a id="tagrestapi-get-user"></a>

## TagRestApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="tagrestapi-get-user1"></a>

## TagRestApi.get.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="tagrestapi-get-list"></a>

## TagRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`TagRestApi.get_list.User`](schemas.md#tagrestapi-get-list-user) |  |  |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`TagRestApi.get_list.User1`](schemas.md#tagrestapi-get-list-user1) |  |  |
| `created_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `description` | string |  |  _(anulável)_ |
| `id` | integer |  |  |
| `name` | string |  |  _(anulável)_ |
| `type` |  (enum: `1`, `2`, `3`, `4`) |  |  |

<a id="tagrestapi-get-list-user"></a>

## TagRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="tagrestapi-get-list-user1"></a>

## TagRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `last_name` | string | sim |  |

<a id="tagrestapi-post"></a>

## TagRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  |  _(anulável)_ |
| `name` | string |  |  |
| `objects_to_tag` | array<object> |  | Objects to tag |

<a id="tagrestapi-put"></a>

## TagRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  |  _(anulável)_ |
| `name` | string |  |  |
| `objects_to_tag` | array<object> |  | Objects to tag |

<a id="temporarycachepostschema"></a>

## TemporaryCachePostSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `value` | string | sim | Any type of JSON supported text. |

<a id="temporarycacheputschema"></a>

## TemporaryCachePutSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `value` | string | sim | Any type of JSON supported text. |

<a id="theme"></a>

## Theme

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `json_data` | string |  |  |
| `theme_name` | string |  |  |

<a id="themerestapi-get"></a>

## ThemeRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`ThemeRestApi.get.User`](schemas.md#themerestapi-get-user) |  |  |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`ThemeRestApi.get.User1`](schemas.md#themerestapi-get-user1) |  |  |
| `editors` | array<[`ThemeRestApi.get.Subject`](schemas.md#themerestapi-get-subject)> |  |  |
| `id` | integer |  |  |
| `is_system` | boolean |  |  |
| `is_system_dark` | boolean |  |  |
| `is_system_default` | boolean |  |  |
| `json_data` | string |  |  _(anulável)_ |
| `theme_name` | string |  |  _(anulável)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="themerestapi-get-subject"></a>

## ThemeRestApi.get.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="themerestapi-get-user"></a>

## ThemeRestApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="themerestapi-get-user1"></a>

## ThemeRestApi.get.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="themerestapi-get-list"></a>

## ThemeRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`ThemeRestApi.get_list.User`](schemas.md#themerestapi-get-list-user) |  |  |
| `changed_by_name` | object |  |  _(somente leitura)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`ThemeRestApi.get_list.User1`](schemas.md#themerestapi-get-list-user1) |  |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `editors` | array<[`ThemeRestApi.get_list.Subject`](schemas.md#themerestapi-get-list-subject)> |  |  |
| `id` | integer |  |  |
| `is_system` | boolean |  |  |
| `is_system_dark` | boolean |  |  |
| `is_system_default` | boolean |  |  |
| `json_data` | string |  |  _(anulável)_ |
| `theme_name` | string |  |  _(anulável)_ |
| `uuid` | string (uuid) |  |  _(anulável)_ |

<a id="themerestapi-get-list-subject"></a>

## ThemeRestApi.get_list.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="themerestapi-get-list-user"></a>

## ThemeRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="themerestapi-get-list-user1"></a>

## ThemeRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="themerestapi-post"></a>

## ThemeRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `editors` | array<integer> |  |  |
| `json_data` | string | sim |  |
| `theme_name` | string | sim |  |

<a id="themerestapi-put"></a>

## ThemeRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `editors` | array<integer> |  |  |
| `json_data` | string | sim |  |
| `theme_name` | string | sim |  |

<a id="thumbnail-query-schema"></a>

## thumbnail_query_schema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `force` | boolean |  |  |

<a id="uploadfilemetadata"></a>

## UploadFileMetadata

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `items` | array<[`UploadFileMetadataItem`](schemas.md#uploadfilemetadataitem)> |  |  |

<a id="uploadfilemetadataitem"></a>

## UploadFileMetadataItem

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `column_names` | array<string> |  | A list of columns names in the sheet |
| `sheet_name` | string |  | The name of the sheet |

<a id="uploadfilemetadatapostschema"></a>

## UploadFileMetadataPostSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `delimiter` | string |  | The character used to separate values in the CSV file (e.g., a comma, semicolon, or tab). |
| `file` | string (binary) | sim | The file to upload |
| `header_row` | integer |  | Row containing the headers to use as column names(0 is first line of data). Leave empty if there is no header row. |
| `type` |  (enum: `csv`, `excel`, `columnar`) | sim | File type to upload |

<a id="uploadpostschema"></a>

## UploadPostSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `already_exists` | string (enum: `fail`, `replace`, `append`) |  | What to do if the table already exists accepts: fail, replace, append _(padrão: `"fail"`)_ |
| `column_data_types` | string |  | [CSV only] A dictionary with column names and their data types if you need to change the defaults. Example: {'user_id':'int'}. Check Python Pandas library for supported data types |
| `column_dates` | array<string> |  | [CSV and Excel only] A list of column names that should be parsed as dates. Example: date,timestamp |
| `columns_read` | array<string> |  | A List of the column names that should be read |
| `dataframe_index` | boolean |  | Write dataframe index as a column. |
| `day_first` | boolean |  | [CSV only] DD/MM format dates, international and European format |
| `decimal_character` | string |  | [CSV and Excel only] Character to recognize as decimal point. Default is '.' |
| `delimiter` | string |  | [CSV only] The character used to separate values in the CSV file (e.g., a comma, semicolon, or tab). |
| `file` | string (text/csv) | sim | The file to upload |
| `header_row` | integer |  | [CSV and Excel only] Row containing the headers to use as column names (0 is first line of data). Leave empty if there is no header row. |
| `index_column` | string |  | [CSV and Excel only] Column to use as the row labels of the dataframe. Leave empty if no index column |
| `index_label` | string |  | Index label for index column. |
| `null_values` | array<string> |  | [CSV and Excel only] A list of strings that should be treated as null. Examples: '' for empty strings, 'None', 'N/A', Warning: Hive database supports only a single value |
| `rows_to_read` | integer |  | [CSV and Excel only] Number of rows to read from the file. If None, reads all rows. _(anulável)_ |
| `schema` | string |  | The schema to upload the data file to. |
| `sheet_name` | string |  | [Excel only]] Strings used for sheet names (default is the first sheet). |
| `skip_blank_lines` | boolean |  | [CSV only] Skip blank lines in the CSV file. |
| `skip_initial_space` | boolean |  | [CSV only] Skip spaces after delimiter. |
| `skip_rows` | integer |  | [CSV and Excel only] Number of rows to skip at start of file. |
| `table_name` | string | sim | The name of the table to be created/appended |
| `type` |  (enum: `csv`, `excel`, `columnar`) | sim | File type to upload |

<a id="user"></a>

## User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string |  |  |
| `id` | integer |  |  |
| `last_name` | string |  |  |

<a id="user1"></a>

## User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string |  |  |
| `id` | integer |  |  |
| `last_name` | string |  |  |
| `username` | string |  |  |

<a id="user2"></a>

## User2

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `attributes` | object |  |  _(anulável)_ |
| `first_name` | string |  |  |
| `last_name` | string |  |  |
| `username` | string |  |  |

<a id="usergroup"></a>

## UserGroup

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |

<a id="userregistrationsrestapi-get"></a>

## UserRegistrationsRestAPI.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="userregistrationsrestapi-get-list"></a>

## UserRegistrationsRestAPI.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `email` | string | sim |  |
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |
| `registration_date` | string (date-time) |  |  _(anulável)_ |
| `username` | string | sim |  |

<a id="userregistrationsrestapi-post"></a>

## UserRegistrationsRestAPI.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="userregistrationsrestapi-put"></a>

## UserRegistrationsRestAPI.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |

<a id="userresponseschema"></a>

## UserResponseSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `email` | string |  |  |
| `first_name` | string |  |  |
| `groups` | array<[`UserGroup`](schemas.md#usergroup)> |  |  |
| `id` | integer |  |  |
| `is_active` | boolean |  |  |
| `is_anonymous` | boolean |  |  |
| `last_name` | string |  |  |
| `login_count` | integer |  |  |
| `username` | string |  |  |

<a id="validatesqlrequest"></a>

## ValidateSQLRequest

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `catalog` | string |  |  _(anulável)_ |
| `schema` | string |  |  _(anulável)_ |
| `sql` | string | sim | SQL statement to validate |
| `template_params` | object |  |  _(anulável)_ |

<a id="validatesqlresponse"></a>

## ValidateSQLResponse

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `end_column` | integer |  |  |
| `line_number` | integer |  |  |
| `message` | string |  |  |
| `start_column` | integer |  |  |

<a id="validatorconfigjson"></a>

## ValidatorConfigJSON

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `op` | string (enum: `<`, `<=`, `>`, `>=`, `==`, `!=`) |  | The operation to compare with a threshold to apply to the SQL output |
| `threshold` | number |  |  |

<a id="versionchangedby"></a>

## VersionChangedBy

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string |  |  |
| `id` | integer |  |  |
| `last_name` | string |  |  |

<a id="versionchangerecord"></a>

## VersionChangeRecord

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `from_value` | object |  | Value at path before the save; null when the field did not exist. _(anulável)_ |
| `kind` | string |  | Semantic category of the change. First-class values in V1: 'filter', 'metric', 'dimension', 'column', 'chart', 'time_range', 'color_palette'. Falls back to 'field' for generic scalar changes that don't map to a named kind. |
| `operation` | string |  | The verb for this change: 'add', 'remove', 'move', 'edit', 'update' (a collapsed-summary record for a field whose per-leaf changes exceeded the cap), or 'announce' (a synthetic headline record). Surfaced explicitly so consumers need not infer the verb from from_value/to_value null-tests — 'move' in particular cannot be derived that way. |
| `path` | object |  | Array of segments locating the change in the entity's state. Example: ['params', 'adhoc_filters', 'country']. |
| `to_value` | object |  | Value at path after the save; null when the field was removed. _(anulável)_ |

<a id="versionlistitemschema"></a>

## VersionListItemSchema

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | allOf([`VersionChangedBy`](schemas.md#versionchangedby)) |  | User who produced the version, or null when the commit had no authenticated Flask user (CLI, Celery, import). _(anulável)_ |
| `changes` | array<[`VersionChangeRecord`](schemas.md#versionchangerecord)> |  | Structured diff records describing the atomic field-level changes at this version, ordered by emission sequence. Empty for baseline (op=0) transactions per spec M4. |
| `issued_at` | string (date-time) |  | UTC timestamp of the commit that produced the row |
| `operation_type` | string |  | One of 'baseline', 'update', or 'delete', derived from the Continuum integer constant. Restore is not a distinct operation_type: a restore surfaces as 'update' carrying ``action_kind='restore'`` (see ACTIVITY_ACTION_KINDS). |
| `transaction_id` | integer |  | Underlying Continuum transaction id |
| `version_number` | integer |  | 0-based position in the history, oldest first |
| `version_uuid` | string (uuid) |  | Deterministic UUIDv5 derived from the entity UUID and the Continuum transaction id — stable across replicas and retention pruning. The handle accepted by the get/restore version endpoints. |

<a id="viewmenuapi-get"></a>

## ViewMenuApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="viewmenuapi-get-list"></a>

## ViewMenuApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | sim |  |

<a id="viewmenuapi-post"></a>

## ViewMenuApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `name` | string | sim |  |

<a id="viewmenuapi-put"></a>

## ViewMenuApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `name` | string | sim |  |

<a id="widgetrestapi-get"></a>

## WidgetRestApi.get

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`WidgetRestApi.get.User1`](schemas.md#widgetrestapi-get-user1) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`WidgetRestApi.get.User`](schemas.md#widgetrestapi-get-user) |  |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `created_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<[`WidgetRestApi.get.Subject`](schemas.md#widgetrestapi-get-subject)> |  |  |
| `id` | integer |  |  |
| `name` | string | sim |  |
| `props` | object |  |  |
| `revision` | integer |  |  |
| `schema_version` | integer |  |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<[`WidgetRestApi.get.Subject1`](schemas.md#widgetrestapi-get-subject1)> |  |  |
| `widget_type` | string | sim |  |

<a id="widgetrestapi-get-subject"></a>

## WidgetRestApi.get.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="widgetrestapi-get-subject1"></a>

## WidgetRestApi.get.Subject1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="widgetrestapi-get-user"></a>

## WidgetRestApi.get.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="widgetrestapi-get-user1"></a>

## WidgetRestApi.get.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="widgetrestapi-get-list"></a>

## WidgetRestApi.get_list

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `changed_by` | [`WidgetRestApi.get_list.User1`](schemas.md#widgetrestapi-get-list-user1) |  |  |
| `changed_on` | string (date-time) |  |  _(anulável)_ |
| `changed_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `created_by` | [`WidgetRestApi.get_list.User`](schemas.md#widgetrestapi-get-list-user) |  |  |
| `created_on` | string (date-time) |  |  _(anulável)_ |
| `created_on_delta_humanized` | object |  |  _(somente leitura)_ |
| `description` | string |  |  _(anulável)_ |
| `editors` | array<[`WidgetRestApi.get_list.Subject`](schemas.md#widgetrestapi-get-list-subject)> |  |  |
| `id` | integer |  |  |
| `name` | string | sim |  |
| `props` | object |  |  |
| `revision` | integer |  |  |
| `schema_version` | integer |  |  |
| `uuid` | string (uuid) |  |  _(anulável)_ |
| `viewers` | array<[`WidgetRestApi.get_list.Subject1`](schemas.md#widgetrestapi-get-list-subject1)> |  |  |
| `widget_type` | string | sim |  |

<a id="widgetrestapi-get-list-subject"></a>

## WidgetRestApi.get_list.Subject

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="widgetrestapi-get-list-subject1"></a>

## WidgetRestApi.get_list.Subject1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | sim |  |
| `type` | integer | sim |  |

<a id="widgetrestapi-get-list-user"></a>

## WidgetRestApi.get_list.User

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="widgetrestapi-get-list-user1"></a>

## WidgetRestApi.get_list.User1

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `first_name` | string | sim |  |
| `id` | integer |  |  |
| `last_name` | string | sim |  |

<a id="widgetrestapi-post"></a>

## WidgetRestApi.post

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  | What the widget shows, its business meaning and any caveats. Agents read it to understand the widget without loading its full configuration. _(anulável)_ |
| `editors` | array<integer> |  | A list of subject IDs (users, roles, or groups) that can alter the widget. |
| `name` | string | sim | The display name of the widget. |
| `props` | object |  | The widget's type-specific values, as a JSON object. |
| `schema_version` | integer |  | The version of the widget's schema that the props conform to. _(anulável, padrão: `null`)_ |
| `viewers` | array<integer> |  | A list of subject IDs (users, roles, or groups) that can view the widget. |
| `widget_type` | string | sim | The namespaced id of the registered widget this is an instance of. |

<a id="widgetrestapi-put"></a>

## WidgetRestApi.put

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `description` | string |  | What the widget shows, its business meaning and any caveats. Agents read it to understand the widget without loading its full configuration. _(anulável)_ |
| `editors` | array<integer> |  | A list of subject IDs (users, roles, or groups) that can alter the widget. |
| `name` | string |  | The display name of the widget. |
| `props` | object |  | The widget's type-specific values, as a JSON object. |
| `schema_version` | integer |  | The version of the widget's schema that the props conform to. |
| `viewers` | array<integer> |  | A list of subject IDs (users, roles, or groups) that can view the widget. |

