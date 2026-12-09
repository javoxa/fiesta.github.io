# Sincronización colectiva: animación de portada

Modelo de `/Users/javo/programas/labo2/parches/grilla.c`, de Javier Gutierrez. Artículo asociado: Gutierrez y Aparicio (2015), Quasi-Deterministic Population Dynamics in Stochastic Coupled Maps, DOI 10.1142/S0218339015400124.

Es una realización nueva para divulgación, con un barrido temporal de dispersión. No reproduce una figura del artículo ni estima un punto crítico. Los originales de parches no se modificaron. En la portada la referencia se presenta únicamente como «Más…».

## Dinámica y tamaño

Red de 128×128 poblaciones (16.384 sitios), r=3.2, K=200, condiciones periódicas y semilla NumPy 43. El C original utiliza 10×10 sitios. D es la probabilidad de dispersión por paso, adimensional.

El modelo tiene reclutamiento de Poisson, dispersantes binomiales y reparto equiprobable entre los cuatro vecinos. Para generar esta animación se usa una forma equivalente por adelgazamiento y superposición de Poisson: si f_i = max(r n_i (1−n_i/K), 0), la población siguiente se obtiene con Poisson independientes de media (1−D) f_i + (D/4) Σ_vecinos f_j. Es la misma ley de transición condicional que producir individuos y dispersarlos por multinomiales, con una trayectoria pseudoaleatoria diferente.

Implementación eficiente: `scripts/simular_mapas_acoplados.py`. Se verifica la conservación de la suma de medias bajo la dispersión. La equivalencia se comprobó también con 20.000 realizaciones de un paso del reparto explícito: medias dentro de 1,71 errores estándar y varianzas compatibles con la ley Poisson. El caso f_i<0 se extiende como reclutamiento cero, equivalente al resultado de la rama de Poisson del encabezado original para ese caso.

D recorre 0, .05, .10, .15, .20, .25, .30, .40, .50 y .60. Cada nivel dura 600 pasos; el último se mantiene 30.000 pasos. El tiempo de relajación se amplía al aumentar el tamaño. Es un barrido con transitorios, no una curva de equilibrio.

`scripts/grilla_portada.c` conserva además una adaptación explícita del algoritmo original, con comprobaciones de no negatividad y conservación en el reparto. Requiere `aleatorios.h`, que no se redistribuye. La opción FAST_DISPERSAL realiza el mismo reparto multinomial mediante tres binomiales condicionales. Este C es una implementación de referencia; el GIF de 128×128 se generó con la versión de Poisson equivalente en NumPy.

## Color y coherencia de fase

Se representan poblaciones instantáneas: verde para n/K ≥ 1−1/r, ocre para n/K < 1−1/r. El umbral es el punto fijo del mapa local. Cada fragmento conserva pasos consecutivos, con ambas paridades, para mostrar las subidas y bajadas y su sincronización a difusividad alta.

«Coherencia de fase» es el parámetro de orden |promedio espacial(signo(a_i))|, donde a_i = promedio en 20 pasos de [(-1)^t (n_i/K − (1−1/r))]. La resta constante se cancela en cada ventana par. Se muestra el último valor calculado hasta completar una nueva ventana. Cercano a 0 indica fases compensadas; cercano a 1, predominio de una fase compartida. No determina el color del cuadro.

Se muestran los últimos 12 pasos de cada nivel y los últimos 24 del nivel final: 132 cuadros de 300 ms, con una pausa de cierre. Entre fragmentos se omite la relajación; el contador de pasos deja visible el salto. Al terminar, el bucle vuelve al inicio. No se interpola ni se invierte la dinámica.

## Reproducción

1. `python3 scripts/simular_mapas_acoplados.py salida.txt`
2. `python3 scripts/generar_mapas_acoplados.py salida.txt`

Dependencias de generación: NumPy y Pillow. La web solo sirve el GIF y una imagen estática. El renderizador mantiene cada sitio como un bloque de 3×3 píxeles, sin interpolación, dentro de una grilla visible de 384×384 píxeles.

El botón de pausa y la preferencia de reducción de movimiento muestran el primer fotograma estático.
