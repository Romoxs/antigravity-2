# antigravity-2 — Paquete Base de Mejoras Antigravity 2.0 (ESTV386)

Repositorio de arquitectura, ganchos de ciclo de vida, reglas institucionales, subagentes verificadores y documentación de mejora continua para el entorno de **Google Antigravity 2.0** utilizado en la **Escuela Telesecundaria Núm. 386 «Innovadores, Creativos, Auténticos»** (`C.C.T. 11ETV0383X`, Los Dolores, San Luis de la Paz, Guanajuato).

---

## Estructura del Repositorio

```text
antigravity-2/
├── README.md
├── .gitignore
├── agents/
│   ├── auditor-ceneval.md        # Calibrador psicométrico CENEVAL y reactivos RIMA
│   ├── auditor-nem.md            # Auditor pedagógico NEM (Fase 6 Telesecundaria)
│   ├── juridico-seg.md           # Asesor jurídico-normativo y de debido proceso (SEG)
│   └── verificador-derra.md      # Verificador técnico XML/PDF del Estándar v2.0
├── docs/
│   └── AUDITORIA_Y_MEJORAS_2026.md
├── hooks/
│   └── hooks.example.json        # Plantilla portable para ~/.gemini/config/hooks.json
├── rules/
│   └── AGENTS.md                 # Reglas globales Estándar v2.0 (es-MX, Carta Horizontal, Arial 12 pt)
└── scripts/
    ├── guardia_seguridad_estv386.py  # Gancho PreToolUse para comandos destructivos
    └── validador_hook_estv386.py     # Gancho Stop para auditoría automática de .docx
```

---

## Instalación Rápida en Configuración Global (`~/.gemini/config/`)

1. **Scripts y ganchos:**
   - Copia `scripts/validador_hook_estv386.py` y `scripts/guardia_seguridad_estv386.py` a `~/.gemini/config/scripts/`.
   - Toma `hooks/hooks.example.json` como base para `~/.gemini/config/hooks.json` ajustando la ruta al intérprete `python` de tu equipo si es necesario.
2. **Reglas globales:**
   - Copia `rules/AGENTS.md` a `~/.gemini/config/rules/AGENTS.md`.
3. **Subagentes especializados:**
   - Copia los archivos de `agents/*.md` a `~/.gemini/config/agents/`.

---

## Hoja de Ruta de Mejoras

- [x] Consolidar habilidades duplicadas y eliminar colisiones con comandos nativos (`/boost`, `/grill-me`).
- [x] Optimizar el gancho `Stop` (`validador_hook_estv386.py`) con límite de profundidad, presupuesto de tiempo, validación estricta de pie `DERRA` 14 pt y ortografía `es-MX`.
- [x] Incorporar guardia preventiva `PreToolUse` (`guardia_seguridad_estv386.py`) para `run_command`.
- [x] Documentar la auditoría de uso y el catálogo de herramientas de código abierto ([AUDITORIA_Y_MEJORAS_2026.md](docs/AUDITORIA_Y_MEJORAS_2026.md)).
- [ ] Empaquetar el conjunto completo de habilidades ESTV386 como complemento nativo unificado (`plugin.json`) cuando todas las rutas de recursos sean portables.
