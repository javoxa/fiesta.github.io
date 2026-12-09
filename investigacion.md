---
title: Investigación
permalink: /investigacion/
section: investigacion
layout: page
description: Proyectos, métodos y avances de investigación del Grupo de Física Estadística Aplicada.
---
El blog reúne las novedades de los proyectos de investigación del grupo. Cada proyecto tendrá una presentación de sus preguntas, sus métodos y sus avances, junto con enlaces a código, datos y publicaciones cuando estén disponibles.

## Simulación térmica interactiva

[{{ site.software_title }}]({{ '/software/' | relative_url }}) es un entorno para explorar conducción de calor, materiales, fuentes y condiciones de contorno, desarrollado como herramienta para el laboratorio y la enseñanza de métodos numéricos.

[Conocer el proyecto y su documentación]({{ '/software/' | relative_url }}).

{% assign entradas = site.posts | where: 'category', 'Investigación' %}
{% if entradas.size > 0 %}
## Novedades de investigación
{% for post in entradas %}
- [{{ post.title }}]({{ post.url | relative_url }}) · {{ post.date | date: '%d/%m/%Y' }}
{% endfor %}
{% endif %}
