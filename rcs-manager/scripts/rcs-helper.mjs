#!/usr/bin/env node
/**
 * Helper CLI para RCS Manager: validador de Rich Card/Carousel, normalizador E.164 e estimador de custos.
 */

const args = process.argv.slice(2);
const cmd = args[0];

if (!cmd || cmd === "--help" || cmd === "-h") {
  console.log(`rcs-manager helper (Node.js stdlib)

Uso:
  node scripts/rcs-helper.mjs --help
  node scripts/rcs-helper.mjs normalize "<telefone>"
  node scripts/rcs-helper.mjs estimate --mode <non_conversational|conversational> --count <N> --unit-cost <valor> [--rcs-rate 0.78] [--sms-cost <valor>]
`);
  process.exit(0);
}

function getFlag(name, fallback) {
  const idx = args.indexOf(name);
  return idx !== -1 && args[idx + 1] !== undefined ? args[idx + 1] : fallback;
}

if (cmd === "normalize") {
  let digits = String(args[1] || "").replace(/\D+/g, "");
  if (digits.startsWith("00")) digits = digits.slice(2);
  if ((digits.length === 10 || digits.length === 11) && !digits.startsWith("55")) digits = `55${digits}`;
  console.log(JSON.stringify({ e164: `+${digits}`, numeric: digits }, null, 2));
  process.exit(0);
}

if (cmd === "estimate") {
  const mode = getFlag("--mode", "non_conversational");
  const count = Math.max(1, Number(getFlag("--count", "1000")) || 1000);
  const unitCost = Math.max(0, Number(getFlag("--unit-cost", "0.12")) || 0.12);
  const rcsRate = Math.min(1, Math.max(0, Number(getFlag("--rcs-rate", "0.78")) || 0.78));
  const smsCost = Math.max(0, Number(getFlag("--sms-cost", "0.06")) || 0.06);

  const rcsDelivered = Math.round(count * rcsRate);
  const smsFallback = count - rcsDelivered;
  const totalRcs = Number((rcsDelivered * unitCost).toFixed(2));
  const totalSms = Number((smsFallback * smsCost).toFixed(2));

  console.log(JSON.stringify({
    mode,
    audience: count,
    rcsReachRate: rcsRate,
    rcsDelivered,
    smsFallback,
    estimatedRcsCost: totalRcs,
    estimatedSmsFallbackCost: totalSms,
    estimatedTotal: Number((totalRcs + totalSms).toFixed(2)),
  }, null, 2));
  process.exit(0);
}

console.error(`Comando desconhecido: ${cmd}`);
process.exit(1);
