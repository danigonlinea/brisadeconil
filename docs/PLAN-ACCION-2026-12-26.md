# Plan de acción — 2026-12-26

Estado verificado sobre `origin/main` (`e8fce9b`, Node 26.15.1): rama `chore/update-dependencies` ya integrada (PR #86, CI verde); PR #87–#89 también mergeados.

## Ya resuelto en main (no rehacer)

- Integridad SEO: `scripts/audit-build-seo.py dist` en CI y `validate.sh`; 60 páginas, 0 problemas.
- Traducciones recíprocas ES/EN/DE: 15×3 posts, 0 problemas (comprobado por script).
- Consentimiento: sin aceptación por scroll; botones explícitos Aceptar / Solo lo esencial; sección de revocación.
- Formulario: POST directo a Web3Forms; ya no hay intento previo a `/api/contact/`.
- Auditoría de dependencias: 4 vulnerabilidades high en `astro→svgo→css-select→domutils` corregidas en PR #90 (override `css-select ^7`).

## En curso (PRs abiertos)

- PR #90: `npm audit` high 4 → 0; gates locales verdes.
- PR #91: copy EN/DE de playas autocontenido (3 frases).

## Por revisar

- `docs/analisis-repositorio-y-siguientes-pasos.md` (6 sep): obsoleto; sus 3 pasos recomendados ya están aplicados. No usarlo para greps.
- `docs/research-conil.md` (ago): recuento de posts y traducciones desactualizado.
- `openspec/changes/seo-content-from-search-queries/tasks.md`: 30 casillas sin marcar / 14 marcadas; verificar qué queda real (FAQ ES/EN/DE y CTA de posts de Roche/playas) antes de archivar el cambio.
- Testimonios placeholder en `src/content/*.ts`: check informativo en CI; sigue sin reseñas reales.
- WIP preservado en `git stash` local: `.agents/skills/update-dependencies/` + cambio de `AGENTS.md` + `.opencode/opencode.json`; decidir si se integra o se descarta.

## Por implementar (orden recomendado, bajo riesgo)

1. Archivar `openspec/changes/seo-content-from-search-queries` tras auditar sus casillas pendientes y actualizar `openspec/specs/` si aporta requisitos nuevos.
2. Actualizar `docs/analisis-repositorio-y-siguientes-pasos.md` o sustituirlo por este plan; retirar referencias a CSP/consentimiento/formulario ya resueltos.
3. Revisar `docs/research-conil.md` (recuentos y traducciones).
4. Confirmar con el anfitrión el correo real de Web3Forms en producción y sustituir testimonios placeholder.
5. Evaluar imágenes destacadas propias para los posts (hoy sin `image`/`imageAlt`).
6. Revisar GA4/Search Console para decidir el siguiente contenido con datos.

## Descartado

- Crear suites de tests (unit/integration/e2e): prohibido por `AGENTS.md`; las verificación sigue siendo typecheck, lint, build y auditoría SEO.
