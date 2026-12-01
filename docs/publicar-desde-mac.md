# Publicar desde esta Mac

Hay dos repositorios independientes:

- `LaboratorioII-Ejemplo-Barra2D`: informe del docente, código y datos, con sus licencias.
- `fiesta.github.io`: blog y colección Estudios de Física Computacional, con PDF y materiales descargables.

Desde Terminal:

```sh
bash /Users/javo/Documents/Clases/labo2/publicar_desde_mac.sh
```

También se pueden subir por separado:

```sh
bash /Users/javo/Documents/Clases/labo2/publicar_desde_mac.sh ejemplo
bash /Users/javo/Documents/Clases/labo2/publicar_desde_mac.sh blog
```

El script comprueba el remoto, la rama `main` y que no haya cambios sin commit. Sube primero los materiales científicos y luego el blog. No utiliza `--force`, no guarda contraseñas y no resuelve divergencias automáticamente. Si alguno de los comandos falla, se detiene y muestra el motivo.

La sesión de Zenodo, la vinculación con ORCID y el acceso de escritura de Git son independientes. Si GitHub solicita autenticación, hay que habilitarla para Git en esta Mac. No escribir tokens ni contraseñas en archivos o en el chat.

## Activar la web

Después del push del blog, abrir `javoxa/fiesta.github.io` en GitHub:

1. Settings → Pages.
2. Source: Deploy from a branch.
3. Branch: main; carpeta: / (root).
4. Guardar y comprobar el resultado del despliegue.

Dirección inicial: `https://javoxa.github.io/fiesta.github.io/`.

Para conectar el dominio confirmado `fisicaestadistica.com.ar`, seguir [dominio.md](dominio.md). No se activa el dominio antes de verificarlo y configurar su DNS.

## Zenodo

Crear la cuenta y vincular GitHub no publica el informe ni genera por sí solo su DOI. Para este primer informe se preparó un depósito manual con el PDF y el ZIP, como se explica en la guía local de prepublicación. Reservar el DOI en un borrador y comunicarlo para incorporarlo al documento antes de publicar.

El informe tiene el número editorial EFC-2026-001, que es independiente del DOI de Zenodo.
