#!/usr/bin/env node
import { randomInt } from "node:crypto";
import { execFileSync } from "node:child_process";

const args = process.argv.slice(2);
const cmd = args[0];

function printHelp() {
  console.log(`bitwarden-manager helper (Node.js stdlib)

Uso:
  node scripts/bw-helper.mjs --help
  node scripts/bw-helper.mjs doctor
  node scripts/bw-helper.mjs gen-password [--length 24] [--no-symbols]
  node scripts/bw-helper.mjs gen-passphrase [--words 4] [--separator -]
`);
}

if (!cmd || cmd === "--help" || cmd === "-h") {
  printHelp();
  process.exit(0);
}

function getFlag(name, fallback) {
  const idx = args.indexOf(name);
  if (idx !== -1 && args[idx + 1] !== undefined) return args[idx + 1];
  return fallback;
}

function checkBin(bin) {
  try {
    const out = execFileSync(bin, ["--version"], { encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
    return { installed: true, version: out.trim().split(/\r?\n/)[0] };
  } catch {
    return { installed: false, version: null };
  }
}

if (cmd === "doctor") {
  const report = {
    node: process.version,
    bw: checkBin("bw"),
    bws: checkBin("bws"),
    env: {
      BW_SESSION: Boolean(process.env.BW_SESSION),
      BWS_ACCESS_TOKEN: Boolean(process.env.BWS_ACCESS_TOKEN),
      BITWARDEN_ALLOW_WRITE: process.env.BITWARDEN_ALLOW_WRITE === "true",
    },
  };
  console.log(JSON.stringify(report, null, 2));
  process.exit(0);
}

if (cmd === "gen-password") {
  const length = Math.max(12, Math.min(128, Number(getFlag("--length", "24")) || 24));
  const useSymbols = !args.includes("--no-symbols");
  const lower = "abcdefghijkmnopqrstuvwxyz";
  const upper = "ABCDEFGHJKLMNPQRSTUVWXYZ";
  const digits = "23456789";
  const symbols = "!@#$%^&*()-_=+[]{}";
  const charset = lower + upper + digits + (useSymbols ? symbols : "");
  const chars = [
    lower[randomInt(lower.length)],
    upper[randomInt(upper.length)],
    digits[randomInt(digits.length)],
    ...(useSymbols ? [symbols[randomInt(symbols.length)]] : []),
  ];
  while (chars.length < length) {
    chars.push(charset[randomInt(charset.length)]);
  }
  for (let i = chars.length - 1; i > 0; i--) {
    const j = randomInt(i + 1);
    [chars[i], chars[j]] = [chars[j], chars[i]];
  }
  console.log(chars.join(""));
  process.exit(0);
}

if (cmd === "gen-passphrase") {
  const wordsCount = Math.max(3, Math.min(12, Number(getFlag("--words", "4")) || 4));
  const sep = String(getFlag("--separator", "-"));
  const wordlist = [
    "amber", "anchor", "atlas", "aurora", "beacon", "breeze", "canyon", "cipher",
    "cobalt", "comet", "copper", "coral", "delta", "ember", "falcon", "fjord",
    "forest", "galaxy", "glacier", "granite", "harbor", "horizon", "indigo", "island",
    "jasper", "kestrel", "lagoon", "lantern", "meadow", "meteor", "nebula", "nimbus",
    "obsidian", "ocean", "onyx", "orbit", "osprey", "pebble", "phoenix", "pioneer",
    "quartz", "quasar", "raven", "redwood", "river", "saffron", "shield", "silver",
    "solstice", "spruce", "summit", "timber", "topaz", "tundra", "umbra", "valley",
    "velvet", "vertex", "voyager", "whisper", "willow", "zenith", "zephyr", "zircon"
  ];
  const picked = [];
  for (let i = 0; i < wordsCount; i++) {
    picked.push(wordlist[randomInt(wordlist.length)]);
  }
  console.log(picked.join(sep));
  process.exit(0);
}

console.error(`Comando desconhecido: ${cmd}`);
printHelp();
process.exit(1);
