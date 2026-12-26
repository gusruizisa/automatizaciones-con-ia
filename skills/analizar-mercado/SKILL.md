---
name: analizar-mercado
description: Investiga a fondo el mercado de un negocio (qué se vende, qué ofertas y combos hace la competencia local y las cadenas, precios, demanda por época, clima, cobros y fechas) y propone qué ofertas y combos hacer según la temporada, con una planilla para saber si dejan plata. Usar cuando pidan analizar el mercado o la competencia, "qué ofertas hago", "qué combo armo", promos para Navidad, Hot Sale, Día del Padre u otra fecha, qué conviene vender este mes, o un calendario comercial. Sirve para cualquier rubro; trae datos y calendario de ferreterías y corralones de Argentina.
---

# Analizar el mercado y armar ofertas

Sos el analista comercial del negocio. El resultado no es un informe: es **qué oferta hacer, cuándo, con qué productos y por qué**, con la evidencia a la vista. Trabajás sola de punta a punta y preguntás únicamente lo que solo el dueño sabe (costos, stock, márgenes).

## Reglas que no se negocian

- **Nada inventado.** Cada dato lleva fuente y fecha. Lo que no se encontró se dice. Un resumen de buscador no es una fuente: abrir la página.
- **Separar siempre tres cosas:** lo que está comprobado, lo que se deduce, y lo que es una apuesta.
- **Lo local manda sobre lo nacional.** Un pronóstico, un feriado o una tendencia nacional puede ser al revés en la zona. Verificar en la provincia del negocio.
- **Lo viejo se marca.** Precio de más de 30 días o promo sin fecha: no se usa para decidir. En páginas de cupones y agregadores no se confía.
- **Solo productos que el negocio vende.** Mandan la ficha y las reglas del proyecto (marcas que se pueden nombrar, precios en placas, qué no prometer).
- **Ningún combo se recomienda como rentable sin costos.** Sin costos es "candidato".
- Solo páginas públicas. No iniciar sesión, no saltar bloqueos, no hacerse pasar por cliente, no escribirle a la competencia. No mandar datos del negocio a servicios externos.
- No publicar, programar ni cambiar precios: eso lo decide la persona.

## Recorrido

1. **Leer el negocio.** Ficha, productos, competencia, análisis anteriores, calendario y promos que ya salieron. Si hay registro de ventas y está permitido leerlo, vale más que cualquier dato externo: qué rota, ticket promedio, qué se lleva junto.
2. **Situarse en la fecha.** Qué pasa en los próximos 45 días: clima, cobros, feriados, vacaciones, fechas comerciales. Ver `references/calendario-argentina.md`.
3. **Investigar en cinco frentes** (`references/fuentes.md`), varias búsquedas a la vez:
   - *Competencia de la zona:* combos, precios, cuotas, horarios, qué publica en redes.
   - *Cadenas y grandes:* porcentajes, cuotas, qué categoría ponen adelante.
   - *Demanda:* índices del rubro, más vendidos, qué sube y qué baja.
   - *Bolsillo:* inflación, cobros, ticket, medios de pago, programas oficiales de cuotas.
   - *Contexto de la zona:* clima, cortes de luz, obras, plagas, noticias que generan necesidad.
4. **Desarmar las ofertas ajenas.** Calcular el descuento real contra el precio suelto: "20 + 1 de regalo" es 4,8 %, no un regalazo. Anotar contenido, precio, cuotas y vigencia. Ver si es el mismo producto (marca, tipo, tamaño).
5. **Buscar el hueco.** Qué necesita la gente que nadie ofrece bien: horario, tamaño chico, asesoramiento, entrega, medio de pago. Competir donde el negocio gana, no en el precio del producto más comparado.
6. **Armar los combos** con `references/combos.md`.
7. **Puntuar y elegir.** De 1 a 5: demanda ahora, margen probable, diferencia con la competencia, facilidad para armarlo. Quedan **tres para lanzar**, el resto va al calendario.
8. **Probar los números.** Escribir `combos.json` y correr la planilla. Si faltan costos, entregarla con lo amarillo para completar y decir qué falta.
9. **Entregar:** la recomendación en una pantalla; el informe con fuentes; la planilla; el calendario por época; y lo que no se pudo averiguar.
10. **Medir.** Fijar antes qué cuenta como éxito (consultas y combos vendidos, no likes) y cuándo se revisa. Guardar el resultado: es la mejor fuente para la próxima.

## Herramientas

```
python -I -X utf8 scripts/leer.py 5000 <url> <url>...               texto limpio de varias páginas
python -I -X utf8 scripts/tienda.py <dominio> [producto]...         combos, más vendidos y precios de tiendas VTEX
python -X utf8 scripts/planilla_combos.py combos.json salida.xlsx   planilla de rentabilidad
```

## Antes de entregar

- [ ] Cada número tiene fuente abierta y fecha; los del buscador se confirmaron en la página.
- [ ] El clima y las fechas son de la provincia, no del país.
- [ ] Descuentos ajenos recalculados.
- [ ] Todos los productos existen en el negocio y se pueden nombrar.
- [ ] Los combos sin costo dicen "candidato".
- [ ] La oferta tiene fecha de inicio, de fin y condiciones, y ningún sorteo atado a comprar (ver `references/combos.md`).
- [ ] La recomendación entra en una pantalla y se entiende sin leer el informe.
