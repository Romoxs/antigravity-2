#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gancho de Ciclo de Vida (Stop) — Escuela Telesecundaria Núm. 386 (Estándar v2.0)
Audita automáticamente cualquier archivo .docx creado o modificado recientemente
dentro del espacio de trabajo activo antes de que el agente finalice su turno.
"""

import json
import os
import re
import sys
import time
import zipfile
from xml.etree import ElementTree as ET

SKIP_DIRS = {
    ".git",
    "node_modules",
    "__pycache__",
    "venv",
    ".venv",
    "ECC",
    "dist",
    "build",
    ".next",
    ".cache",
    "backups",
}
MAX_DEPTH = 6
TIME_BUDGET_SEC = 8.0
RECENT_WINDOW_SEC = 300.0


def _extract_xml_text(raw_xml: str) -> str:
    try:
        root = ET.fromstring(raw_xml)
        return "".join(root.itertext())
    except Exception:
        return re.sub(r"<[^>]+>", " ", raw_xml)


def audit_docx(filepath: str) -> list[str]:
    issues: list[str] = []
    try:
        if not zipfile.is_zipfile(filepath):
            return issues
        with zipfile.ZipFile(filepath, "r") as zf:
            names = set(zf.namelist())

            # 1. Verificar etiqueta de idioma es-MX en word/styles.xml
            if "word/styles.xml" in names:
                styles_xml = zf.read("word/styles.xml").decode("utf-8", errors="ignore")
                if "es-MX" not in styles_xml:
                    issues.append('Falta etiqueta XML <w:lang w:val="es-MX"/> en word/styles.xml')

            # 2. Extraer texto de document.xml, encabezados y pies de página
            full_text_parts: list[str] = []
            footer_entries: list[tuple[str, str, str]] = []  # (name, raw_xml, plain_text)
            doc_xml = ""

            for name in sorted(names):
                is_doc = name == "word/document.xml"
                is_footer = name.startswith("word/footer") and name.endswith(".xml")
                is_header = name.startswith("word/header") and name.endswith(".xml")
                if not (is_doc or is_footer or is_header):
                    continue
                raw_xml = zf.read(name).decode("utf-8", errors="ignore")
                if is_doc:
                    doc_xml = raw_xml
                txt = _extract_xml_text(raw_xml)
                full_text_parts.append(txt)
                if is_footer:
                    footer_entries.append((name, raw_xml, txt))

            full_text = " ".join(full_text_parts)

            # 3. Verificar marca institucional DERRA en 14 pt específicamente en pies de página
            derra_footers = [(n, xml, txt) for n, xml, txt in footer_entries if "DERRA" in txt]
            if not derra_footers:
                issues.append("Falta la marca institucional obligatoria 'DERRA' en el pie de página (word/footer*.xml)")
            else:
                has_14pt = any(
                    re.search(r'<w:sz\b[^>]*\bw:val=["\']28["\']', xml)
                    for _, xml, _ in derra_footers
                )
                if not has_14pt:
                    issues.append("La marca 'DERRA' en el pie de página debe estar en tamaño 14 pt (w:sz w:val=\"28\")")

            # 4. Verificar anglicismos y ortografía es-MX (excluyendo URLs para evitar falsos positivos)
            clean_text = re.sub(r"https?://\S+", " ", full_text)
            if re.search(r"\bexit\s+ticket\b", clean_text, re.IGNORECASE):
                issues.append("Contiene el anglicismo 'exit ticket' (usar 'boleto de salida')")
            if re.search(r"\bland\s+art\b", clean_text, re.IGNORECASE):
                issues.append("Contiene el anglicismo 'land art' (usar 'Arte de la tierra')")
            if re.search(r"(?<!exit\s)\bticket\b", clean_text, re.IGNORECASE):
                issues.append("Contiene el anglicismo 'ticket' (usar 'boleto' o 'boleto de salida')")
            if re.search(r"\bguión\b", clean_text, re.IGNORECASE):
                issues.append("Ortografía incorrecta: 'guión' con tilde (usar 'guion' sin tilde)")
            if re.search(r"\bpodcast\b", clean_text, re.IGNORECASE):
                issues.append("Ortografía incorrecta: 'podcast' sin tilde (usar 'pódcast' con tilde)")

            # 5. Verificar hoja Tamaño Carta Horizontal (11.0" / 15840 dxa) en planeaciones de 8 columnas
            upper_text = full_text.upper()
            if "PROYECTO PARCIAL DE AULA" in upper_text or "FICHA DE IDENTIFICACIÓN" in upper_text:
                if "landscape" not in doc_xml or "15840" not in doc_xml:
                    issues.append(
                        'La planeación de 8 columnas debe usar Tamaño Carta Horizontal (<w:pgSz w:w="15840" w:h="12240" w:orient="landscape"/>)'
                    )

    except Exception:
        return []
    return issues


def main() -> None:
    start_time = time.monotonic()
    try:
        raw_input = sys.stdin.read()
        if not raw_input.strip():
            print("{}")
            return
        payload = json.loads(raw_input)
    except Exception:
        print("{}")
        return

    # Evitar bucles infinitos: si ya hay una continuación activa o no es parada normal, permitir parar
    if payload.get("continuationActive", False):
        print("{}")
        return
    if not payload.get("fullyIdle", True):
        print("{}")
        return
    term_reason = payload.get("terminationReason", "")
    if term_reason and term_reason not in ("NO_TOOL_CALL", "model_stop"):
        print("{}")
        return

    workspaces: list[str] = []
    for ws in payload.get("workspacePaths") or []:
        if ws and ws not in workspaces:
            workspaces.append(ws)
    cwd = payload.get("cwd")
    if cwd and cwd not in workspaces:
        workspaces.append(cwd)

    now = time.time()
    all_findings: list[str] = []
    seen_paths: set[str] = set()

    for ws in workspaces:
        if (time.monotonic() - start_time) >= TIME_BUDGET_SEC:
            break
        if not ws or not os.path.isdir(ws):
            continue
        base_depth = ws.rstrip(os.sep).count(os.sep)
        try:
            for root_dir, dirs, files in os.walk(ws):
                if (time.monotonic() - start_time) >= TIME_BUDGET_SEC:
                    break
                cur_depth = root_dir.rstrip(os.sep).count(os.sep) - base_depth
                if cur_depth >= MAX_DEPTH:
                    dirs[:] = []
                else:
                    dirs[:] = [
                        d
                        for d in dirs
                        if not d.startswith(".") and d not in SKIP_DIRS
                    ]
                for fname in files:
                    if not fname.lower().endswith(".docx") or fname.startswith("~$"):
                        continue
                    fpath = os.path.abspath(os.path.join(root_dir, fname))
                    if fpath in seen_paths:
                        continue
                    seen_paths.add(fpath)
                    try:
                        mtime = os.path.getmtime(fpath)
                    except OSError:
                        continue
                    if (now - mtime) <= RECENT_WINDOW_SEC:
                        issues = audit_docx(fpath)
                        if issues:
                            all_findings.append(f"{fname}: {'; '.join(issues)}")
        except Exception:
            continue

    if all_findings:
        reason = (
            "Auditoría automática ESTV386 (Gancho Stop v2.0): Se detectaron incumplimientos en documentos Word "
            "recién generados -> " + " | ".join(all_findings) + ". "
            "Corrige estos puntos (etiqueta XML es-MX, marca DERRA 14 pt en pie de página y cero anglicismos) antes de concluir."
        )
        print(json.dumps({"decision": "continue", "reason": reason}, ensure_ascii=False))
    else:
        print("{}")


if __name__ == "__main__":
    main()
