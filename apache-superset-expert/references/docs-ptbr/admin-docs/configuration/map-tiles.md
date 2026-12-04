<a id="map-tiles"></a>

# Tiles de mapa

O Superset usa tiles do OSM e do Mapbox por padrão. O OSM é gratuito, mas você ainda precisa definir a MAPBOX_API_KEY se quiser usar mapas do Mapbox.

<a id="setting-map-tiles"></a>

## Configurando os tiles de mapa

Os tiles de mapa podem ser definidos com `DECKGL_BASE_MAP` no seu `superset_config.py` ou `superset_config_docker.py`.
Para adicionar seus próprios tiles, use o formato a seguir.

```python
DECKGL_BASE_MAP = [
    ['tile://https://your_personal_url/{z}/{x}/{y}.png', 'MyTile']
]
```

URLs de tiles do OpenStreetMap podem ser adicionadas sem prefixo.

```python
DECKGL_BASE_MAP = [
    ['https://c.tile.openstreetmap.org/{z}/{x}/{y}.png', 'OpenStreetMap']
]
```

A [Yandex Tiles API](https://yandex.ru/maps-api/docs/tiles-api/request.html) pode ser usada como provedor de tiles customizado. A URL precisa incluir a `apikey` do [Yandex Developer Dashboard](https://developer.tech.yandex.ru/services), as coordenadas do tile (`x`, `y` e `z`) e os parâmetros de camada de mapa exigidos.

```python
DECKGL_BASE_MAP = [
    [
        "tile://https://tiles.api-maps.yandex.ru/v1/tiles/"
        "?apikey=YOUR_YANDEX_API_KEY"
        "&lang=ru_RU"
        "&x={x}&y={y}&z={z}"
        "&l=map"
        "&projection=web_mercator"
        "&maptype=map",
        "Yandex Maps - Web Mercator",
    ],
    [
        "tile://https://tiles.api-maps.yandex.ru/v1/tiles/"
        "?apikey=YOUR_YANDEX_API_KEY"
        "&lang=ru_RU"
        "&x={x}&y={y}&z={z}"
        "&l=map"
        "&projection=wgs84_mercator"
        "&maptype=map",
        "Yandex Maps - WGS84 Mercator",
    ],
]
```

Os valores padrão são:

```python
DECKGL_BASE_MAP = [
    ['https://tile.openstreetmap.org/{z}/{x}/{y}.png', 'Streets (OSM)'],
    ['https://tile.osm.ch/osm-swiss-style/{z}/{x}/{y}.png', 'Topography (OSM)'],
    ['mapbox://styles/mapbox/streets-v9', 'Streets'],
    ['mapbox://styles/mapbox/dark-v9', 'Dark'],
    ['mapbox://styles/mapbox/light-v9', 'Light'],
    ['mapbox://styles/mapbox/satellite-streets-v9', 'Satellite Streets'],
    ['mapbox://styles/mapbox/satellite-v9', 'Satellite'],
    ['mapbox://styles/mapbox/outdoors-v9', 'Outdoors'],
]
```

É possível definir só o Mapbox removendo os tiles do OSM, e vice-versa.

> **Atenção:** definir `DECKGL_BASE_MAP` sobrescreve os valores padrão.

Depois de definir os tiles, configure-os nestas variáveis:

- `CORS_OPTIONS`
- `connect-src` das variáveis `TALISMAN_CONFIG` e `TALISMAN_CONFIG_DEV`.

```python
ENABLE_CORS = True
CORS_OPTIONS: dict[Any, Any] = {
    "origins": [
        "https://tile.openstreetmap.org",
        "https://tile.osm.ch",
        "https://your_personal_url/{z}/{x}/{y}.png",
        "https://tiles.api-maps.yandex.ru",
    ]
}

.
.

TALISMAN_CONFIG = {
    "content_security_policy": {
        ...
        "connect-src": [
            "'self'",
            "https://api.mapbox.com",
            "https://events.mapbox.com",
            "https://tile.openstreetmap.org",
            "https://tile.osm.ch",
            "https://your_personal_url/{z}/{x}/{y}.png",
            "https://tiles.api-maps.yandex.ru",
        ],
        ...
}
```
