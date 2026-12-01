---
title: Investigación
permalink: /investigacion/
section: investigacion
layout: page
description: Proyectos, métodos y avances de investigación del Grupo de Física Estadística Aplicada.
---
El blog reúne las novedades de los proyectos de investigación del grupo. Cada proyecto tendrá una presentación de sus preguntas, sus métodos y sus avances, junto con enlaces a código, datos y publicaciones cuando estén disponibles.

El catálogo de proyectos está en preparación.

{% assign entradas = site.posts | where: 'category', 'Investigación' %}
{% if entradas.size > 0 %}
## Novedades de investigación
{% for post in entradas %}
- [{{ post.title }}]({{ post.url | relative_url }}) · {{ post.date | date: '%d/%m/%Y' }}
{% endfor %}
{% endif %}
