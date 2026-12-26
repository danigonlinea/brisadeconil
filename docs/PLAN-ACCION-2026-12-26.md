# Plan de acción — 2026-12-26

Estado verificado sobre `origin/main` (Node 26.15.1): PR #86–#92 mergeados y desplegados; `docs/analisis-repositorio-y-siguientes-pasos.md` y `docs/research-conil.md` actualizados al estado real.

## Ya resuelto (no rehacer)

- Integridad SEO: `scripts/audit-build-seo.py dist` en CI y `validate.sh`; 60 páginas, 0 problemas.
- Traducciones recíprocas ES/EN/DE: 15×3 posts, 0 problemas.
- Consentimiento explícito Aceptar / Solo lo esencial, sin scroll, con revocación; formulario directo a Web3Forms.
- Auditoría de dependencias: 0 vulnerabilidades (`css-select ^7` override, PR #90).
- `openspec/changes/seo-content-from-search-queries` archivado en `openspec/changes/archive/2026-12-26-seo-content-from-search-queries/`; casillas auditadas (CTA estándar añadido a posts de perros ES/EN/DE, Roche EN/DE, mercado DE y guía de playas ES; frase exacta y H2 «Frontera» en las tres guías; resto diferido abajo).

## Decisiones del dueño (no tomadas por agentes)

1. **Posts de perros**: añadir requisito de correa y distancias andando desde el apartamento; requiere confirmar normativa municipal y datos reales. Recomendación: redactar en ES y traducir a EN/DE en el mismo ciclo.
2. **CTA reforzado Mercado de Abastos**: copy propuesto en OpenSpec («Reserva y despierta a pasos del mercado»); hoy conserva el CTA estándar de disponibilidad.
3. **Fotos propias**: no hay foto del mirador de Roche ni imágenes destacadas en `public/gallery/` (solo 11 fotos del apartamento). Recomendación: sesión de fotos y usar `image` + `imageAlt` en frontmatter; después `npm run optimize:gallery` si se añaden a la galería.
4. **Formulario Web3Forms**: confirmar que un envío real llega al correo del anfitrión en producción.
5. **Testimonios**: ya no existen placeholders en `src/content/` (se eliminaron en `4039d23`), así que no hay nada que inventar ni borrar. Recomendación: si se quiere prueba social, recopilar 3–5 reseñas reales verificadas (Google/Booking) con permiso escrito y añadirlas como valores en `src/content/{es,en,de}.ts`; mientras tanto, no reabrir la sección.

## Por revisar (bajo riesgo, siguientes pasos)

1. Sección 5 de `docs/research-conil.md`: ya refleja 15×3 posts; revisar si conviene anotar los posts publicados después de agosto (Navidad, enero, noviembre, etc.).
2. GA4 y Search Console: revisar datos reales para elegir el siguiente contenido del calendario editorial.
3. `scripts/` y `validate.sh` siguen en bash/python; no hay necesidad medida de reescribir runtime (sin ganancia demostrada).
4. Revisar periódicamente `npm audit` en CI tras nuevas advisories (el override `css-select ^7` cubre `domutils@4.1.2`).

## WIP conservado: `git stash@{0}`

Contiene, del 6 de diciembre, cambios sin commitear ajenos a esta fase: `.agents/skills/update-dependencies/SKILL.md` y `scripts/update-dependencies.sh` (skill de actualización de dependencias npm, 18 + 78 líneas), más `AGENTS.md` (referencia al skill) y `.opencode/opencode.json` (`plugin: []`). No se ha borrado. Recomendación: integrarlo en un PR `chore(deps)` revisando antes el script (usa `gh pr merge` y `npm ci --strict-peer-deps`; validar con `bash -n` y una ejecución real) o descartarlo si se prefiere el flujo manual; decisión del dueño. No se aplica directamente porque el árbol de `main` ya tiene `AGENTS.md` actualizado a Node 26.15.1 y el skill no está referenciado allí.

## Descartado

- Crear suites de tests (unit/integration/e2e): prohibido por `AGENTS.md`; la verificación sigue siendo typecheck, lint, build y auditoría SEO.
- Pruebas de humo con Playwright: mismo motivo (`AGENTS.md`).
