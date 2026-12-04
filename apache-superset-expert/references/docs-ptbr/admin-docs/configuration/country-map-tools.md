<a id="the-country-map-visualization"></a>

# A visualização Country Map

A visualização Country Map permite desenhar mapas coropléticos leves dos
seus países por província, estado ou outros tipos de subdivisão. Ela não depende
de nenhum serviço de mapas de terceiros, mas exige que você forneça os
códigos [ISO-3166-2](https://en.wikipedia.org/wiki/ISO_3166-2) das subdivisões de primeiro nível do país.
Em comparação com os nomes completos de províncias ou estados, o código ISO
é menos ambíguo e é único para todas as regiões do mundo (exceto [Madagascar](https://github.com/apache/superset/blob/master/superset-frontend/plugins/plugin-chart-country-map/src/countries/madagascar.geojson)).

> **Dica pt-BR:** para o Brasil, os códigos ISO-3166-2 dos estados têm o formato `BR-SP`, `BR-RS`, `BR-RJ` etc.

<a id="included-maps"></a>

## Mapas incluídos

A lista atual de países está no código-fonte, em
[plugin-chart-country-map/src/countries.ts](https://github.com/apache/superset/blob/master/superset-frontend/plugins/plugin-chart-country-map/src/countries.ts)

A visualização Country Map já vem com os mapas dos seguintes países:

Afghanistan, Aland, Albania, Algeria, American Samoa, Andorra, Angola, Anguilla, Antarctica, Antigua And Barbuda, Argentina, Armenia, Australia, Austria, Azerbaijan, Bahrain, Bangladesh, Barbados, Belarus, Belgium, Belize, Benin, Bermuda, Bhutan, Bolivia, Bosnia And Herzegovina, Botswana, Brazil, Brunei, Bulgaria, Burkina Faso, Burundi, Cambodia, Cameroon, Canada, Cape Verde, Central African Republic, Chad, Chile, China, Colombia, Comoros, Cook Islands, Costa Rica, Croatia, Cuba, Cyprus, Czech Republic, Democratic Republic Of The Congo, Denmark, Djibouti, Dominica, Dominican Republic, Ecuador, Egypt, El Salvador, Equatorial Guinea, Eritrea, Estonia, Ethiopia, Fiji, Finland, France, France (with overseas), France (regions), French Polynesia, Gabon, Gambia, Germany, Ghana, Greece, Greenland, Grenada, Guatemala, Guinea, Guyana, Haiti, Honduras, Hungary, Iceland, India, Indonesia, Iran, Israel, Italy, Italy (regions), Italy (regions and autonomous provinces), Ivory Coast, Japan, Jordan, Kazakhstan, Kenya, Korea, Kuwait, Kyrgyzstan, Laos, Latvia, Lebanon, Lesotho, Liberia, Libya, Liechtenstein, Lithuania, Luxembourg, Macedonia, Madagascar, Malawi, Malaysia, Maldives, Mali, Malta, Marshall Islands, Mauritania, Mauritius, Mexico, Moldova, Mongolia, Montenegro, Montserrat, Morocco, Mozambique, Myanmar, Namibia, Nauru, Nepal, Netherlands, New Caledonia, New Zealand, Nicaragua, Niger, Nigeria, Northern Mariana Islands, Norway, Oman, Pakistan, Palau, Panama, Papua New Guinea, Paraguay, Peru, Philippines, Philippines (regions), Poland, Portugal, Qatar, Republic Of Serbia, Romania, Russia, Rwanda, Saint Lucia, Saint Pierre And Miquelon, Saint Vincent And The Grenadines, Samoa, San Marino, Sao Tome And Principe, Saudi Arabia, Senegal, Seychelles, Sierra Leone, Singapore, Slovakia, Slovenia, Solomon Islands, Somalia, South Africa, Spain, Sri Lanka, Sudan, Suriname, Sweden, Switzerland, Syria, Taiwan, Tajikistan, Tanzania, Thailand, The Bahamas, Timorleste, Togo, Tonga, Trinidad And Tobago, Tunisia, Turkey, Turkey (regions), Turkmenistan, Turks And Caicos Islands, Uganda, UK, Ukraine, United Arab Emirates, United States Minor Outlying Islands, United States Virgin Islands, Uruguay, USA, Uzbekistan, Vanuatu, Venezuela, Vietnam, Wallis And Futuna, Yemen, Zambia, Zimbabwe.

<a id="adding-a-new-country"></a>

## Adicionando um novo país

Para adicionar um país à lista, é preciso editar arquivos de
[@superset-ui/plugin-chart-country-map](https://github.com/apache/superset/tree/master/superset-frontend/plugins/plugin-chart-country-map).

1. Gere um novo arquivo GeoJSON para o país seguindo o guia [deste notebook Jupyter](https://github.com/apache/superset/blob/master/superset-frontend/plugins/plugin-chart-country-map/scripts/Country%20Map%20GeoJSON%20Generator.ipynb).
2. Edite a lista de países em [plugin-chart-country-map/src/countries.ts](https://github.com/apache/superset/blob/master/superset-frontend/plugins/plugin-chart-country-map/src/countries.ts).
3. Instale as dependências do superset-frontend: `cd superset-frontend && npm install`
4. Confira seus países no storybook de plugins do Superset: `npm run plugins:storybook`.
5. Construa e instale o Superset a partir do código-fonte.
