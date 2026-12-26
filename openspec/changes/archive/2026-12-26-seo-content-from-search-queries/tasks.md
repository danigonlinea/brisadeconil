# SEO Content from Search Queries — Tasks

> Auditoría 2026-12-26: comprobado contra el contenido real en `main`. Decisiones del dueño aplicadas el 2026-12-26: posts de perros con normativa municipal real y distancias andando, y CTA reforzado del Mercado de Abastos en ES/EN/DE. La foto del mirador de Roche sigue diferida (requiere foto propia del dueño); detalle exacto de fotos y ubicaciones en `docs/PLAN-ACCION-2026-12-26.md`.

## New blog posts

### Dog-friendly beaches (ES)
- [x] Create `src/content/blog/perros-playas-conil.md`
- [x] Title: "Perros en las playas de Conil: guía completa 2026"
- [x] Cover: which beaches allow dogs, season rules, leash requirements — ordenanza municipal 2024 (temporada 1 mayo–31 octubre; playas urbanas 1 noviembre–30 abril; naturales todo el año) y correa/bozal (art. 12 de tenencia de animales)
- [x] Include walking distance from apartment to each beach — distancias OSM desde C/ Rosa de los Vientos (Los Bateles 0,8-1,1 km; La Fontanilla 0,8-1,5 km; Fuente del Gallo 2,5 km; Roche 9,9 km; naturales Castilnovo/calas de Roche)
- [x] End with the standard availability CTA. The guide explains the no-pets policy.
- [x] Add internal link to contact section (CTA estándar añadido 2026-12-26)

### Dog-friendly beaches (EN)
- [x] Create `src/content/blog-en/dog-friendly-beaches-conil.md`
- [x] Title: "Dog-Friendly Beaches in Conil: Complete Guide 2026"
- [x] Same structure as ES, natural English — misma estructura de secciones, normativa y distancias
- [x] End with the standard availability CTA. The guide explains the no-pets policy.

### Dog-friendly beaches (DE)
- [x] Create `src/content/blog-de/hundefreundliche-straende-conil.md`
- [x] Title: "Hundefreundliche Strände in Conil: Der komplette Guide 2026"
- [x] Same structure as ES, natural German — misma estructura de secciones, normativa y distancias
- [x] End with the standard availability CTA. The guide explains the no-pets policy.

## Expand existing posts

### Mercado de Abastos (ES)
- [x] Add opening hours section ("Lo primero: cuándo ir")
- [x] Add "what to buy" recommendations ("El recorrido: qué pido en cada zona")
- [x] Add personal host tips ("Por qué te lo cuento" + dos recetas)
- [x] Add walking distance from apartment ("justo enfrente del apartamento")
- [x] Strengthen CTA: "Reserva y despierta a pasos del mercado" — aplicado 2026-12-26

### Mercado de Abastos (EN)
- [x] Mirror ES additions in English
- [x] Strengthen CTA: "Book and wake up steps from the market" — aplicado 2026-12-26

### Mercado de Abastos (DE)
- [x] Mirror ES additions in German
- [x] Strengthen CTA: "Buche und erwache Schritte vom Markt entfernt" — aplicado 2026-12-26

### Roche posts (ES/EN/DE)
- [x] Add "mirador" / "viewpoint" / "Aussichtspunkt" to title or first paragraph (título, descripción y H2 en los tres idiomas)
- [ ] Add photo of the viewpoint if available in gallery — diferido (dueño): no hay foto del mirador en `public/gallery/` (solo 11 fotos del apartamento); detalle de dónde va la foto en `docs/PLAN-ACCION-2026-12-26.md`
- [x] Add CTA at end of post (ES ya lo tenía; EN y DE añadido CTA estándar 2026-12-26)

### Beach guide posts (ES/EN/DE)
- [x] Add exact query phrase to meta description ("playas en Conil de la Frontera" / "The best beaches in Conil de la Frontera" / "Die besten Strände in Conil de la Frontera")
- [x] Add H2 with "Las mejores playas de Conil de la Frontera" / "The best beaches in Conil de la Frontera" / "Die besten Strände in Conil de la Frontera"
- [x] Ensure internal links use descriptive anchor text

## FAQ additions

### ES
- [x] Keep the existing pets answer: "No se admiten mascotas"
- [x] Cover market parking in the existing parking answer
- [x] Add walking directions to the Roche coves

### EN
- [x] Keep the existing pets answer: "Pets are not allowed"
- [x] Cover market parking in the existing parking answer
- [x] Add walking directions to the Roche coves

### DE
- [x] Keep the existing pets answer: "Haustiere sind nicht erlaubt"
- [x] Cover market parking in the existing parking answer
- [x] Add walking directions to the Roche coves

## Verify
- [x] `npm run build` passes
- [x] `npm run lint` clean
- [x] `npm run preview` → all new posts render correctly
- [x] Internal links work (blog → contact/apartment)
- [x] FAQ shows new items in all 3 locales (24 preguntas por idioma)
- [x] No duplicate questions in FAQ
