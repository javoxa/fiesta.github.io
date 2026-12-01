# El blog del Grupo de Física Estadística Aplicada

Blog del Grupo de Física Estadística Aplicada, Departamento de Física, Facultad de Ciencias Exactas, Universidad Nacional de Salta. Incluye novedades de investigación y extensión y la colección **Estudios de Física Computacional**, con el subtítulo **Trabajos en modelización y métodos numéricos aplicados a la física.** Jekyll, Markdown y CSS; publicación en GitHub Pages. La edición 2026 está en preparación; no se han incorporado informes ni DOI ficticios.

## Publicar en GitHub Pages

Para los commits preparados en esta Mac, usar [docs/publicar-desde-mac.md](docs/publicar-desde-mac.md). El primer informe corresponde al trabajo demostrativo del docente con Arduino; tiene el número editorial EFC-2026-001 y está publicado en Zenodo con DOI **10.5281/zenodo.24706061**.

1. Subir estos archivos a la rama `main` de `javoxa/fiesta.github.io`.
2. En **Settings → Pages → Build and deployment**, elegir **Deploy from a branch**, rama **main**, carpeta **/ (root)** y guardar.
3. Revisar el resultado del despliegue en GitHub. La dirección inicial es `https://javoxa.github.io/fiesta.github.io/`.

No hace falta renombrar el repositorio para usar un dominio propio. `fiesta.github.io` es un nombre de repositorio; para este usuario no corresponde a un sitio de usuario, que se llamaría `javoxa.github.io`.

## Escribir una entrada

Copiar `plantillas/entrada.md` a `_posts/AAAA-MM-DD-titulo.md`, completar los metadatos y escribir en Markdown. Usar `category: Investigación` o `category: Extensión` para que la entrada también aparezca en la sección correspondiente. Los archivos de `plantillas/` están excluidos de la publicación. Imágenes en `assets/`; los enlaces locales usan `relative_url` para funcionar con y sin dominio propio.

## Incorporar un informe definitivo

1. Completar la preparación editorial y el registro de Zenodo según [docs/publicacion.md](docs/publicacion.md).
2. Copiar `plantillas/trabajo.md` a `_trabajos/apellido-tema.md`; crear la carpeta si aún no existe.
3. Completar autores, fecha efectiva y resumen. Colocar el PDF definitivo en `publicaciones/2026/` y escribir su ruta en `pdf` (por ejemplo `/publicaciones/2026/apellido-tema.pdf`). Agregar el enlace al código en `repositorio` y, si corresponde, a los datos en `datos`.
4. Completar DOI real, licencia acordada y cita cuando correspondan. En `doi`, escribir solo el identificador (`10.5281/zenodo.…`), sin URL. `ciclo` debe ser un número, por ejemplo `2026`. `numero` es opcional y permite asignar un identificador editorial. Si `cita` está vacío, la ficha genera una referencia a partir de sus metadatos.
5. Revisar la ficha y el índice del ciclo. Se actualizan automáticamente desde la colección; un informe puede estar en la web con su PDF antes de incorporar el DOI de Zenodo.

Para otro año, crear una página como `estudios-de-fisica-computacional/2026.html`, actualizar su ciclo en el include `indice-trabajos.html` y agregar la edición en `_data/ediciones.yml`. El volumen anual puede tener un registro propio en Zenodo, además de los registros de cada informe.

## Dominio fisicaestadistica.com.ar

Ver el estado y los pasos concretos en [docs/dominio.md](docs/dominio.md). Confirmar la escritura exacta del dominio registrado antes de aplicarlos.

Consultar los valores vigentes en la [documentación oficial de GitHub](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site).

1. Delegar el dominio desde NIC Argentina a un proveedor de DNS. NIC administra la delegación; la zona DNS se configura en el proveedor elegido.
2. Verificar el dominio en GitHub según sus instrucciones y agregar `fisicaestadistica.com.ar` en **Settings → Pages → Custom domain**, antes de apuntar los registros DNS a Pages.
3. En el proveedor DNS, configurar los registros `A` del dominio raíz con los destinos que indica GitHub. Si se utiliza `www`, su `CNAME` apunta a `javoxa.github.io`, sin nombre de repositorio.
4. Cuando GitHub confirme el dominio, cambiar `_config.yml` a `url: https://fisicaestadistica.com.ar` y `baseurl: ""`. Conservar el archivo `CNAME` que crea GitHub al guardar el dominio para publicación desde una rama.
5. Activar **Enforce HTTPS** cuando esté disponible y comprobar la portada, páginas internas y RSS.

No se incluye todavía un `CNAME` para evitar activar un dominio que aún no se verificó ni configuró.

## Vista local

Con Ruby y Bundler compatibles:

```sh
bundle install
bundle exec jekyll serve
```

Abrir la dirección indicada por Jekyll, incluyendo `/fiesta.github.io/` si se mantiene el `baseurl` inicial.

## Licencias

Se conserva el archivo `LICENSE` GPL-3.0 del repositorio original. La licencia del código del sitio se distingue de las condiciones de los informes y sus materiales: cada informe debe indicar las que acuerden sus titulares. No se asigna una licencia abierta a los trabajos por defecto.

## Fuentes de la configuración

- [GitHub Pages: tipos de sitio y direcciones](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)
- [GitHub Pages: configurar el origen de publicación](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [GitHub Pages: dominio propio](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
- [NIC Argentina: delegación de dominios](https://nic.ar/es/ayuda/instructivos/delegacion-de-dominios)
- [Zenodo: crear un registro](https://help.zenodo.org/docs/deposit/create-new-upload/)
