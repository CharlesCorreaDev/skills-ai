#!/usr/bin/env node
/**
 * Helper CLI para ssh-master: lookup de usuário/porta por provedor,
 * gerador de bloco ~/.ssh/config e auditor de diretivas sshd_config.
 */

const PROVIDERS = {
  "oci-oracle-linux": { user: "opc", port: 22, console: "OCI Instance Console Connection (Serial)" },
  "oci-ubuntu": { user: "ubuntu", port: 22, console: "OCI Instance Console Connection (Serial)" },
  "aws-amazon-linux": { user: "ec2-user", port: 22, console: "AWS SSM Session Manager / EC2 Serial Console" },
  "aws-ubuntu": { user: "ubuntu", port: 22, console: "AWS SSM Session Manager / EC2 Instance Connect" },
  "aws-debian": { user: "admin", port: 22, console: "AWS SSM Session Manager" },
  "gcp": { user: "<google-user-or-oslogin>", port: 22, console: "GCP Browser SSH / Cloud Shell / gcloud compute ssh" },
  "azure": { user: "azureuser", port: 22, console: "Azure Bastion / Serial Console" },
  "alibaba": { user: "root", port: 22, console: "Alibaba Cloud Workbench / VNC" },
  "hostinger-shared": { user: "uXXXXXXXXX (ver hPanel)", port: 65002, console: "hPanel -> Avancado -> Acesso SSH" },
  "hostinger-vps": { user: "root", port: 22, console: "hPanel -> VPS -> Terminal do Navegador" },
  "digitalocean": { user: "root", port: 22, console: "Droplet Console / Recovery Console" },
  "hetzner": { user: "root", port: 22, console: "Hetzner Rescue System / VNC Console" },
  "ovh": { user: "ubuntu / debian / root", port: 22, console: "OVH Rescue Mode / IPMI-KVM" },
  "linode": { user: "root", port: 22, console: "LISH / Glish" },
  "vultr": { user: "root", port: 22, console: "noVNC View Console" },
  "contabo": { user: "root", port: 22, console: "VNC Console / Rescue System" },
  "scaleway": { user: "root", port: 22, console: "Scaleway Serial/Web Console" },
  "upcloud": { user: "root", port: 22, console: "UpCloud Web Console (VNC)" },
  "magalu": { user: "ubuntu / debian", port: 22, console: "Magalu Cloud Console / mgc CLI" },
  "ibm": { user: "root / ubuntu", port: 22, console: "IBM Cloud VNC / Serial Console" },
  "baremetal": { user: "root / admin", port: 22, console: "IPMI / Dell iDRAC / HPE iLO" },
};

const args = process.argv.slice(2);
const cmd = args[0];

if (!cmd || cmd === "--help" || cmd === "-h") {
  console.log(`ssh-master helper (Node.js stdlib)

Uso:
  node scripts/ssh-helper.mjs --help
  node scripts/ssh-helper.mjs provider <nome-ou-lista>
  node scripts/ssh-helper.mjs config-block --alias <nome> --host <ip-ou-dominio> --user <usuario> [--port 22] [--key ~/.ssh/id_ed25519] [--cloudflared]
`);
  process.exit(0);
}

function getFlag(name, fallback) {
  const idx = args.indexOf(name);
  return idx !== -1 && args[idx + 1] !== undefined ? args[idx + 1] : fallback;
}

if (cmd === "provider") {
  const q = (args[1] || "").toLowerCase().trim();
  if (!q || q === "list") {
    console.log(JSON.stringify(PROVIDERS, null, 2));
    process.exit(0);
  }
  const matches = Object.entries(PROVIDERS)
    .filter(([k]) => k.includes(q))
    .map(([provider, info]) => ({ provider, ...info }));
  console.log(JSON.stringify(matches, null, 2));
  process.exit(0);
}

if (cmd === "config-block") {
  const alias = getFlag("--alias", "meu-servidor");
  const host = getFlag("--host", "203.0.113.10");
  const user = getFlag("--user", "ubuntu");
  const port = getFlag("--port", "22");
  const key = getFlag("--key", "~/.ssh/id_ed25519");
  const cf = args.includes("--cloudflared");

  const lines = [
    `Host ${alias}`,
    `  HostName ${host}`,
    `  User ${user}`,
    `  Port ${port}`,
    `  IdentityFile ${key}`,
    `  IdentitiesOnly yes`,
    `  ServerAliveInterval 60`,
  ];
  if (cf) {
    lines.push(`  ProxyCommand cloudflared access ssh --hostname %h`);
  }
  console.log(lines.join("\n"));
  process.exit(0);
}

console.error(`Comando desconhecido: ${cmd}`);
process.exit(1);
