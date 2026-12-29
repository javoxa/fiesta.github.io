---
layout: page
title: Guía para autores
permalink: /estudios-de-fisica-computacional/guia-para-autores/
section: estudios-de-fisica-computacional
description: Preparación de informes técnicos para Estudios de Física Computacional.
---

Los trabajos finales de Laboratorio II se publican como **informes técnicos con autoría individual o compartida**, dentro de la edición correspondiente a su ciclo lectivo. Esta guía propone una estructura común y admite las particularidades de cada problema. La revista reúne trabajos e ideas que otros estudiantes pueden retomar. Está dirigida a estudiantes de segundo año: interesa que expliquen con sus propias palabras qué hicieron, qué decisiones tomaron y qué aprendieron, de acuerdo con las herramientas que han adquirido hasta ese momento.

## El informe

- **Título y autoría.** Título específico, nombres completos, afiliación académica y ORCID si sus autores lo tienen. Indicar el ciclo lectivo y las contribuciones cuando haya varios autores.
- **Resumen y palabras clave.** Presentar el problema físico, el método utilizado y los resultados principales, junto con sus límites.
- **Problema y modelo.** Explicitar hipótesis, ecuaciones, parámetros, unidades y condiciones iniciales o de contorno.
- **Métodos numéricos.** Explicar los algoritmos, las discretizaciones, los criterios de convergencia o estabilidad que correspondan y las decisiones de implementación.
- **Verificación y resultados.** Documentar las comprobaciones pertinentes: casos conocidos, soluciones de referencia, refinamiento de malla o paso, balances y análisis de errores. Interpretar los resultados en términos físicos.
- **Discusión y conclusiones.** Distinguir los resultados obtenidos de las conjeturas, reconocer las limitaciones y responder al problema planteado.
- **Referencias y materiales.** Citar las fuentes y las herramientas utilizadas. Vincular el código, los datos y las instrucciones que permitan reconstruir el análisis.

La contrastación experimental se incorpora cuando forma parte del proyecto. En ese caso se describen el montaje, la adquisición, las incertidumbres y el alcance de la comparación con el modelo.

## Preparación de la entrega

Entregar el PDF definitivo junto con el archivo editable y las figuras. Si se utiliza LaTeX, incluir el `.tex`, la bibliografía y los archivos necesarios para compilarlo. Si los materiales están en un repositorio, indicar el enlace y la versión utilizada. La maquetación editorial unifica la presentación del volumen; la edición menor de ortografía y redacción conserva los resultados y las decisiones de sus autores.

Las figuras y las tablas deben poder leerse al ancho de una columna. Cuando necesiten más espacio, pueden ocupar las dos columnas. Acompañarlas con títulos o epígrafes que expliquen qué se muestra e indicar las unidades.

## Código y datos

El repositorio debe incluir instrucciones de ejecución, dependencias y versiones relevantes. Los datos deben indicar su procedencia, sus unidades y el significado de sus columnas. Conviene separar los registros originales de los resultados procesados y conservar los scripts que generan las figuras.

Los informes y el volumen completo de la edición 2026 se publican con licencia **Creative Commons Atribución–NoComercial 4.0 Internacional (CC BY-NC 4.0)**. Esta licencia permite compartir y adaptar los textos con atribución y para fines no comerciales. [Consultar las condiciones de la licencia](https://creativecommons.org/licenses/by-nc/4.0/deed.es).

Para próximas ediciones, la licencia se acuerda con los autores antes de publicar. Los datos y el código deben indicar sus propias condiciones de uso; la licencia del informe no se extiende automáticamente a esos materiales.

## Revisión y publicación

La preparación editorial se apoya en la revisión docente realizada en la materia. Los autores revisan su versión definitiva y los datos de su ficha antes de incorporarla. Esta revisión se identifica como docente; no se presenta como arbitraje externo.

La edición 2026 cuenta con **un registro en Zenodo para el volumen completo y un registro para cada uno de sus once artículos**, con PDF públicos y DOI propios. En la página de la edición se ofrecen las referencias para citar el volumen o cada artículo. Al citar un trabajo particular, corresponde utilizar el DOI de ese artículo.

Cada artículo se acompaña de una devolución docente que reconoce lo logrado, explica el alcance de la respuesta y propone perspectivas de mejora y trabajos futuros. Las preguntas pendientes forman parte del aprendizaje y pueden servir como punto de partida para futuros estudiantes.

Las correcciones posteriores deben conservar la identificación de la versión citada y describir qué se modificó. Para cambios en un depósito publicado se utilizará el mecanismo de versiones del repositorio correspondiente.

## Referencia para el currículum

Una vez publicado, el informe puede describirse en el apartado que corresponda como **informe técnico**. Por ejemplo, usando únicamente sus datos definitivos:

> Apellido, Nombre (año). *Título del trabajo*. Informe técnico, Estudios de Física Computacional, Laboratorio II, Universidad Nacional de Salta. https://doi.org/DOI-del-artículo.

[Consultar la edición 2026]({{ '/estudios-de-fisica-computacional/2026/' | relative_url }}).
