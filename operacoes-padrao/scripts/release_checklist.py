#!/usr/bin/env python3
"""
Release Checklist Interativo
Checklist pré-release baseado no Playbook-REL-001
"""

import argparse
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Tuple

class ReleaseChecklist:
    def __init__(self, env: str = "production"):
        self.env = env
        self.checks: List[Tuple[str, str, bool]] = []  # (category, description, done)
        self._load_checks()
    
    def _load_checks(self):
        """Carrega checklist baseado no ambiente."""
        
        # Fase 1: Preparação (T-7 dias)
        self._add_category("📋 FASE 1: PREPARAÇÃO (T-7 dias)")
        self._add_check("Changelog consolidado com todas as PRs merged")
        self._add_check("Version bump planejado seguindo SemVer 2.0.0")
        self._add_check("Release notes draft revisado por stakeholders")
        self._add_check("Stakeholders notificados (datas, impacto, rollback plan)")
        self._add_check("ADR atualizado se decisão arquitetural envolvida")
        
        # Fase 2: Staging (T-2 dias)
        self._add_category("🏗️ FASE 2: STAGING (T-2 dias)")
        self._add_check("Deploy em ambiente staging realizado")
        self._add_check("Testes E2E completos passando (100% critical path)")
        self._add_check("Performance benchmark executado (baseline vs nova versão)")
        self._add_check("Security scan SAST/DAST passando (zero critical/high)")
        self._add_check("Dependency scan (zero vulnerabilidades critical/high)")
        self._add_check("Load test passando (target: 2x tráfego esperado)")
        self._add_check("Rollback testado em staging")
        
        # Fase 3: Release Candidate (T-1 dia)
        self._add_category("🚀 FASE 3: RELEASE CANDIDATE (T-1 dia)")
        self._add_check("Tag RC criada (ex: v1.2.3-rc.1)")
        self._add_check("Deploy em canary (5-10% tráfego)")
        self._add_check("Monitoramento 4h+ sem erros (error rate < 0.1%)")
        self._add_check("Métricas de performance dentro do baseline")
        self._add_check("Feature flags prontas para rollout gradual")
        self._add_check("Runbook de rollback validado e acessível")
        
        # Fase 4: Produção (Dia D)
        self._add_category("🎯 FASE 4: PRODUÇÃO (Dia D)")
        self._add_check("Tag final criada (ex: v1.2.3)")
        self._add_check("Deploy produção iniciado")
        self._add_check("Smoke tests críticos passando (health, auth, core flows)")
        self._add_check("Monitoramento intensificado ativo (dashboard + alertas)")
        self._add_check("Comunicação release notes publicada")
        self._add_check("Stakeholders notificados: deploy concluído")
        
        # Fase 5: Pós-Release (D+1 a D+7)
        self._add_category("📊 FASE 5: PÓS-RELEASE (D+1 a D+7)")
        self._add_check("Monitoramento intensificado (primeiras 24h)")
        self._add_check("Rollback trigger configurado (error rate > 1%)")
        self._add_check("Post-mortem agendado se incidentes ocorrerem")
        self._add_check("Changelog final publicado")
        self._add_check("Métricas coletadas: deploy success, MTTR, lead time")
        self._add_check("Retrospectiva de release agendada (se aplicável)")
        
        # Pré-requisitos Gerais
        self._add_category("✅ PRÉ-REQUISITOS GERAIS")
        self._add_check("Branch main protegida (branch protection rules ativas)")
        self._add_check("CI/CD pipeline passando (build, test, lint, security)")
        self._add_check("Dependências atualizadas (sem vulnerabilidades conhecidas)")
        self._add_check("Secrets/credentials rotacionados se necessário")
        self._add_check("Documentação atualizada (README, CHANGELOG, API docs)")
        self._add_check("Rollback plan documentado e testado")
    
    def _add_category(self, name: str):
        self.checks.append(("CATEGORY", name, False))
    
    def _add_check(self, desc: str):
        self.checks.append(("CHECK", desc, False))
    
    def run_interactive(self) -> bool:
        """Executa checklist interativo."""
        print(f"\n{'='*60}")
        print(f"🚀 RELEASE CHECKLIST — {self.env.upper()}")
        print(f"Data: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print(f"{'='*60}\n")
        
        current_category = ""
        total = 0
        done = 0
        
        for check_type, desc, _ in self.checks:
            if check_type == "CATEGORY":
                print(f"\n{desc}")
                print("-" * 40)
            else:
                total += 1
                while True:
                    response = input(f"  [{'✓' if False else ' '}] {desc} (s/n/pular): ").strip().lower()
                    if response in ('s', 'sim', 'y', 'yes'):
                        done += 1
                        break
                    elif response in ('n', 'nao', 'no'):
                        break
                    elif response in ('p', 'pular', 'skip'):
                        print("  ⏭️  Pulado")
                        break
                    else:
                        print("     Responda 's' (sim), 'n' (não) ou 'p' (pular)")
        
        print(f"\n{'='*60}")
        print(f"RESULTADO: {done}/{total} checks concluídos ({done/total*100:.0f}%)")
        
        if done == total:
            print("✅ TODOS OS CHECKS CONCLUÍDOS — RELEASE APROVADO")
            return True
        else:
            print(f"⚠️  {total - done} CHECKS PENDENTES — RELEASE BLOQUEADO")
            return False
    
    def generate_report(self, output_path: Path = None) -> str:
        """Gera relatório em markdown."""
        lines = [
            f"# Release Checklist Report — {self.env}",
            f"Data: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
            f"Ambiente: {self.env}",
            "",
        ]
        
        current_cat = ""
        for check_type, desc, _ in self.checks:
            if check_type == "CATEGORY":
                if current_cat:
                    lines.append("")
                lines.append(f"## {desc}")
                current_cat = desc
            else:
                lines.append(f"- [ ] {desc}")
        
        report = "\n".join(lines)
        
        if output_path:
            output_path.write_text("\n".join(lines), encoding="utf-8")
            print(f"📄 Relatório salvo em: {output_path}")
        
        return report

def main():
    parser = argparse.ArgumentParser(description="Release Checklist Interativo")
    parser.add_argument("--env", default="production", choices=["staging", "production", "canary"], help="Ambiente de deploy")
    parser.add_argument("--report", help="Gerar relatório markdown em arquivo")
    parser.add_argument("--non-interactive", action="store_true", help="Apenas gerar relatório (sem interação)")
    args = parser.parse_args()
    
    checklist = ReleaseChecklist(args.env)
    
    if args.report:
        output_path = Path(args.report)
        checklist.generate_report(output_path)
    
    if not args.non_interactive:
        success = checklist.run_interactive()
        sys.exit(0 if success else 1)
    else:
        print("Modo não-interativo: use --report para gerar relatório")

if __name__ == "__main__":
    main()