# Google Sheets

<a id="service-account-connections"></a>

## Conexões com conta de serviço

Ao configurar o Google Sheets com o JSON de uma conta de serviço no diálogo de banco de dados,
compartilhe as planilhas privadas com o `client_email` da conta de serviço.
Tanto a validação do catálogo quanto as consultas usam a conta de serviço, e não a identidade Google
do administrador que adiciona a planilha. Isso vale ao criar
uma conexão e ao editar seu catálogo.

A flag `impersonate_user` armazenada pelo diálogo não habilita a delegação em todo o domínio
(domain-wide delegation) nesse caminho de credencial de conta de serviço. Uma planilha compartilhada só com o
administrador não pode ser validada assim, mesmo que a conta de serviço tenha a
delegação em todo o domínio habilitada. Criar uma conexão vazia e editá-la depois
não muda a identidade usada para acessar a planilha.

<a id="upload-values"></a>

## Valores de upload

Valores de data e data/hora no upload são enviados como strings ISO, e não como contagens
numéricas de nanossegundos. Datas/horas com fuso horário são convertidas para UTC e enviadas
sem sufixo de fuso, para que o Google Sheets as interprete como células de data/hora
com entrada `USER_ENTERED`. Por exemplo, `2024-03-01 00:30:00+02:00` é enviado como
`2024-02-29 22:30:00`. O fuso original não é mantido; interprete esses valores
de célula como UTC. Datas/horas sem fuso mantêm o horário original.

Colunas de inteiros anuláveis mantêm valores inteiros no payload do upload, e valores ausentes
viram células vazias. Valores só de hora usam strings `HH:MM:SS[.ffffff]`.
Durações são enviadas como strings `H:MM:SS[.ffffff]` com sinal, com as horas incluindo os dias.
