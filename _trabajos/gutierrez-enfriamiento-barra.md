---
title: "Enfriamiento de una barra de cobre: medición multipunto y estimación de pérdidas efectivas mediante un modelo unidimensional explícito"
ciclo: 2026
date: 2026-12-01
numero: EFC-2026-001
modalidad: Trabajo demostrativo del docente
orcid: 0000-0002-2790-4232
autores:
  - Javier Gutierrez
resumen: "Se documenta un ensayo piloto de adquisición de temperaturas con Arduino Uno, seis sensores LM35DZ y un DHT11, realizado para explorar la viabilidad del montaje y los sensores en Laboratorio II. Se estudia el enfriamiento de una barra de cobre mediante un modelo unidimensional de conducción con pérdidas distribuidas, su resolución numérica y el análisis de las diferencias con las mediciones. El informe distingue las verificaciones numéricas del alcance experimental y explicita las limitaciones de calibración, contacto térmico y repetibilidad."
pdf: /publicaciones/2026/efc-2026-001.pdf
materiales: /publicaciones/2026/efc-2026-001-materiales.zip
repositorio: https://github.com/javoxa/LaboratorioII-Ejemplo-Barra2D
datos: ""
doi: 10.5281/zenodo.24706061
licencia: CC BY 4.0 para el informe y los datos; MIT para el código
cita: ""
---

## Propósito del trabajo

Este informe es un **trabajo demostrativo del docente**. El montaje y la adquisición se desarrollaron para explorar la viabilidad de los materiales y de los sensores como apoyo a los trabajos de Laboratorio II.

El documento presenta el montaje, el registro de temperaturas, la formulación de un modelo físico, su resolución numérica y la interpretación de los resultados. El código y los datos permiten reconstruir el análisis.

## Alcance

El ensayo estudia principalmente el enfriamiento global de la barra. La diferencia inicial entre los nodos es comparable con el error instrumental de los sensores. La verificación numérica de la difusión axial se realiza mediante casos de referencia; la contrastación experimental de ese proceso requiere un perfil térmico inicial con mayores diferencias espaciales.

El informe explicita las limitaciones de calibración, referencia de tensión, contacto y retardo de sensores, medición del ambiente y repetibilidad. El ajuste y la comparación utilizan el mismo registro de enfriamiento.

## Materiales complementarios

El paquete incluye el firmware de Arduino, la interfaz de adquisición en Python, los dos registros originales, el modelo numérico, las verificaciones y las fuentes del informe. El modelo térmico del informe es unidimensional.

DOI del informe: **10.5281/zenodo.24706061**.
