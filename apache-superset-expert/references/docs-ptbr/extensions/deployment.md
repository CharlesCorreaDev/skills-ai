<a id="deployment"></a>

# Deploy

Depois que uma extensão foi desenvolvida, o processo de deploy consiste em empacotá-la e enviá-la para a aplicação hospedeira.

O empacotamento é feito pelo comando `superset-extensions bundle`, que:

1. Constrói os assets de frontend com Webpack (com configuração de Module Federation).
2. Coleta os arquivos-fonte Python do backend e todos os recursos necessários.
3. Gera um `manifest.json` com metadados de build, incluindo o conteúdo do `extension.json` e referências aos assets construídos.
4. Empacota tudo em um arquivo `.supx` (um zip com a estrutura específica exigida pelo Superset).

Para implantar uma extensão, coloque o arquivo `.supx` no diretório de extensões configurado em `EXTENSIONS_PATH` no seu `superset_config.py`:

```python
EXTENSIONS_PATH = "/path/to/extensions"
```

Durante a inicialização da aplicação, o Superset descobre e carrega automaticamente todos os arquivos `.supx` desse diretório:

1. Varre o diretório configurado em busca de arquivos `.supx`.
2. Valida se cada arquivo é um zip com formato correto.
3. Extrai e valida o manifesto e os metadados da extensão.
4. Carrega a extensão, deixando-a disponível para uso.

Essa abordagem baseada em arquivos simplifica o deploy em ambientes conteinerizados e permite versionar as extensões junto com a configuração de infraestrutura.
