# Análisis del repositorio y siguientes pasos

**Fecha de la actualización:** 26 de diciembre de 2026
**Repositorio:** Brisa de Conil
**Rama analizada:** `main` (`27f94ab`, tras PR #90–#92)

> Este documento sustituye al análisis del 6 de septiembre de 2026, que describía problemas ya resueltos. El seguimiento operativo está en `docs/PLAN-ACCION-2026-12-26.md`.

## Resumen ejecutivo

El repositorio está sano y los tres pasos que recomendaba el análisis anterior ya están aplicados y verificados: integridad SEO/multilingüe automatizada, consentimiento explícito de cookies y formulario alineado con GitHub Pages. No hace falta refactorizar la arquitectura. Los pendientes restantes son de contenido/fotos y decisiones del dueño.

## Estado verificado (26-12-2026)

- Stack: Astro 7.5.2 (SSG), React 19 en islas (formulario `client:idle`, galería `client:visible`), Node 26.15.1 (`.nvmrc`), tres locales ES/EN/DE.
- `npx astro check`: 0 errores, 0 warnings, 0 hints (52 ficheros).
- `npm run typecheck:react`: limpio.
- `npm run lint`: limpio (`--max-warnings=0`).
- `npm run build`: 60 páginas generadas (antes 38).
- `python3 scripts/audit-build-seo.py dist`: 60 páginas, 0 problemas (enlaces internos, canonical, JSON-LD, h1, hreflang/alternates). Corre en CI (`checks.yml`) y en `scripts/validate.sh`.
- Traducciones recíprocas ES/EN/DE: 45 posts (15×3), 0 problemas de reciprocidad o claves faltantes.
- `npm audit --audit-level=moderate`: 0 vulnerabilidades. Las 4 high de `astro→svgo→css-select→domutils` se corrigieron con el override `css-select ^7` (PR #90).
- FAQ: 24 preguntas por idioma, sin duplicados, respuestas reales (`pending: false`).
- Consentimiento: sin aceptación por scroll; solo botones explícitos («Aceptar» / «Solo lo esencial») y sección de revocación en la política de cookies.
- Formulario: POST directo a `https://api.web3forms.com/submit`; ya no hay intento previo contra `/api/contact/` (ruta dormida en `src/pages/api/contact.ts`, ignorada por Pages).
- Sin testimonios placeholder: se eliminaron en el commit `4039d23`; el check de placeholders de CI no encuentra restos en `src/content/`.

## Cambios respecto al análisis de septiembre

- Enlace roto de `conil-3-days-no-car` y slugs cruzados de `translations` corregidos (`c71b2a1`).
- Invitaciones a escribir/preguntar eliminadas del copy EN/DE (`#91` y revisión de copy).
- Auditar `dist/` tras el build y fallar CI ante regresiones SEO: implementado.
- Consentimiento y política de cookies reescritos para coincidir con la implementación.
- CSP sigue implementada como `<meta http-equiv="Content-Security-Policy">`; GitHub Pages no permite cabeceras HTTP propias.
- Node subido a 26.15.1; dependencias actualizadas (#87–#89) y audit en cero (#90).

## Debilidades que siguen abiertas

1. **Contenido de los posts de perros**: resuelto — normativa municipal real (ordenanza de playas 2024, temporada 1 mayo–31 octubre, playas urbanas 1 noviembre–30 abril, naturales prohibidas todo el año, correa/bozal) y distancias andando desde el apartamento verificadas (ver `docs/PLAN-ACCION-2026-12-26.md`).
2. **Fotos propias**: sigue abierto. No hay imagen destacada ni foto del mirador de Roche en `public/gallery/` (solo 11 fotos del apartamento); el frontmatter no usa `image`/`imageAlt`. Lista exacta de fotos que faltan y dónde van en `docs/PLAN-ACCION-2026-12-26.md`.
3. **Copy de CTA reforzado** en los posts del Mercado de Abastos: resuelto — aplicado en ES/EN/DE («Reserva y despierta a pasos del mercado» y sus equivalentes).
4. **Recepción real del correo** del formulario Web3Forms en producción: sigue pendiente del dueño; procedimiento de confirmación en `docs/PLAN-ACCION-2026-12-26.md`.
5. **Tests**: `AGENTS.md` prohíbe crear suites; la verificación sigue siendo typecheck, lint, build y auditoría SEO.

## Siguientes pasos

Ver `docs/PLAN-ACCION-2026-12-26.md` (priorizado, con responsable y estado de cada pendiente).
