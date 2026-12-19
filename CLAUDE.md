## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, use the graph before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. For a precise structural lookup, run a terse `file:line` command — `graphify def NAME`, `graphify callers NAME` / `graphify callees NAME` (add `--depth 3` for callers of callers), `graphify chain FROM TO`, `graphify importers FILE`, `graphify tests NAME`, or `graphify outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. Use `graphify query "<question>"` for a broad question about how a feature spans files. Read raw files only for the lines these commands point to. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.

## Memoria del proyecto (Graphify): consulta y actualización

El grafo `graphify-out/graph.json` indexa la guía oficial (PDF), el README principal y los README de las cuatro entregas. Es un proyecto sobre todo documental: el conocimiento viene de documentos, no de código. Las etiquetas de los nodos están en español (por ejemplo "Matriz de riesgos", "Entrega 3: Seguridad en bases de datos", "Organización del caso: sin definir").

Antes de responder o modificar el proyecto:
- Consulta primero el grafo con `graphify query "<pregunta>"`, `graphify explain "<concepto>"` o `graphify path "<A>" "<B>"`. Cada nodo indica su archivo y su sección de origen; abre el archivo original solo en esa sección.
- `graphify section` no aplica aquí: los documentos se indexan por extracción semántica, sin nodos de encabezado.
- El grafo es un índice, no la fuente: verifica en el archivo original cualquier dato que vaya a un entregable.

Cuándo actualizar el grafo:

| Cambio | Acción |
|---|---|
| Se agregan, modifican o eliminan documentos (`.md`, `.pdf`, `.docx`, imágenes de diagramas) | `/graphify . --update` en Claude Code: re-extrae solo lo que cambió (Claude hace la extracción; no requiere API key) |
| Se agregan o modifican scripts SQL, código o configuración | `graphify update .` (sin LLM); el hook post-commit de Git lo ejecuta tras cada commit |
| Se eliminan archivos y `--update` se niega a reducir el grafo | `/graphify . --force` (reconstrucción completa) |
| Al cerrar cada entrega | `/graphify . --update`, `graphify export wiki` y revisar `graphify-out/GRAPH_REPORT.md` |

Tras cualquier actualización que cambie el grafo, regenera la wiki con `graphify export wiki`: ni los hooks ni `graphify update .` la regeneran, y el comando elimina por sí solo los artículos obsoletos. La wiki lista las relaciones sin dirección; para ver el sentido (`-->` / `<--`) usa `graphify explain`.

`CLAUDE.md` y `.claude/` están excluidos del grafo mediante `.graphifyignore`; los archivos de graphify en `.agents/` (reglas y workflow de Antigravity) los excluye graphify automáticamente.
