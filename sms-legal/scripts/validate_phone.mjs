#!/usr/bin/env node
/**
 * Validador e Consultor de DDI (ITU-T E.164) e DDD (ANATEL Brasil) para SMS Legal.
 * Zero dependências externas (Node.js stdlib).
 */

export const VALID_BR_DDDS = {
  "11": { uf: "SP", cities: ["São Paulo", "Guarulhos", "Osasco", "Santo André", "São Bernardo do Campo", "Barueri", "Jundiaí"] },
  "12": { uf: "SP", cities: ["São José dos Campos", "Taubaté", "Jacareí", "Pindamonhangaba", "Guaratinguetá", "Caraguatatuba"] },
  "13": { uf: "SP", cities: ["Santos", "São Vicente", "Guarujá", "Praia Grande", "Cubatão", "Registro"] },
  "14": { uf: "SP", cities: ["Bauru", "Marília", "Botucatu", "Jaú", "Assis", "Ourinhos"] },
  "15": { uf: "SP", cities: ["Sorocaba", "Itapetininga", "Itu", "Tatuí", "Votorantim", "Itapeva"] },
  "16": { uf: "SP", cities: ["Ribeirão Preto", "São Carlos", "Araraquara", "Franca", "Sertãozinho"] },
  "17": { uf: "SP", cities: ["São José do Rio Preto", "Catanduva", "Barretos", "Votuporanga", "Olímpia"] },
  "18": { uf: "SP", cities: ["Presidente Prudente", "Araçatuba", "Birigui", "Dracena", "Tupã"] },
  "19": { uf: "SP", cities: ["Campinas", "Piracicaba", "Limeira", "Americana", "Sumaré", "Indaiatuba", "Rio Claro"] },
  "21": { uf: "RJ", cities: ["Rio de Janeiro", "Niterói", "São Gonçalo", "Duque de Caxias", "Nova Iguaçu", "Teresópolis"] },
  "22": { uf: "RJ", cities: ["Campos dos Goytacazes", "Macaé", "Cabo Frio", "Rio das Ostras", "Nova Friburgo"] },
  "24": { uf: "RJ", cities: ["Volta Redonda", "Petrópolis", "Barra Mansa", "Angra dos Reis", "Resende", "Paraty"] },
  "27": { uf: "ES", cities: ["Vitória", "Vila Velha", "Serra", "Cariacica", "Linhares", "Colatina", "Guarapari"] },
  "28": { uf: "ES", cities: ["Cachoeiro de Itapemirim", "Castelo", "Marataízes", "Alegre"] },
  "31": { uf: "MG", cities: ["Belo Horizonte", "Contagem", "Betim", "Sete Lagoas", "Ipatinga", "Ouro Preto"] },
  "32": { uf: "MG", cities: ["Juiz de Fora", "Barbacena", "Ubá", "Muriaé", "São João del-Rei"] },
  "33": { uf: "MG", cities: ["Governador Valadares", "Teófilo Otoni", "Caratinga", "Manhuaçu"] },
  "34": { uf: "MG", cities: ["Uberlândia", "Uberaba", "Patos de Minas", "Araguari", "Araxá"] },
  "35": { uf: "MG", cities: ["Poços de Caldas", "Pouso Alegre", "Varginha", "Passos", "Lavras", "Itajubá"] },
  "37": { uf: "MG", cities: ["Divinópolis", "Itaúna", "Nova Serrana", "Formiga", "Pará de Minas"] },
  "38": { uf: "MG", cities: ["Montes Claros", "Diamantina", "Janaúba", "Pirapora", "Paracatu", "Unaí"] },
  "41": { uf: "PR", cities: ["Curitiba", "São José dos Pinhais", "Colombo", "Pinhais", "Araucária", "Paranaguá"] },
  "42": { uf: "PR", cities: ["Ponta Grossa", "Guarapuava", "Castro", "Telêmaco Borba", "União da Vitória"] },
  "43": { uf: "PR", cities: ["Londrina", "Apucarana", "Arapongas", "Cambé", "Cornélio Procópio"] },
  "44": { uf: "PR", cities: ["Maringá", "Umuarama", "Campo Mourão", "Paranavaí", "Cianorte"] },
  "45": { uf: "PR", cities: ["Cascavel", "Foz do Iguaçu", "Toledo", "Marechal Cândido Rondon"] },
  "46": { uf: "PR", cities: ["Francisco Beltrão", "Pato Branco", "Palmas", "Dois Vizinhos"] },
  "47": { uf: "SC", cities: ["Joinville", "Blumenau", "Itajaí", "Balneário Camboriú", "Jaraguá do Sul", "Brusque"] },
  "48": { uf: "SC", cities: ["Florianópolis", "São José", "Palhoça", "Criciúma", "Tubarão", "Araranguá"] },
  "49": { uf: "SC", cities: ["Chapecó", "Lages", "Caçador", "Concórdia", "Videira", "Joaçaba"] },
  "51": { uf: "RS", cities: ["Porto Alegre", "Canoas", "Novo Hamburgo", "São Leopoldo", "Gravataí", "Santa Cruz do Sul", "Lajeado"] },
  "53": { uf: "RS", cities: ["Pelotas", "Rio Grande", "Bagé", "Chuí"] },
  "54": { uf: "RS", cities: ["Caxias do Sul", "Passo Fundo", "Bento Gonçalves", "Erechim", "Gramado", "Canela"] },
  "55": { uf: "RS", cities: ["Santa Maria", "Uruguaiana", "Ijuí", "Santo Ângelo", "Santa Rosa", "Cruz Alta"] },
  "61": { uf: "DF/GO", cities: ["Brasília", "Águas Lindas de Goiás", "Valparaíso de Goiás", "Luziânia", "Formosa"] },
  "62": { uf: "GO", cities: ["Goiânia", "Aparecida de Goiânia", "Anápolis", "Trindade", "Senador Canedo"] },
  "63": { uf: "TO", cities: ["Palmas", "Araguaína", "Gurupi", "Porto Nacional"] },
  "64": { uf: "GO", cities: ["Rio Verde", "Itumbiara", "Jataí", "Caldas Novas", "Catalão"] },
  "65": { uf: "MT", cities: ["Cuiabá", "Várzea Grande", "Cáceres", "Tangará da Serra"] },
  "66": { uf: "MT", cities: ["Rondonópolis", "Sinop", "Sorriso", "Lucas do Rio Verde", "Primavera do Leste"] },
  "67": { uf: "MS", cities: ["Campo Grande", "Dourados", "Três Lagoas", "Corumbá", "Ponta Porã"] },
  "68": { uf: "AC", cities: ["Rio Branco", "Cruzeiro do Sul", "Sena Madureira", "Tarauacá"] },
  "69": { uf: "RO", cities: ["Porto Velho", "Ji-Paraná", "Ariquemes", "Vilhena", "Cacoal"] },
  "71": { uf: "BA", cities: ["Salvador", "Lauro de Freitas", "Camaçari", "Simões Filho"] },
  "73": { uf: "BA", cities: ["Ilhéus", "Itabuna", "Porto Seguro", "Teixeira de Freitas", "Eunápolis", "Jequié"] },
  "74": { uf: "BA", cities: ["Juazeiro", "Jacobina", "Senhor do Bonfim", "Irecê"] },
  "75": { uf: "BA", cities: ["Feira de Santana", "Alagoinhas", "Paulo Afonso", "Santo Antônio de Jesus"] },
  "77": { uf: "BA", cities: ["Vitória da Conquista", "Barreiras", "Luís Eduardo Magalhães", "Guanambi"] },
  "79": { uf: "SE", cities: ["Aracaju", "Nossa Senhora do Socorro", "Lagarto", "Itabaiana"] },
  "81": { uf: "PE", cities: ["Recife", "Jaboatão dos Guararapes", "Olinda", "Paulista", "Caruaru"] },
  "82": { uf: "AL", cities: ["Maceió", "Arapiraca", "Rio Largo", "Palmeira dos Índios"] },
  "83": { uf: "PB", cities: ["João Pessoa", "Campina Grande", "Santa Rita", "Patos", "Sousa"] },
  "84": { uf: "RN", cities: ["Natal", "Mossoró", "Parnamirim", "São Gonçalo do Amarante", "Caicó"] },
  "85": { uf: "CE", cities: ["Fortaleza", "Caucaia", "Maracanaú", "Eusébio", "Itapipoca"] },
  "86": { uf: "PI", cities: ["Teresina", "Parnaíba", "Piripiri", "Campo Maior"] },
  "87": { uf: "PE", cities: ["Petrolina", "Garanhuns", "Serra Talhada", "Arcoverde", "Salgueiro"] },
  "88": { uf: "CE", cities: ["Juazeiro do Norte", "Sobral", "Crato", "Iguatu", "Quixadá"] },
  "89": { uf: "PI", cities: ["Picos", "Floriano", "São Raimundo Nonato", "Oeiras"] },
  "91": { uf: "PA", cities: ["Belém", "Ananindeua", "Castanhal", "Abaetetuba", "Paragominas"] },
  "92": { uf: "AM", cities: ["Manaus", "Parintins", "Itacoatiara", "Manacapuru", "Tefé"] },
  "93": { uf: "PA", cities: ["Santarém", "Altamira", "Itaituba", "Oriximiná"] },
  "94": { uf: "PA", cities: ["Marabá", "Parauapebas", "Redenção", "Tucuruí"] },
  "95": { uf: "RR", cities: ["Boa Vista", "Rorainópolis", "Caracaraí"] },
  "96": { uf: "AP", cities: ["Macapá", "Santana", "Laranjal do Jari", "Oiapoque"] },
  "97": { uf: "AM", cities: ["Coari", "Tabatinga", "Humaitá", "Lábrea", "Maués"] },
  "98": { uf: "MA", cities: ["São Luís", "São José de Ribamar", "Paço do Lumiar", "Pinheiro", "Bacabal"] },
  "99": { uf: "MA", cities: ["Imperatriz", "Caxias", "Timon", "Codó", "Açailândia", "Balsas"] },
};

export const INTERNATIONAL_DDIS = {
  "1": "Estados Unidos / Canadá",
  "7": "Rússia / Cazaquistão",
  "27": "África do Sul",
  "30": "Grécia",
  "31": "Países Baixos (Holanda)",
  "32": "Bélgica",
  "33": "França",
  "34": "Espanha",
  "39": "Itália",
  "41": "Suíça",
  "43": "Áustria",
  "44": "Reino Unido",
  "45": "Dinamarca",
  "46": "Suécia",
  "47": "Noruega",
  "48": "Polônia",
  "49": "Alemanha",
  "51": "Peru",
  "52": "México",
  "54": "Argentina",
  "55": "Brasil",
  "56": "Chile",
  "57": "Colômbia",
  "58": "Venezuela",
  "61": "Austrália",
  "64": "Nova Zelândia",
  "65": "Singapura",
  "81": "Japão",
  "82": "Coreia do Sul",
  "86": "China",
  "90": "Turquia",
  "91": "Índia",
  "238": "Cabo Verde",
  "244": "Angola",
  "258": "Moçambique",
  "351": "Portugal",
  "353": "Irlanda",
  "358": "Finlândia",
  "380": "Ucrânia",
  "506": "Costa Rica",
  "507": "Panamá",
  "591": "Bolívia",
  "593": "Equador",
  "595": "Paraguai",
  "598": "Uruguai",
  "966": "Arábia Saudita",
  "971": "Emirados Árabes Unidos",
  "972": "Israel",
};

export function validatePhone(raw) {
  let digits = String(raw || "").replace(/\D+/g, "");
  if (digits.startsWith("00")) digits = digits.slice(2);

  if ((digits.length === 10 || digits.length === 11) && VALID_BR_DDDS[digits.slice(0, 2)]) {
    digits = `55${digits}`;
  }

  if (digits.startsWith("55")) {
    const ddd = digits.slice(2, 4);
    const local = digits.slice(4);
    const dddInfo = VALID_BR_DDDS[ddd];
    if (!dddInfo) {
      return { valid: false, normalized: digits, reason: `DDD brasileiro '${ddd}' não existe na ANATEL.` };
    }
    if (local.length === 9 && local.startsWith("9")) {
      return { valid: true, type: "mobile_sms", normalized: digits, ddi: "55", ddd, ...dddInfo };
    }
    if (local.length === 8 && /^[2-5]/.test(local)) {
      return { valid: true, type: "landline_voice_only", normalized: digits, ddi: "55", ddd, ...dddInfo };
    }
    return {
      valid: false,
      normalized: digits,
      ddd,
      ...dddInfo,
      reason: `Número local '${local}' inválido para DDD ${ddd}. Celulares exigem 9 + 8 dígitos.`,
    };
  }

  const matchedDdi = [digits.slice(0, 3), digits.slice(0, 2), digits.slice(0, 1)].find(
    (prefix) => INTERNATIONAL_DDIS[prefix]
  );
  if (matchedDdi && digits.length >= 8 && digits.length <= 15) {
    return {
      valid: true,
      type: "international_e164",
      normalized: digits,
      ddi: matchedDdi,
      country: INTERNATIONAL_DDIS[matchedDdi],
    };
  }

  return { valid: false, normalized: digits, reason: "DDI ou formato E.164 não reconhecido." };
}

export function lookupQuery(query) {
  const q = String(query || "").trim().toLowerCase();
  if (!q) return { ddds: [], ddis: [] };

  const ddds = Object.entries(VALID_BR_DDDS)
    .filter(([ddd, info]) =>
      ddd === q ||
      info.uf.toLowerCase().includes(q) ||
      info.cities.some((c) => c.toLowerCase().includes(q))
    )
    .map(([ddd, info]) => ({ ddd, ...info }));

  const ddis = Object.entries(INTERNATIONAL_DDIS)
    .filter(([ddi, country]) => ddi === q || country.toLowerCase().includes(q))
    .map(([ddi, country]) => ({ ddi, country }));

  return { ddds, ddis };
}

// CLI entrypoint
if (import.meta.url === `file://${process.argv[1]?.replace(/\\/g, "/")}` || process.argv[1]?.endsWith("validate_phone.mjs")) {
  const [cmd, ...rest] = process.argv.slice(2);
  if (!cmd || cmd === "--help" || cmd === "-h") {
    console.log(`Uso:
  node scripts/validate_phone.mjs validate "<numero>"
  node scripts/validate_phone.mjs lookup "<cidade|UF|DDD|país|DDI>"`);
    process.exit(0);
  }
  const arg = rest.join(" ");
  if (cmd === "validate") {
    console.log(JSON.stringify(validatePhone(arg), null, 2));
  } else if (cmd === "lookup") {
    console.log(JSON.stringify(lookupQuery(arg), null, 2));
  } else {
    console.error(`Comando desconhecido: ${cmd}`);
    process.exit(1);
  }
}
