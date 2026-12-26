# Automatizaciones con IA para tareas de negocio

Procesos que dejé por escrito para que un asistente de IA (Claude Code) los haga siempre igual: qué leer, en qué orden, qué no puede hacer y cómo se revisa el resultado.

[![Pruebas](https://github.com/gusruizisa/automatizaciones-con-ia/actions/workflows/pruebas.yml/badge.svg)](https://github.com/gusruizisa/automatizaciones-con-ia/actions/workflows/pruebas.yml)

> **In English:** Reusable AI skills and scheduled routines (Claude Code) for real business tasks, such as market research, promo profitability and weekly reporting, with explicit guardrails and human approval.

## Qué hay

| | Para qué sirve |
|---|---|
| [Skill `analizar-mercado`](skills/analizar-mercado/SKILL.md) | Investiga competencia, demanda, clima y fechas, y propone tres ofertas con una planilla que dice si dejan plata |
| [Rutina de diagnóstico semanal](rutinas/diagnostico-semanal.md) | Lee los datos del negocio y escribe 200 palabras con tres acciones como máximo |
| [Rutina de fechas especiales](rutinas/placas-fechas-especiales.md) | Mira el calendario y prepara las piezas de los próximos 14 días |

Una **skill** es un procedimiento que la IA sigue cuando se le pide esa tarea. Una **rutina** corre sola en un horario fijo. Las rutinas son versiones generales de las que uso; se quitaron las rutas y los datos de cada negocio.

## Un ejemplo: ¿este combo deja plata?

```bash
pip install -r requirements.txt
python -X utf8 skills/analizar-mercado/scripts/planilla_combos.py ejemplo/combos.json combos.xlsx
```

Con los datos inventados de `ejemplo/combos.json`, la planilla responde:

| Combo | Descuento | Ganancia | Hay que vender | ¿Sirve? |
|---|---|---|---|---|
| Pintá tu pieza | 10 % | $ 9.650 | 50 % más para ganar lo mismo | Sí |
| Techo listo | 20 % | −$ 2.200 | No se recupera | No, pierde plata |
| Retoque rápido | 5 % | | | Faltan datos: 1 costo |

El tercero es el importante: si falta un costo, la planilla lo dice en lugar de mostrar una ganancia falsa.

## Las reglas que comparten

- **Nada inventado.** Cada dato lleva fuente y fecha, y lo que falta se informa.
- **Separar lo comprobado, lo deducido y la apuesta.**
- **La persona decide.** Ninguna publica, gasta ni manda mensajes por su cuenta.
- **Las claves nunca se muestran** ni se copian.
- **Se revisa antes de entregar,** con una lista de control al final de cada procedimiento.

## Usar la skill

Copiar `skills/analizar-mercado` en `~/.claude/skills/` y pedir, por ejemplo: «analizá el mercado y decime qué combo armar para el Día del Padre».

## Créditos

[Gustavo Ruiz Isa](https://github.com/gusruizisa): definí las tareas, las reglas y los criterios de calidad, y las ajusté con el uso. Se escribieron con asistencia de IA.

Se puede ver y ejecutar para evaluarlo; no es de uso libre. Ver [LICENSE](LICENSE).
