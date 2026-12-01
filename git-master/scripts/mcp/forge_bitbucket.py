#!/usr/bin/env python3
"""Servidor MCP bitbucket (stdio). Autor: Charles Corrêa."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forge_core import serve

if __name__ == "__main__":
    serve("bitbucket")

