---
title: Extensión
permalink: /extension/
section: extension
layout: page
description: Actividades y proyectos de extensión del Grupo de Física Estadística Aplicada.
---
Este espacio reunirá las actividades y los proyectos de extensión del grupo, sus propuestas y sus avances.

Las primeras publicaciones están en preparación.

{% assign entradas = site.posts | where: 'category', 'Extensión' %}
{% if entradas.size > 0 %}
## Novedades de extensión
{% for post in entradas %}
- [{{ post.title }}]({{ post.url | relative_url }}) · {{ post.date | date: '%d/%m/%Y' }}
{% endfor %}
{% endif %}
