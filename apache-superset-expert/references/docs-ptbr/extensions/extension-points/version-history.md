# Histórico de versões (rodapé do painel)

Este ponto de extensão é uma sobrescrita de UI (UI override), e não uma contribuição `.supx`.

A sobrescrita de UI opcional `versionHistory.panel.footer` adiciona conteúdo ao final
do painel de histórico de versões de gráficos e dashboards, depois do histórico, do estado vazio,
da paginação e do aviso de truncamento. Sem um componente registrado, o painel fica
inalterado. O componente recebe `entityType: 'chart' | 'dashboard'` e pode
retornar `null` quando não tiver nada a exibir. O padding do slot continua sendo
renderizado sempre que houver um componente registrado, mesmo que ele retorne `null`. O
rodapé também centraliza o conteúdo com `text-align: center`.

Registre o componente por meio de `getExtensionsRegistry()` de `@superset-ui/core`
no build de frontend da própria instalação, por exemplo em
`src/setup/setupCodeOverrides.ts`, antes de o painel ser renderizado. É uma sobrescrita de UI
em tempo de build, e não uma API de registro para extensões `.supx` carregadas separadamente. O
registro é local ao módulo, e `@superset-ui/core` não é compartilhado via module
federation; importá-lo em uma extensão `.supx` não alcança o registro do hospedeiro.

O slot não altera o acesso ao histórico nem as configurações de retenção. Cabe a cada instalação
decidir quando o conteúdo do rodapé é adequado. Ele só está
disponível em builds que contêm esse slot e onde o painel de histórico de versões
é renderizado: `VERSION_HISTORY` precisa estar habilitado, e dashboards incorporados (embedded) não
o exibem.
