# Monetización — returnsradar.com

*Precios verificados en diciembre de 2026.*

## 1. Cómo monetizan los demás

| Producto | Modelo | Precio |
|---|---|---|
| **BStalker** (US) | Suscripción + **API** | Pro 25 $/mes · API: Founding 9,99 $/mes, Standard 49 $/mes |
| **Liquidation Intel** (US) | Digest semanal gratis + plan de pago (feed diario, comps, alertas) | n/d |
| **PalletIQ** (US) | Suscripción + **informe suelto** | 24,99 / 49,99 $/mes · informe 5 $ |
| **Pallet Analyzer Pro** (US) | Suscripción | 19 $/mes |
| **Reseller Vault** (UK) | Suscripción + directorio de proveedores | 4,99 £/mes |
| **Axivelo** (UK) | App de escaneo | 9,99 £/mes |
| **LotesOnline** (ES) | **Proveedores pagan por visibilidad** + afiliación | 49 / 99 € al mes por proveedor + Amazon/Awin |
| **Closo** (US) | **Índice mensual gratuito** como imán + producto | n/d |
| **Actores de Apify** | Pago por resultado (API y MCP incluidos vía Apify MCP) | 5–21 $ por 1.000 resultados |
| **Pallet Enterprise** | Publicidad en medio sectorial | 1.270–2.300 $ por trimestre |

**Lecturas clave:**
- El ingreso principal es la **suscripción** (19–50 $/mes). Nadie vive de ads en este nicho.
- El **informe suelto** (5 $) es un buen primer paso de pago: baja fricción y valida la demanda.
- La **API se vende barata** (BStalker: 9,99–49 $/mes). No la overpriced.
- Los **proveedores pagan** por visibilidad (LotesOnline, 49–99 €/mes).
- El **índice mensual gratuito** (Closo) es la mejor herramienta de captación y enlaces.

## 2. Stack recomendado para ReturnsRadar

| # | Línea | Precio | Cuándo |
|---|---|---|---|
| 1 | **Suscripción Pro**: feed diario valorado, techo de puja, comps, alertas, export | 29 €/mes (24 £) | Desde el lanzamiento |
| 2 | **Informe de valoración de un lote** (pago único) | 5–9 € | Desde el lanzamiento |
| 3 | **Índice mensual de precios** (gratis) | 0 € | Desde el lanzamiento (captación y enlaces) |
| 4 | **API + MCP** (lotes vivos, comps de cierre, valoración) | 19 € founding → 49 €/mes | Mes 2–3 |
| 5 | **Informe trimestral de mercado** (B2B: proveedores, tiendas de saldos, inversores) | 99–199 € | Trimestre 2 |
| 6 | **Proveedores**: ficha destacada, leads e inteligencia de mercado | 49–99 €/mes | Cuando haya tráfico |
| 7 | **Afiliación** con plataformas y proveedores (Awin, Amazon) | Comisión | Cuando haya tráfico |
| 8 | **Patrocinio de newsletter** (un slot semanal, muy seleccionado) | 150–300 £ por envío | Con lista grande |

## 3. Lo que NO haría

- **Ads de display.** Con CPC de 0,18–1,94 £ y un público de nicho, 10.000 visitas/mes dejan 40–100 £/mes y dañan la confianza. No compensa.
- **Vender el dataset en bruto.** Es redistribución de datos de terceros y regala el activo.
- **API cara.** El mercado paga 10–50 $/mes por APIs de este nicho.

## 4. API y MCP: cómo plantearlos

- **Endpoints:** `/api/lots` (vivos, filtros por categoría, país, tipo y cierre), `/api/lots/{sku}`, `/api/comps` (precios de cierre por categoría y periodo), `/api/valuation` (techo de puja).
- **MCP:** servidor MCP propio con tres herramientas: buscar lotes, obtener comps de cierre, calcular techo de puja. Así cualquier agente puede responder "¿cuánto vale este palet?" citando ReturnsRadar.
- **Distribución extra:** publicar el scraper como actor de Apify (pago por resultado). Apify lo expone gratis por API y por su servidor MCP, y da visibilidad y usuarios de pago sin coste.
- **Autenticación:** claves de API con rate limit; el plan Founding limitado a los primeros clientes.

## 5. Cuenta de resultados objetivo (a validar)

| Línea | Clientes | Ingreso/mes |
|---|---|---|
| Pro (29 €) | 60 | 1.740 € |
| API/MCP (49 €) | 10 | 490 € |
| Informes sueltos (7 €) | 12 | 84 € |
| Proveedores (99 €) | 5 | 495 € |
| **Total** | | **~2.800 €/mes** |

Costes: dominio, Workers y D1 en plan gratis, alguna API de datos. **Margen casi total.** No es un unicornio: es un negocio pequeño, automático y rentable.

## 6. Orden de prioridad

1. Pro + informe suelto + índice mensual gratis (validan la demanda).
2. API y MCP (mes 2–3) + actor de Apify como canal.
3. Proveedores e informes B2B cuando haya tráfico.
4. Afiliación y patrocinio de newsletter, solo si encajan con la audiencia.
