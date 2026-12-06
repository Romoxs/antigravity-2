#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gancho de Seguridad (PreToolUse -> run_command) — Escuela Telesecundaria Núm. 386
Intercepta comandos potencialmente destructivos o sensibles en entornos con autonomía elevada
y exige confirmación explícita del usuario (`force_ask`) antes de ejecutarlos.
"""

import json
import re
import sys

SECURITY_RULES: list[tuple[str, re.Pattern[str]]] = [
    (
        "borrado recursivo en ruta crítica",
        re.compile(
            r"(?:rm\s+-[a-z]*r[a-z]*f[a-z]*\s+(?:/|~|c:\\|\$home)"
            r"|remove-item\b.*-recurse.*(?:\bc:\\\s*$|\bc:\\windows\b|\bc:\\users\\[^\\/\s]+\\\s*$|\.gemini\\\s*$))",
            re.IGNORECASE,
        ),
    ),
    (
        "operación destructiva de Git (force push, reset --hard o clean -fd)",
        re.compile(
            r"(?:git\s+push\b.*(?:--force|-f\b)|git\s+reset\s+--hard\b|git\s+clean\s+-[a-z]*f[a-z]*d)",
            re.IGNORECASE,
        ),
    ),
    (
        "descarga y ejecución remota directa en consola",
        re.compile(
            r"\b(?:curl|wget|irm|invoke-webrequest|invoke-restmethod)\b.*\|\s*(?:sh|bash|iex|invoke-expression)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "comando crítico de sistema o disco",
        re.compile(
            r"\b(?:format\s+[a-z]:|diskpart|bcdedit|shutdown\s+/[sr])\b",
            re.IGNORECASE,
        ),
    ),
    (
        "posible exposición o envío externo de credenciales",
        re.compile(
            r"(?:gh\s+auth\s+token|\.ssh[/\\]id_|cmdkey\s+/list).*(?:curl|invoke-restmethod|invoke-webrequest|\bnc\b)",
            re.IGNORECASE,
        ),
    ),
]


def _extract_command(payload: dict) -> str:
    args = payload.get("toolCall", {}).get("args", {})
    if not isinstance(args, dict):
        return ""
    for key in ("CommandLine", "command", "cmd"):
        val = args.get(key)
        if isinstance(val, str) and val.strip():
            return val
    return ""


def main() -> None:
    try:
        raw_input = sys.stdin.read()
        if not raw_input.strip():
            print(json.dumps({"decision": "allow"}))
            return
        payload = json.loads(raw_input)
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return

    cmd = _extract_command(payload)
    if not cmd:
        print(json.dumps({"decision": "allow"}))
        return

    for label, pattern in SECURITY_RULES:
        if pattern.search(cmd):
            out = {
                "decision": "force_ask",
                "reason": (
                    f"Guardia de seguridad ESTV386: se detectó un comando potencialmente destructivo "
                    f"o sensible ({label}). Confirma explícitamente antes de ejecutarlo."
                ),
            }
            print(json.dumps(out, ensure_ascii=False))
            return

    print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
