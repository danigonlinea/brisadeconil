# Plan de acción — 2026-12-26

Estado verificado sobre `main` (Node 26.15.1): PR #86–#93 mergeados y desplegados; decisiones del dueño aplicadas en esta rama (posts de perros, CTA del mercado, integración del `stash@{0}`) y pendientes de fotos y confirmación de Web3Forms documentados abajo.

## Ya resuelto (no rehacer)

- Integridad SEO: `scripts/audit-build-seo.py dist` en CI y `validate.sh`; 60 páginas, 0 problemas.
- Traducciones recíprocas ES/EN/DE: 15×3 = 45 posts, 0 problemas.
- Consentimiento explícito Aceptar / Solo lo esencial, sin scroll, con revocación; formulario directo a Web3Forms.
- Auditoría de dependencias: 0 vulnerabilidades (`css-select ^7` override, PR #90).
- `openspec/changes/seo-content-from-search-queries` archivado en `openspec/changes/archive/2026-12-26-seo-content-from-search-queries/`; casillas auditadas.
- **Posts de perros (ES/EN/DE)**: normativa municipal real y distancias andando añadidas.
  - Normativa: **Ordenanza de Usos y Aprovechamientos de las Playas del término municipal de Conil de la Frontera** (aprobada el 15-10-2024, publicada en el BOP de Cádiz nº 208 de 28-10-2024). Art. 4: temporada de playas del 1 de mayo al 31 de octubre. Art. 17: prohibidos los animales en playas y zonas de baño durante la temporada; playas naturales prohibidas todo el año; fuera de temporada, permitidos solo en las **playas urbanas** (Bateles, Fontanilla, Fuente del Gallo y Roche, según la infografía municipal), del 1 de noviembre al 30 de abril, remitiendo a la **Ordenanza Municipal Reguladora de la Tenencia de Animales de Compañía** (art. 12): correa obligatoria con collar homologado e identificación; más de 20 kg con bozal, correa resistente y no extensible y adulto capacitado; exentos perros guía y de salvamento. Excrementos: recogida inmediata (Ordenanza Municipal sobre Protección Ambiental, art. 294). El post enlaza la noticia del Ayuntamiento con la ordenanza: https://www.conildelafrontera.es/noticias/715-ordenanza-de-usos-y-aprovechamientos-de-las-playas
  - Corrección de datos: El Palmar es término de Vejer de la Frontera (no de Conil) y las calas de Roche son playas naturales (prohibidas todo el año), no zona tolerante.
  - Distancias a pie desde C/ Rosa de los Vientos, frente al Mercado de Abastos (36.2793, -6.0883), con ruta peatonal de OpenStreetMap (Valhalla, consultado el 26-12-2026), a paso tranquilo: Los Bateles 0,8 km al acceso más cercano (9-10 min) / 1,1 km al centro (13 min); La Fontanilla 0,8 km al extremo sur (9-10 min) / 1,5 km al centro (18 min); Fuente del Gallo 2,5 km (30 min); Roche 9,9 km por el sendero de los acantilados (~2 h; 11 km / ~30 min en coche); Castilnovo 2,1 km (24 min); Cala del Puntalejo 3,3 km (40 min); Cala del Aceite 5,0 km (~62 min).
- **CTA reforzado del Mercado de Abastos (ES/EN/DE)**: aplicado el copy propuesto en el OpenSpec: «Reserva y despierta a pasos del mercado» / «Book and wake up steps from the market» / «Buche und erwache Schritte vom Markt entfernt».
- **`stash@{0}`**: integrado en la rama `chore/update-dependencies-skill`: skill `.agents/skills/update-dependencies/` (SKILL.md + script), referencia en `AGENTS.md` y `.opencode/opencode.json` con `plugin: []`. Validado con `bash -n` y los gates de la rama.
- **`docs/research-conil.md` (2026-12-27)**: corregida la distancia andando al Faro de Roche en la sección 6 (~9,9 km / ~2 h desde el apartamento según OSM) y añadida en la sección 5 la tabla con los 7 posts publicados después de agosto de 2026 (con slugs ES/EN/DE verificados).

## Pendiente del dueño (no puede hacerlo un agente)

### 1. Fotos propias — exactamente qué falta y dónde

Estado actual: `public/gallery/` solo contiene 11 fotos del apartamento (`aseo-cara-1`, `azotea-comunitaria`, `cocina-cara-1/2/3`, `dormitorio-cara-a/b`, `entrada`, `recibidor`, `salon-cara-1/2`); `public/images/` no existe; ningún post del blog declara `image`/`imageAlt`, así que los 45 posts no muestran imagen destacada y su OG cae a `public/og-image.jpg`.

| Foto que falta | Dónde va | Cómo |
|---|---|---|
| **Mirador de los acantilados de Roche** (vista de las calas/acantilado desde el mirador). Es requisito del OpenSpec archivado (CNT-6). | `src/content/blog/senderismo-acantilados-de-roche.md`, `src/content/blog-en/hiking-roche-cliffs.md`, `src/content/blog-de/wanderung-klippen-roche.md` | Guardar en `public/images/blog/roche-mirador.jpg` (crear la carpeta) y añadir en el frontmatter de los tres ficheros `image: "/images/blog/roche-mirador.jpg"` + `imageAlt: "<alt descriptivo>"`. Se renderiza como imagen destacada y alimenta `BlogPosting`/OG. |
| **Puestos del Mercado de Abastos** (pescadería, frutería/verdulería, barras del interior) — recomendado por `docs/research-conil.md` (post #6) | `src/content/blog/mercado-de-abastos-de-conil.md`, `src/content/blog-en/conil-food-market-guide.md`, `src/content/blog-de/markt-von-conil.md` | `public/images/blog/mercado-*.jpg` + `image`/`imageAlt` en el frontmatter; opcionalmente una imagen inline en el cuerpo con `![alt](/images/blog/mercado-….jpg)`. |
| **Imagen destacada del post de perros** (opcional, no la exige el OpenSpec): Los Bateles o La Fontanilla con perro fuera de temporada | `src/content/blog/perros-playas-conil.md`, `src/content/blog-en/dog-friendly-beaches-conil.md`, `src/content/blog-de/hundefreundliche-straende-conil.md` | Mismo mecanismo: `public/images/blog/…` + `image`/`imageAlt`. |
| **Imagen destacada del resto de posts** (opcional) | cada `.md` de `src/content/blog/`, `blog-en/`, `blog-de/` | Mismo mecanismo; una foto por post en `public/images/blog/`. |

Notas: no poner fotos de blog en `public/gallery/` — esa carpeta es la galería del apartamento y la escanea `npm run optimize:gallery`, que regenera `src/data/gallery-manifest.ts` (si algún día se añaden fotos del apartamento, ejecutar `npm run optimize:gallery` y commitear el manifiesto y `optimized/`). Para las fotos de blog basta JPG/WebP de 1600 px de ancho máximo; `imageAlt` es obligatorio en el schema en cuanto se define `image`.

### 2. Formulario Web3Forms — cómo confirmarlo en producción (envío real = dueño)

Contexto: en producción el formulario es cliente puro; `src/components/ContactForm.tsx` hace POST a `https://api.web3forms.com/submit` con `PUBLIC_WEB3FORMS_KEY`, que el build inyecta desde el secret `WEB3FORMS_KEY` de GitHub Actions (`.github/workflows/deploy.yml`, job `build`). El endpoint `src/pages/api/contact.ts` está dormido en GitHub Pages.

Pasos para confirmarlo:

1. GitHub → Settings → Secrets and variables → Actions: confirmar que existe `WEB3FORMS_KEY`. Si hay duda del valor, volver a pegar la access key de Web3Forms y relanzar el workflow «Deploy to GitHub Pages» con `workflow_dispatch` para hornearla en el build.
2. Abrir https://www.brisadeconil.com/ (o `/#contacto`), rellenar el formulario con un email real y enviar; debe aparecer el mensaje de éxito del formulario.
3. Confirmar que el correo llega al buzón configurado en la cuenta de Web3Forms (revisar spam) y, opcionalmente, que la entrada aparece en el panel de Web3Forms (Submissions).
4. En DevTools → Network, el POST a `api.web3forms.com/submit` debe responder `{"success":true}`; si no, mirar `message` (key inválida, dominio no permitido, etc.).
5. Opcional: confirmar en GA4 el evento `generate_lead`.

Si falla: comprobar el secret y relanzar Deploy; si la key tiene restricción de dominio, añadir `brisadeconil.com` en Web3Forms.

### 3. Testimonios

Ya no existen placeholders en `src/content/` (se eliminaron en `4039d23`), así que no hay nada que inventar ni borrar. Recomendación: si se quiere prueba social, recopilar 3–5 reseñas reales verificadas (Google/Booking) con permiso escrito y añadirlas como valores en `src/content/{es,en,de}.ts`; mientras tanto, no reabrir la sección.

## Por revisar (bajo riesgo, siguientes pasos)

0. **Verificado el 2026-12-28 sobre `main` (`f0b582a`, Node 26.15.1), sin cambios pendientes:**
   - `npm audit` → `found 0 vulnerabilities` (sigue vigente el punto 5 de esta lista).
   - `npm run build` → `60 page(s) built`; `python3 scripts/audit-build-seo.py dist` → `pages audited: 60 / problems: none`.
   - `npx astro check` → `0 errors, 0 warnings, 0 hints` (52 ficheros).
   - Auditoría propia del build (script ad-hoc sobre `dist/`, no versionado): 0 `<img>` sin `alt`, 0 enlaces sin nombre accesible, 0 saltos de nivel de encabezado, 0 enlaces internos sin barra final, 0 descripciones duplicadas, `lang`/`canonical`/`hreflang` correctos en las 60 páginas.
   - **Corregido** (rama `fix/seo-i18n-blog-index-titles`): las tres listas del blog compartían el mismo `<title>` («Blog — Brisa de Conil»); EN y DE ahora usan «Conil blog — Brisa de Conil» y «Conil-Blog — Brisa de Conil». Y en `blog-de/markt-von-conil.md`: erratas de alemán en el título («joche Woche» → «jede Woche»), en la descripción y en cuatro frases del cuerpo.
   - **A revisar por el dueño, sin tocar:** `public/llms.txt` y el `geo` del JSON-LD (`BaseLayout.astro`) usan 36.2778, -6.0897, mientras que el plan fija el apartamento en 36.2793, -6.0883 (OSM, 26-12-2026). Son ~209 m de diferencia: decidir cuál es la coordenada del portal antes de cambiar un dato de negocio que alimenta Maps.
1. ~~`docs/research-conil.md` sección 6 dice «Faro Roche a 25 min andando»~~ — **hecho (2026-12-27)** en `docs/fix-research-conil`.
2. ~~Sección 5 de `docs/research-conil.md`: anotar los posts publicados después de agosto~~ — **hecho (2026-12-27)** en `docs/fix-research-conil`.
3. GA4 y Search Console: revisar datos reales para elegir el siguiente contenido del calendario editorial.
4. `scripts/` y `validate.sh` siguen en bash/python; no hay necesidad medida de reescribir runtime (sin ganancia demostrada).
5. Revisar periódicamente `npm audit` en CI tras nuevas advisories (el override `css-select ^7` cubre `domutils@4.1.2`).

## Descartado

- Crear suites de tests (unit/integration/e2e): prohibido por `AGENTS.md`; la verificación sigue siendo typecheck, lint, build y auditoría SEO.
- Pruebas de humo con Playwright: mismo motivo (`AGENTS.md`).
