#!/usr/bin/env python3
"""
Validador de Conformidade de SOPs
Verifica se SOPs seguem o template padrão e têm campos obrigatórios.
"""

import argparse
import re
import sys
from pathlib import Path
from typing import List, Dict, Any

REQUIRED_SECTIONS = [
    "Metadados",
    "Objetivo",
    "Escopo",
    "Pré-requisitos",
    "Passos do Processo",
    "Rollback Plan",
    "Métricas de Sucesso",
    "Riscos & Mitigações",
    "Referências",
    "Changelog"
]

REQUIRED_METADATA = [
    "ID",
    "Versão",
    "Owner",
    "Frequência",
    "Tempo estimado",
    "Última revisão",
    "Próxima revisão"
]

def parse_sop(filepath: Path) -> Dict[str, Any]:
    """Parse SOP markdown file and extract sections."""
    content = filepath.read_text(encoding="utf-8")
    
    # Extract sections (## headers)
    sections = {}
    current_section = None
    current_content = []
    
    for line in content.split("\n"):
        if line.startswith("## "):
            if current_section:
                sections[current_section] = "\n".join(current_content).strip()
            current_section = line[3:].strip()
            current_content = []
        else:
            current_content.append(line)
    
    if current_section:
        sections[current_section] = "\n".join(current_content).strip()
    
    return sections

def validate_metadata(sections: Dict[str, str]) -> List[str]:
    """Validate required metadata fields."""
    errors = []
    metadata_content = sections.get("Metadados", "")
    
    for field in REQUIRED_METADATA:
        pattern = rf"\*\*{re.escape(field)}\*\*:\s*.+"
        if not re.search(pattern, metadata_content):
            errors.append(f"Campo obrigatório ausente em Metadados: **{field}**")
    
    return errors

def validate_sections(sections: Dict[str, str]) -> List[str]:
    """Validate required sections exist and have content."""
    errors = []
    
    for section in REQUIRED_SECTIONS:
        if section not in sections:
            errors.append(f"Seção obrigatória ausente: ## {section}")
        elif not sections[section].strip():
            errors.append(f"Seção vazia: ## {section}")
    
    return errors

def validate_sop(filepath: Path) -> List[str]:
    """Validate a single SOP file."""
    errors = []
    
    try:
        sections = parse_sop(filepath)
        errors.extend(validate_metadata(sections))
        errors.extend(validate_sections(sections))
        
        # Check for placeholder content
        content = filepath.read_text(encoding="utf-8")
        placeholders = [
            r"\[Nome do Processo\]",
            r"\[O que este processo entrega\?\]",
            r"\[Projeto/Sistema/Skill específico\]",
            r"YYYY-MM-DD",
            r"@user",
            r"@username",
        ]
        for ph in placeholders:
            if re.search(ph, content):
                errors.append(f"Placeholder não preenchido: {ph}")
                
    except Exception as e:
        errors.append(f"Erro ao parsear arquivo: {e}")
    
    return errors

def main():
    parser = argparse.ArgumentParser(description="Valida conformidade de SOPs")
    parser.add_argument("--path", required=True, help="Caminho para pasta de SOPs")
    parser.add_argument("--strict", action="store_true", help="Falhar em warnings também")
    args = parser.parse_args()
    
    sop_dir = Path(args.path)
    if not sop_dir.exists():
        print(f"❌ Diretório não encontrado: {sop_dir}")
        sys.exit(1)
    
    sop_files = list(sop_dir.rglob("*.md"))
    if not sop_files:
        print(f"⚠️  Nenhum arquivo .md encontrado em {sop_dir}")
        sys.exit(0)
    
    print(f"🔍 Validando {len(sop_files)} arquivo(s) SOP em {sop_dir}\n")
    
    total_errors = 0
    total_warnings = 0
    
    for sop_file in sop_files:
        print(f"📄 Validando: {sop_file.relative_to(sop_dir)}")
        errors = validate_sop(sop_file)
        
        if errors:
            print(f"  ❌ {len(errors)} erro(s):")
            for err in errors:
                print(f"     - {err}")
            total_errors += len(errors)
        else:
            print(f"  ✅ OK")
    
    print(f"\n{'='*50}")
    print(f"Resumo: {len(sop_files)} arquivos, {total_errors} erro(s), {total_warnings} warning(s)")
    
    if total_errors > 0:
        print("❌ VALIDAÇÃO FALHOU")
        sys.exit(1)
    else:
        print("✅ TODOS OS SOPs CONFORMES")
        sys.exit(0)

if __name__ == "__main__":
    main()