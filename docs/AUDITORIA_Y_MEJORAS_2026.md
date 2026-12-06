# Auditoría y Plan de Mejoras — Antigravity 2.0 (ESTV386)

**Fecha de auditoría:** 5 de diciembre de 2026  
**Ámbito:** Ecosistema pedagógico, documental y de automatización de la Escuela Telesecundaria Núm. 386 «Innovadores, Creativos, Auténticos» (`C.C.T. 11ETV0383X`, Los Dolores, San Luis de la Paz, Guanajuato).

---

## 1. Hallazgos del Perfil de Uso

* **Volumen observado:** 180 conversaciones registradas (123 sesiones raíz y 57 ejecuciones anidadas de subagentes/enjambres hasta profundidad 5), con 33,011 pasos totales (promedio de 183.4 pasos por sesión).
* **Flujos de mayor frecuencia (sobre 123 sesiones indexadas):**
  1. Planificación didáctica NEM / PPA / PA de 8 columnas (89 %).
  2. Compilación y auditoría de documentos Microsoft Word `.docx` (62 %).
  3. Formularios interactivos PDF AcroForm (54 %).
  4. Comprensión lectora y *Múltiples Lenguajes* (38 %).
  5. Integración con NotebookLM mediante MCP (29 %).
  6. Códigos QR, reactivos RIMA/CENEVAL, oficios/actas escolares y Proyectos de Integración Comunitaria (PIC).
* **Desajuste detectado:** 5 complementos científicos y `firebase` aportaban más de 60 habilidades al presupuesto de contexto con uso prácticamente nulo (0 a 1 sesión), desplazando al subagente integrado de navegación (`browser`).

---

## 2. Mejoras Implementadas

1. **Consolidación de habilidades personalizadas (22 → 18):**
   * Fusión de `boost` dentro de `calibrar-rima` (eliminando colisión con `/boost` nativo).
   * Renombramiento de `grill-me` a `entrevista-estv386` (liberando `/grill-me` nativo).
   * Absorción de los alias ligeros (`lectura` → `comprension`, `remedio` → `intervencion`, `word` → `imprimir`) dentro de las descripciones canónicas.
2. **Actualización del gancho `Stop` (`validador_hook_estv386.py`):**
   * Exclusión de carpetas pesadas (`.git`, `node_modules`, `ECC`, `backups`, etc.), profundidad máxima de 6 niveles y límite de tiempo de 8 s para no agotar el tiempo máximo de 15 s.
   * Validación real de `DERRA` específicamente en los pies de página (`word/footer*.xml`) con tamaño `14 pt` (`w:sz w:val="28"`).
   * Detección de anglicismos y ortografía `es-MX` (*exit ticket*, *ticket*, *land art*, *guión*, *podcast*) ignorando enlaces URL, más verificación de hoja Carta Horizontal (`15840` dxa) en planeaciones de 8 columnas.
3. **Nuevo gancho de seguridad `PreToolUse` (`guardia_seguridad_estv386.py`):**
   * Intercepta comandos potencialmente destructivos en `run_command` (borrado recursivo en raíces críticas, `git push --force`, `git reset --hard`, descarga y ejecución entubada en consola, utilidades de disco y posible exfiltración de credenciales) solicitando confirmación explícita (`force_ask`).
4. **Limpieza de configuración:**
   * Eliminación de copia duplicada de `mcp_config.json`, archivo `GEMINI.md` vacío y proyectos obsoletos sin referencias en el historial.

---

## 3. Complementos Recomendados para Desactivar en la Interfaz

Para recuperar presupuesto de contexto en Antigravity, se recomienda desactivar desde **Personalizaciones / Complementos** aquellos paquetes ajenos a la operación escolar diaria:

* `chemistry` (14 habilidades)
* `genomics` (18 habilidades)
* `structural-biology` (16 habilidades, regla global y servidor MCP)
* `scientific-literature` (11 habilidades)
* `science-overview` (1 habilidad)
* `firebase`
* `netlify` (16 habilidades y servidor MCP sin sesión iniciada)
* `android-cli-plugin` (3 habilidades, opcional si no se compilan aplicaciones Android)

En contraste, resultan altamente afines al flujo real los complementos oficiales de **Google Drive** y **Google Docs** del catálogo de Antigravity.

---

## 4. Catálogo de Herramientas de Código Abierto en GitHub

| Repositorio | Lenguaje | Utilidad para este entorno |
| :--- | :--- | :--- |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | JS / Python | Arquitectura de referencia para ganchos de seguridad (*GateGuard*), presupuesto de contexto y aprendizaje continuo. |
| [affaan-m/agentshield](https://github.com/affaan-m/agentshield) | TypeScript | Auditoría de seguridad estática para configuraciones de agentes, ganchos, permisos y servidores MCP. |
| [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast) | TypeScript | Acelerador MCP para Google Antigravity orientado a reducir turnos y consumo de cuota en sesiones extensas. |
| [jlcodes99/vscode-antigravity-cockpit](https://github.com/jlcodes99/vscode-antigravity-cockpit) | TypeScript | Extensión de VS Code para monitorear cuotas y consumo de modelos en tiempo real. |
| [google-antigravity/antigravity-sdk-python](https://github.com/google-antigravity/antigravity-sdk-python) | Python | SDK oficial para automatizar en lote flujos de generación y verificación documental. |
| [rmyndharis/antigravity-skills](https://github.com/rmyndharis/antigravity-skills) | JavaScript | Colección abierta de habilidades para Antigravity útil como referencia de modularización. |
| [GongRzhe/Office-Word-MCP-Server](https://github.com/GongRzhe/Office-Word-MCP-Server) | Python | Servidor MCP especializado en creación, lectura y edición de documentos `.docx`. |
| [nfsarch33/pdf-mcp-server](https://github.com/nfsarch33/pdf-mcp-server) | Python | Servidor MCP y CLI local para formularios PDF, OCR, firmas y extracción de tablas. |
