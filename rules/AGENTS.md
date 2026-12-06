# Reglas Globales Automáticas — Escuela Telesecundaria Núm. 386 (Estándar v2.0)

Para toda solicitud de planificación didáctica, secuencias por proyectos (PPA/PA) o documentos `.docx` de la **Escuela Telesecundaria Núm. 386 «Innovadores, Creativos, Auténticos»** (`C.C.T. 11ETV0383X`, `Zona Escolar 527`, `Sector 06`, `Los Dolores, San Luis de la Paz, Guanajuato`), el agente **DEBE APLICAR EN AUTOMÁTICO Y SIN EXCEPCIÓN** las siguientes reglas:

## 1. Idioma Estricto: Español de México (`es-MX`)
- **Cero inglés o anglicismos**: Nunca incluir subtítulos bilingües en inglés ni préstamos innecesarios. Usar siempre vocabulario y ortografía oficial mexicana/SEP: ***boleto de salida*** (nunca *ticket*), ***Guion*** (sin tilde), ***pódcast*** (con tilde), ***Arte de la tierra*** (en vez de *Land art*).
- **Etiqueta XML de Idioma en Word**: Todo archivo `.docx` generado con `python-docx` debe inyectar `<w:lang w:val="es-MX" w:eastAsia="es-MX" w:bidi="es-MX"/>` en `word/styles.xml` (`w:docDefaults` y estilo `Normal`) para evitar subrayados rojos de ortografía en Microsoft Word.

## 2. Formato de Página: Tamaño Carta Horizontal de Máxima Amplitud (`11.0" × 8.5"`)
- Toda planificación o secuencia didáctica de 8 columnas debe generarse en **Hoja Tamaño Carta Horizontal** (`11.0 in × 8.5 in`) forzando a nivel XML `<w:pgSz w:w="15840" w:h="12240" w:orient="landscape"/>`.
- **Márgenes estrechos para aprovechar al máximo las columnas**: Izquierdo `0.30 in`, Derecho `0.30 in`, Superior `0.40 in`, Inferior `0.40 in`.
- **Ancho útil de tabla**: **`10.40 pulgadas`** (`[0.95, 2.25, 1.40, 1.35, 1.30, 1.10, 1.00, 1.05]` in en las 8 columnas).

## 3. Jerarquía Tipográfica Oficial en Arial (Cuerpo 12 pt)
- **Cuerpo general del texto**: **`12 pt` Arial** en todas las celdas de tabla, actividades de Inicio/Desarrollo/Cierre, guion docente, materiales, prompts de Gemini Pro, páginas de *Saberes Disciplinares*, PDA, evaluación, tareas y descriptores de rúbrica.
- **Encabezados y Títulos**:
  - Título Principal de Portada: **`16 pt` Negrita**
  - Título de Proyecto Parcial de Aula (`📂 PROYECTO PARCIAL DE AULA`): **`15 pt` Negrita**
  - Subtítulo de Ficha de Proyecto Académico (`🔷 FICHA DE IDENTIFICACIÓN`) y Validación: **`14 pt` Negrita**
  - Marca Institucional en Pie de Página (**`DERRA`**): **`14 pt` Negrita (`#808080`)**
  - Subtítulo de Rúbrica Socioformativa (`📊 RÚBRICA SOCIOFORMATIVA`): **`13.5 pt` Negrita**
  - Subtítulo Metodológico de Portada: **`13 pt` Negrita**
  - Encabezados de Columna y Etiquetas Clave: **`12.5 pt` Negrita**

## 4. Motor Oficial Preinstalado (`planificador-8col-estv386`)
- Para compilar o actualizar cualquier planeación de 1.°, 2.° o 3.° Grado (Trimestres 1, 2 o 3), utilizar por defecto la skill global **`planificador-8col-estv386`** (`~/.gemini/config/skills/planificador-8col-estv386/scripts/cli_planificador_8col.py`), que ya integra los 144 PPAs y 432 PAs depurados en `resources/curriculo_432_pas_estv386.json` y el escudo oficial en `resources/escudo_telesecundaria_386.png`.
