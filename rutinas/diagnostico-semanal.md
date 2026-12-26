---
name: diagnostico-semanal
description: Cada lunes lee los datos del negocio y escribe un diagnóstico de 200 palabras con tres acciones como máximo.
horario: lunes a las 8
---

1. **Traer los datos frescos.** La clave de acceso se lee de un archivo local y nunca se muestra, se copia ni se escribe. Si el pedido falla, usar la última copia y aclarar de qué día es.
2. **Leer el diagnóstico anterior** para comparar.
3. **Escribir el nuevo**, con esta forma:
   - *Cómo vino la semana:* gasto con impuestos, costo por contacto contra el tope, contactos y ventas, comparados con la semana anterior.
   - *Qué hacer:* tres acciones como máximo, ordenadas por impacto. Si algo no rinde, decirlo y proponer dejar de hacerlo.
4. **No suponer.** Si falta un dato, escribir «sin datos» en lugar de estimarlo.
5. **Solo leer y escribir ese archivo.** No gastar, no publicar y no tocar los anuncios.
