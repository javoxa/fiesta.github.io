# Presentación del simulador térmico

Página nueva: `/software/`. La pestaña se llama TermoLab (`software_nav_title`), según la elección del usuario. El proyecto, la aplicación y el repositorio conservan YoguiCuentas (`software_title`), por aclaración expresa del usuario. La portada del proyecto y su noticia utilizan YoguiCuentas. No se renombró la aplicación ni el repositorio.

Contenido basado en README público de https://github.com/javoxa/YoguiCuentas (ediciones beta Linux/OpenCL 0.2.5 y macOS/Metal 0.12.0) y documentación local de la línea Metal 0.14.0. La convección natural se presenta como desarrollo, sin atribuirla a la versión pública previa.

Imagen: copia sin editar de `YoguiCuentas/resultados/geometria_demo/L_temperatura_flujo.png`. Es una exportación del campo con flujo térmico, no una captura de la interfaz ni un benchmark.

Los PDF enlazan al informe técnico ya disponible en el repositorio. No se añadió DOI, descarga de una release no comprobada ni métricas de velocidad. La pestaña y el enlace de Investigación usan el mismo nombre configurable.

Actualización del 9 de diciembre de 2026: se destaca la separación grilla/renderizado OpenGL como aporte central, con ejemplo 33×33 frente a imagen 1280×720 tomado del informe técnico. El buen comportamiento en problemas lineales se condiciona a resolver sus escalas y comprobar el refinamiento. Se explicita que la interpolación visual no altera el campo numérico. OpenGL se atribuye a Linux, sin trasladarlo a la implementación gráfica nativa de macOS. La aleta conjugada se identifica como funcional en el desarrollo macOS, según la confirmación del autor y CONVECCION_NATURAL.md. Windows se conserva como línea futura sin prioridad actual.

Imagen de la aleta: `/Users/javo/programas/labo2/yoguicuentas_Mapa_de_temperatura.png`, exportación proporcionada por el autor, copiada sin modificaciones a `assets/aleta-conveccion-macos.png` (3200×2000). Se observó en la app macOS v0.14.0 el escenario «aleta recta», modo «Conducción + convección natural», grilla 33×25 y el mensaje de guardado con ese nombre. Se conserva la imagen original y se vincula su resolución completa. La leyenda distingue flujo conductivo y velocidad del fluido.

A pedido del autor, la imagen principal de «En desarrollo» se reemplazó por una captura sin editar de la ventana de YoguiCuentas Metal 0.14.0, obtenida mediante CUA de la app abierta. Archivo: `assets/aleta-ventana-macos.jpg` (2560×1520). La exportación del campo se conserva como enlace complementario. La captura muestra t=6 s, malla 33×25, controles, escala y datos de la corrida.

Ajuste del 9 de diciembre de 2026: se retiran los enlaces destacados a los PDF provisionales de YoguiCuentas, por indicación contextual del autor sobre su revisión pendiente. Se conservan el repositorio y las guías. Se incorpora como etapa futura el informe definitivo en Zenodo después de Windows y de ampliar Linux con las funciones de Metal. No se modifican el repositorio de la app ni sus informes existentes. La sección Extensión queda fuera del menú y de la compilación; su fuente extension.md se conserva para reactivarla más adelante.

Aclaración posterior del autor: se mantienen ambos PDF existentes, identificados en la web como «Informe de avance» / «Progress report», con indicación de su carácter provisional y revisión pendiente. No se editan los PDF. Se distingue expresamente la futura versión definitiva para Zenodo. Esta decisión reemplaza la retirada de enlaces descrita en el ajuste anterior.
