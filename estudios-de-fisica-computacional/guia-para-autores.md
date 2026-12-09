---
layout: page
title: Guía para autores
permalink: /estudios-de-fisica-computacional/guia-para-autores/
section: estudios-de-fisica-computacional
description: Preparación de informes técnicos para Estudios de Física Computacional.
---

Los trabajos finales de Laboratorio II se publican como **informes técnicos con autoría individual o compartida**, dentro de la edición correspondiente a su ciclo lectivo. Esta guía propone una estructura común y admite las particularidades de cada problema.

## El informe

- **Título y autoría.** Título específico, nombres completos, afiliación académica y ORCID si sus autores lo tienen. Indicar el ciclo lectivo y las contribuciones cuando haya varios autores.
- **Resumen y palabras clave.** Presentar el problema físico, el método utilizado y los resultados principales, junto con sus límites.
- **Problema y modelo.** Explicitar hipótesis, ecuaciones, parámetros, unidades y condiciones iniciales o de contorno.
- **Métodos numéricos.** Explicar los algoritmos, las discretizaciones, los criterios de convergencia o estabilidad que correspondan y las decisiones de implementación.
- **Verificación y resultados.** Documentar las comprobaciones pertinentes: casos conocidos, soluciones de referencia, refinamiento de malla o paso, balances y análisis de errores. Interpretar los resultados en términos físicos.
- **Discusión y conclusiones.** Distinguir los resultados obtenidos de las conjeturas, reconocer las limitaciones y responder al problema planteado.
- **Referencias y materiales.** Citar las fuentes y las herramientas utilizadas. Vincular el código, los datos y las instrucciones que permitan reconstruir el análisis.

La contrastación experimental se incorpora cuando forma parte del proyecto. En ese caso se describen el montaje, la adquisición, las incertidumbres y el alcance de la comparación con el modelo.

## Código y datos

El repositorio debe incluir instrucciones de ejecución, dependencias y versiones relevantes. Los datos deben indicar su procedencia, sus unidades y el significado de sus columnas. Conviene separar los registros originales de los resultados procesados y conservar los scripts que generan las figuras.

Las licencias se acuerdan con los autores y se indican por separado para el informe, los datos y el código. La autorización para publicar no implica por sí sola la aceptación de una licencia determinada.

## Revisión y publicación

La preparación editorial se apoya en la revisión docente realizada en la materia. Los autores revisan su versión definitiva y los datos de su ficha antes de incorporarla. Esta revisión se identifica como docente; no se presenta como arbitraje externo.

Cada trabajo recibe una ficha propia con resumen, autoría, fecha, identificador del informe y enlaces a sus materiales. Si se deposita en Zenodo, se añade el DOI una vez publicado el registro. El identificador interno de la colección y el DOI son identificadores diferentes.

Las correcciones posteriores deben conservar la identificación de la versión citada y describir qué se modificó. Para cambios en un depósito publicado se utilizará el mecanismo de versiones del repositorio correspondiente.

## Referencia para el currículum

Una vez publicado, el informe puede describirse en el apartado que corresponda como **informe técnico**. Por ejemplo, usando únicamente sus datos definitivos:

> Apellido, Nombre (año). *Título del trabajo*. Informe técnico, Estudios de Física Computacional, Laboratorio II, Universidad Nacional de Salta. DOI o URL de la ficha.

[Consultar la edición 2026]({{ '/estudios-de-fisica-computacional/2026/' | relative_url }}).
