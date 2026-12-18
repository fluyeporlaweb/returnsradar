# Mapa de autoridad semántica — returnsradar.com

*Base: exports de OpenSEO (UK y España, dic 2026), autocompletado de Google en 9 idiomas, SERPs y rangos Tranco. Los volúmenes vienen en cubos, así que son órdenes de magnitud.*

## 1. Posicionamiento y entidad

**Entidad central:** "returns pallets / liquidation lots in Europe" (lotes de devoluciones y liquidación en Europa).

**Propuesta:** saber cuánto vale un lote y cuánto pujar, con datos de cierre reales. No somos un directorio de proveedores: somos la capa de datos del mercado.

**Idioma:** inglés en la raíz (sin prefijo). Estructura preparada para `/de/`, `/pl/`, `/es/` con hreflang.

## 2. Arquitectura: pilar + clusters

| Cluster | URL | Qué contiene | Indexar |
|---|---|---|---|
| **Pilar** | `/` | Lotes vivos, resumen del mercado, enlaces a todos los hubs | Sí |
| **A. Fuentes** | `/sources/jobalots`, `/sources/stocklear`, `/sources/b-stock`, `/sources/888lots`… | Qué es, cómo funciona, comisiones, envíos, países, nº de lotes vivos, puja mediana sobre PVR, pros/contras, alternativas | Sí |
| **B. Categorías** | `/category/electronics`, `/home-kitchen`, `/tools-diy`, `/clothing`, `/toys`, `/health-beauty`, `/automotive`, `/sports`, `/garden`, `/office`, `/baby`, `/pets` | Lotes vivos, coste medio por unidad, puja mediana sobre PVR, marcas frecuentes, mejores lotes | Sí |
| **C. Tipo y condición** | `/type/pallets`, `/type/parcels`, `/type/truckloads` · `/condition/customer-returns`, `/condition/brand-new`, `/condition/undelivered` | Estadísticas propias + qué merma esperar | Sí |
| **D. Geografía** | `/uk`, `/pl`, `/de`, `/es`, `/fr`, `/nl` · `/uk/manchester`… | De dónde salen los lotes, IVA, costes de envío, proveedores por país; directorio local de tiendas y vendedores | Sí (solo con datos reales) |
| **E. Datos** | `/data/closing-prices`, `/data/closing-prices/electronics`, `/data/cost-per-unit`, `/reports/2026-12`, `/data/methodology` | Estadísticas de cierre, índice mensual, metodología | Sí (imán de enlaces) |
| **F. Herramientas** | `/tools/max-bid`, `/tools/roi`, `/tools/unit-cost`, `/tools/shipping` | Calculadoras gratuitas sin registro | Sí |
| **G. Guías** | `/guides/how-to-buy-returns-pallets`, `/guides/how-to-bid`, `/guides/merma-by-condition`, `/guides/shipping-costs`, `/guides/vat`, `/guides/where-to-resell`, `/guides/jobalots-vs-stocklear` | Contenido con datos propios | Sí |
| **H. Proveedores** | `/suppliers/belta-bargains`, `/suppliers/tropicana-wholesale`… | Quién es, qué vende, mínimo, países, comisiones, alternativas | Sí (si hay datos) |
| **I. Lotes** | `/lot/{sku}` | Ficha con puja, cierre, PVR, unidades, valoración y comps | Solo si tiene valoración y comps; si no, noindex |
| **J. Glosario/FAQ** | `/glossary/rrp`, `/glossary/popcorn-bidding`, `/glossary/manifest`, `/faq` | Respuestas cortas para AEO | Sí |

## 3. Mapa de keywords (UK, datos reales)

### 3.1 Playa de aterrizaje: cluster "amazon returns pallet" (~18.300/mes, KD 0–6)

| Keyword | Volumen | KD | Quién rankea hoy |
|---|---|---|---|
| amazon returns pallet | 5.400 | 0 | wholesalereturnpallets.co.uk (pos 3) |
| amazon pallet | 3.600 | 6 | wholesalereturnpallets.co.uk (pos 3) |
| amazon pallets | 3.600 | 0 | pos 35 (nadie lo trabaja) |
| amazon pallets for sale | 2.900 | 4 | wholesalereturnpallets.co.uk (pos 5) |
| amazon returns pallet uk | 1.600 | 0 | wholesalereturnpallets.co.uk (pos 2) |
| amazon pallets uk | 590 | 3 | pos 5 |
| amazon pallets for sale uk | 590 | 4 | pos 5 |

**Páginas objetivo:** `/guides/amazon-returns-pallets` (guía con datos), `/category/electronics`, `/data/closing-prices` y la home. Nota: "amazon" es marca registrada: se usa en el contenido, nunca en el dominio ni en el nombre de marca.

### 3.2 Cluster "liquidation / wholesale pallets" (~3.300/mes, KD 3–10)

liquidation pallets (1.300) · wholesale pallets (880) · auction pallets (590) · pallet auctions uk (390) · wholesale job lots liquidation pallets (110)

**Páginas objetivo:** `/type/pallets`, `/sources`, `/data/closing-prices`.

### 3.3 Cluster "job lots" (~24.200/mes): territorio de Jobalots

job lot (8.100, pos 1) · joblot (8.100, pos 3) · job a lot (4.400, pos 1) · job a lots (3.600, pos 2)

**No competir de frente.** Entrar por las variantes de intención: "job lots uk reviews", "job lots vs pallets", "how to bid on job lots", y por los datos (`/sources/jobalots`).

### 3.4 Cluster "reseller" (CPC alto: 3,58–4,71 £)

reseller (5.400) · resellers (5.400) · reseller supplier (1.900) · resellers uk (260) · resell suppliers (880)

**Páginas objetivo:** `/suppliers` (directorio) y guías de reventa. Es el cluster con más valor publicitario, o sea, donde están los proveedores que pagan.

### 3.5 Cluster de marcas de proveedores (~38.000/mes)

belta bargains (4.400) · tropicana wholesale (3.600) · gardners books (5.400) · shure cosmetics (4.400) · pound wholesale (3.600) · something different wholesale uk (5.400) · vintage wholesale supply (6.600) · wholesale clearance uk (5.400) · united auctions (5.400)

Reseller Vault los capta con 51 páginas. **Réplica:** una página por proveedor con datos propios (lotes, precio por unidad, % de descuento, días hasta la venta) y enlaces de alta/actualización.

### 3.6 Español (referencia, ~8.000/mes en cabeza)

lotes subastas (3.600) · lotes devoluciones amazon (1.600) · lotes devoluciones / lotes amazon (720) · comprar lotes (590, KD 25) · mejores lotes (480)

Solo si se decide abrir `/es/`. España tiene el techo bajo (ver informe de mercado).

## 4. Modelo de enlazado interno

- **Home → todos los hubs** (fuentes, categorías, países, datos, herramientas, guías, proveedores).
- **Hub → hijos + hermanos relevantes** (categoría ↔ fuente ↔ país).
- **Cada ficha de lote → su categoría, su fuente, su país y la calculadora de puja máxima.**
- **Cada guía → la herramienta y la página de datos que le corresponden** (enlaces contextuales, no en el pie).
- **Las páginas de datos se enlazan desde todas partes**: son el imán de enlaces.
- Migas de pan en todo el sitio. Ninguna página huérfana.

## 5. Reglas de indexación

**Indexar:** hubs, categorías, fuentes, países, datos, herramientas, guías, proveedores con datos, y fichas de lote con valoración y comps.

**No indexar:** listados filtrados y resultados de búsqueda, paginación más allá de la primera página, fichas de lote sin valoración, páginas de proveedor sin datos, combinaciones de filtros.

**Sitemaps por tipo** con `lastmod` real (actualización dos veces al día). Canonical siempre a la versión sin parámetros.

## 6. E-E-A-T y AEO

- **Metodología** (`/data/methodology`): cómo se recogen los precios de cierre, tamaño de muestra, limitaciones (el PVR lo declara el vendedor; no hay manifiesto por referencia).
- **Procedencia y frescura:** fuente, hora de actualización y tamaño de muestra visibles en cada página de datos.
- **Autor y organización** identificados, con contacto.
- **AEO:** `llms.txt` y `llms-full.txt` describiendo el dataset y los endpoints; JSON-LD (Dataset, WebSite, BreadcrumbList, FAQPage, Article, SoftwareApplication); primera frase de cada página de datos con la cifra concreta; tablas; API pública y servidor MCP para que los agentes puedan citar la fuente.

## 7. Cómo se gana autoridad (enlaces)

1. **Dataset abierto** en GitHub (returnsradar) con CSV mensuales → journalists, bloggers y agentes.
2. **Índice mensual de precios** gratuito (modelo Closo): citeable y enlazable.
3. **Calculadoras gratuitas** sin registro: imán de enlaces natural.
4. **Comparativas** entre plataformas (Jobalots vs Stocklear, etc.).
5. **Directorio de proveedores**: los propios proveedores enlazan a su ficha.
6. **Comunidades**: Reddit, grupos de revendedores, YouTube y TikTok con análisis de lotes reales.

## 8. KPIs

Impresiones y clics por cluster · páginas indexadas por tipo · posiciones de las 20 keywords objetivo · registros desde la calculadora y el digest · conversión gratis→pago · uso de API y MCP · MRR.
