---
title: "YoguiCuentas: simulación térmica interactiva"
date: 2026-12-08
category: Investigación
description: Un entorno para construir problemas de transferencia de calor, observar su evolución y explorar los métodos numéricos que los resuelven.
---

El blog incorpora un espacio dedicado a **{{ site.software_title }}**, el simulador térmico desarrollado por Javier Armando Gutierrez para el laboratorio y la enseñanza de métodos numéricos.

La propuesta es construir un problema, modificar sus condiciones y examinar su respuesta: combinar materiales, incorporar fuentes, definir contornos y observar cómo evolucionan la temperatura y el flujo de calor.

[Conocer {{ site.software_title }}]({{ '/software/' | relative_url }}).

## Una herramienta para explorar

La visualización acompaña al cálculo y permite interpretar sus resultados. Los ejemplos también ofrecen un punto de partida para estudiar balances de energía, convergencia, estabilidad y los efectos del refinamiento espacial y temporal.

La resolución de la imagen y la grilla que resuelve el problema físico se eligen por separado. Esto permite aprovechar los recursos gráficos del equipo sin aumentar innecesariamente el número de incógnitas térmicas.

## Código y documentación

La nueva página reúne el acceso al repositorio, las instrucciones de instalación para Linux y macOS y un informe de avance provisional en español e inglés, pendiente de revisión por su autor. Las versiones públicas se distribuyen como beta; sus documentos describen el alcance y los casos verificados.

Los avances de convección natural y transferencia entre sólidos y fluidos se incorporarán al registro del proyecto a medida que se documenten sus nuevas versiones.

El informe técnico definitivo se preparará para su depósito en Zenodo después del desarrollo de la versión para Windows y de la ampliación de funcionalidades de la edición Linux.
