#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Archify Interactive HTML Presentation Generator
Autor: Charles Corrêa
Reverse Engineering Pro (REP)

Gera apresentações e diagramas arquiteturais interativos em HTML autônomo (standalone),
com suporte a zoom/pan SVG, filtros por camada, modos Dark/Light, cards explicativos e exportação.
"""

import os
import sys
import json

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR" data-theme="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{TITLE} — Diagrama Arquitetural Interativo</title>
    <style>
        :root {
            --bg-color: #0b1120;
            --surface: #1e293b;
            --surface-hover: #334155;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --border-color: #334155;
            --accent-blue: #38bdf8;
            --accent-green: #10b981;
            --accent-purple: #a855f7;
            --accent-amber: #f59e0b;
        }
        [data-theme="light"] {
            --bg-color: #f8fafc;
            --surface: #ffffff;
            --surface-hover: #f1f5f9;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --border-color: #e2e8f0;
            --accent-blue: #0284c7;
            --accent-green: #059669;
            --accent-purple: #7c3aed;
            --accent-amber: #d97706;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
        body { background-color: var(--bg-color); color: var(--text-main); display: flex; flex-direction: column; height: 100vh; overflow: hidden; }
        
        /* Header Toolbar */
        header { height: 60px; background-color: var(--surface); border-bottom: 1px solid var(--border-color); display: flex; align-items: center; justify-content: space-between; padding: 0 24px; z-index: 10; }
        .logo-area { display: flex; align-items: center; gap: 12px; }
        .badge { background: linear-gradient(135deg, var(--accent-blue), var(--accent-purple)); color: white; padding: 4px 10px; border-radius: 6px; font-size: 0.75rem; font-weight: bold; }
        .title { font-size: 1.1rem; font-weight: 700; color: var(--text-main); }
        .toolbar-actions { display: flex; align-items: center; gap: 12px; }
        .btn { background: var(--surface-hover); border: 1px solid var(--border-color); color: var(--text-main); padding: 8px 14px; border-radius: 6px; cursor: pointer; font-size: 0.85rem; font-weight: 500; display: inline-flex; align-items: center; gap: 6px; transition: all 0.2s; }
        .btn:hover { background: var(--accent-blue); color: white; border-color: var(--accent-blue); }
        
        /* Main Layout */
        .workspace { flex: 1; display: flex; position: relative; overflow: hidden; }
        
        /* Canvas & SVG */
        .canvas-area { flex: 1; position: relative; overflow: hidden; cursor: grab; background-image: radial-gradient(var(--border-color) 1px, transparent 1px); background-size: 24px 24px; }
        .canvas-area:active { cursor: grabbing; }
        svg { width: 100%; height: 100%; }

        /* Sidebar Info */
        .sidebar { width: 340px; background-color: var(--surface); border-left: 1px solid var(--border-color); display: flex; flex-direction: column; padding: 20px; overflow-y: auto; z-index: 5; }
        .sidebar h2 { font-size: 1rem; color: var(--accent-blue); margin-bottom: 12px; text-transform: uppercase; letter-spacing: 0.5px; }
        .desc-box { background: var(--bg-color); padding: 14px; border-radius: 8px; font-size: 0.85rem; color: var(--text-muted); line-height: 1.5; margin-bottom: 20px; border: 1px solid var(--border-color); }
        .node-details { background: var(--bg-color); padding: 16px; border-radius: 8px; border-left: 4px solid var(--accent-green); display: none; }
        .node-details.active { display: block; }
        .node-details h3 { font-size: 1rem; margin-bottom: 8px; color: var(--text-main); }
        .node-details p { font-size: 0.85rem; color: var(--text-muted); line-height: 1.4; margin-bottom: 6px; }
        
        /* SVG Nodes Styling */
        .node-box { rx: 10; ry: 10; stroke-width: 2; transition: all 0.2s; cursor: pointer; }
        .node-box:hover { filter: drop-shadow(0 0 10px rgba(56, 189, 248, 0.5)); stroke: var(--accent-blue); }
        .node-title { font-weight: bold; font-size: 14px; fill: #ffffff; pointer-events: none; }
        .node-sub { font-size: 11px; fill: #94a3b8; pointer-events: none; }
        .node-tag { font-size: 10px; font-weight: bold; fill: #ffffff; }
        .connection-line { stroke: #475569; stroke-width: 2; stroke-dasharray: 4,4; animation: dash 30s linear infinite; fill: none; }
        .connection-line:hover { stroke: var(--accent-blue); stroke-width: 3; stroke-dasharray: none; }
        .connection-label { font-size: 11px; fill: var(--text-muted); background: var(--bg-color); }
        
        /* Controls Overlay */
        .controls-overlay { position: absolute; bottom: 20px; left: 20px; display: flex; gap: 8px; background: var(--surface); padding: 6px; border-radius: 8px; border: 1px solid var(--border-color); box-shadow: 0 4px 12px rgba(0,0,0,0.3); }
    </style>
</head>
<body>

<header>
    <div class="logo-area">
        <span class="badge">ARCHIFY INTERACTIVE</span>
        <span class="title">{TITLE}</span>
    </div>
    <div class="toolbar-actions">
        <button class="btn" onclick="toggleTheme()">🌓 Alternar Tema</button>
        <button class="btn" onclick="resetView()">🎯 Centralizar</button>
        <button class="btn" onclick="window.print()">🖨️ Exportar / Imprimir</button>
    </div>
</header>

<div class="workspace">
    <div class="canvas-area" id="canvas">
        <svg id="diagram-svg" viewBox="0 0 1200 800">
            <defs>
                <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                    <path d="M 0 0 L 10 5 L 0 10 z" fill="#38bdf8" />
                </marker>
            </defs>
            <g id="viewport-group">
                <!-- Conexões -->
                {CONNECTIONS_SVG}
                <!-- Nós / Componentes -->
                {NODES_SVG}
            </g>
        </svg>

        <div class="controls-overlay">
            <button class="btn" onclick="zoom(1.2)">➕</button>
            <button class="btn" onclick="zoom(0.8)">➖</button>
            <button class="btn" onclick="resetView()">🔄</button>
        </div>
    </div>

    <div class="sidebar">
        <h2>Visão Arquitetural</h2>
        <div class="desc-box">
            {DESCRIPTION}
        </div>

        <h2>Componente Selecionado</h2>
        <div class="node-details" id="node-info">
            <h3 id="info-title">Clique em um componente</h3>
            <p id="info-type"><strong>Camada:</strong> -</p>
            <p id="info-desc">Selecione qualquer elemento no diagrama para inspecionar tecnologias, portas, responsabilidades e fluxos.</p>
        </div>
    </div>
</div>

<script>
    // Theme Toggle
    function toggleTheme() {
        const doc = document.documentElement;
        const current = doc.getAttribute('data-theme');
        doc.setAttribute('data-theme', current === 'dark' ? 'light' : 'dark');
    }

    // Interactive Zoom and Pan
    let scale = 1;
    let translateX = 0;
    let translateY = 0;
    let isPanning = false;
    let startX = 0;
    let startY = 0;

    const viewport = document.getElementById('viewport-group');
    const canvas = document.getElementById('canvas');

    function updateTransform() {
        viewport.setAttribute('transform', `translate(${translateX}, ${translateY}) scale(${scale})`);
    }

    function zoom(factor) {
        scale *= factor;
        updateTransform();
    }

    function resetView() {
        scale = 1;
        translateX = 0;
        translateY = 0;
        updateTransform();
    }

    canvas.addEventListener('mousedown', (e) => {
        if (e.target.closest('.controls-overlay')) return;
        isPanning = true;
        startX = e.clientX - translateX;
        startY = e.clientY - translateY;
    });

    window.addEventListener('mousemove', (e) => {
        if (!isPanning) return;
        translateX = e.clientX - startX;
        translateY = e.clientY - startY;
        updateTransform();
    });

    window.addEventListener('mouseup', () => { isPanning = false; });

    canvas.addEventListener('wheel', (e) => {
        e.preventDefault();
        const factor = e.deltaY < 0 ? 1.1 : 0.9;
        zoom(factor);
    });

    // Node Click Inspection
    function selectNode(id, title, type, desc, tag) {
        const info = document.getElementById('node-info');
        document.getElementById('info-title').textContent = title;
        document.getElementById('info-type').innerHTML = `<strong>Camada:</strong> ${type} ${tag ? '• <span class="badge">' + tag + '</span>' : ''}`;
        document.getElementById('info-desc').textContent = desc;
        info.classList.add('active');
    }
</script>
</body>
</html>
"""

def generate_interactive_diagram(config, output_html):
    title = config.get("title", "Arquitetura do Sistema")
    description = config.get("description", "Apresentação visual interativa gerada pelo Archify / Reverse Engineering Pro.")
    
    nodes_svg = []
    for node in config.get("nodes", []):
        nid = node["id"]
        x, y = node["pos"]
        w, h = node.get("size", [160, 70])
        label = node["label"]
        sublabel = node.get("sublabel", "")
        ntype = node.get("type", "backend")
        tag = node.get("tag", "")
        desc = node.get("description", "Sem descrição adicional.")

        # Cores por camada
        colors = {
            "client": {"fill": "#1e3a8a", "stroke": "#38bdf8"},
            "gateway": {"fill": "#312e81", "stroke": "#818cf8"},
            "backend": {"fill": "#064e3b", "stroke": "#34d399"},
            "database": {"fill": "#701a75", "stroke": "#f472b6"},
            "engine": {"fill": "#78350f", "stroke": "#fbbf24"},
            "service": {"fill": "#1e293b", "stroke": "#94a3b8"}
        }
        c = colors.get(ntype, colors["backend"])

        escaped_desc = desc.replace("'", "\\'")
        escaped_label = label.replace("'", "\\'")

        node_code = f"""
        <g onclick="selectNode('{nid}', '{escaped_label}', '{ntype}', '{escaped_desc}', '{tag}')">
            <rect class="node-box" x="{x}" y="{y}" width="{w}" height="{h}" fill="{c['fill']}" stroke="{c['stroke']}" />
            <text class="node-title" x="{x + 15}" y="{y + 28}">{label}</text>
            <text class="node-sub" x="{x + 15}" y="{y + 48}">{sublabel}</text>
        """
        if tag:
            node_code += f"""
            <rect x="{x + w - 85}" y="{y + 8}" width="75" height="18" rx="4" fill="{c['stroke']}" opacity="0.8" />
            <text class="node-tag" x="{x + w - 48}" y="{y + 21}" text-anchor="middle">{tag}</text>
            """
        node_code += "</g>"
        nodes_svg.append(node_code)

    connections_svg = []
    for conn in config.get("connections", []):
        x1, y1 = conn["from"]
        x2, y2 = conn["to"]
        label = conn.get("label", "")
        conn_code = f"""
        <g>
            <line class="connection-line" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#arrow)" />
        """
        if label:
            mx = (x1 + x2) / 2
            my = (y1 + y2) / 2
            conn_code += f"""
            <text class="connection-label" x="{mx}" y="{my - 6}" text-anchor="middle">{label}</text>
            """
        conn_code += "</g>"
        connections_svg.append(conn_code)

    html = HTML_TEMPLATE.replace("{TITLE}", title)
    html = html.replace("{DESCRIPTION}", description)
    html = html.replace("{NODES_SVG}", "\n".join(nodes_svg))
    html = html.replace("{CONNECTIONS_SVG}", "\n".join(connections_svg))

    with open(output_html, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"[+] Diagrama interativo Archify gerado com sucesso em: {output_html}")

if __name__ == "__main__":
    if len(sys.argv) > 2:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            cfg = json.load(f)
        generate_interactive_diagram(cfg, sys.argv[2])
    else:
        print("Uso: python generate_archify_interactive.py <config.json> <output.html>")
