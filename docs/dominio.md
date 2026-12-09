> **Estado verificado el 8 de diciembre de 2026:** delegación activa en Cloudflare; certificado de GitHub Pages aprobado para `fisicaestadistica.com.ar` y `www.fisicaestadistica.com.ar`; HTTPS obligatorio activado. La dirección principal responde HTTP 200 con validación TLS correcta y las direcciones HTTP y www redirigen a HTTPS. Se reinició la emisión quitando y restaurando el mismo dominio en Pages, según la guía de GitHub. Las referencias a delegación o certificado pendientes que siguen describen la preparación inicial. Los borradores locales de la revista y la animación no se publicaron con esta corrección.

# Conectar el dominio con GitHub Pages

Dominio confirmado por el titular: **fisicaestadistica.com.ar**. El blog se publicó inicialmente en **https://javoxa.github.io/fiesta.github.io/**. La configuración definitiva usa **https://fisicaestadistica.com.ar/** y requiere completar la delegación en NIC Argentina.

## Estado al preparar la publicación

- El repositorio remoto es `https://github.com/javoxa/fiesta.github.io`.
- El 2 de diciembre de 2026 se subió el blog y se activó GitHub Pages desde `main`, carpeta `/`. El primer despliegue finalizó correctamente y la portada respondió HTTP 200.
- La consulta DNS pública del 2 de diciembre devolvió NXDOMAIN para `fisicaestadistica.com.ar`; el titular confirmó que el dominio está registrado en NIC Argentina y aún no tiene proveedor DNS configurado.
- Se creó la zona en Cloudflare, plan Free. Se importaron y verificaron cuatro registros A y un CNAME, todos en modo DNS only.
- Cloudflare asignó **brady.ns.cloudflare.com** y **lola.ns.cloudflare.com**. Esos son los servidores de nombres que deben cargarse en NIC Argentina.
- `_config.yml` y `CNAME` están preparados para el dominio definitivo. La emisión del certificado HTTPS de GitHub depende de que la delegación y los registros DNS sean visibles públicamente.

## Paso pendiente en NIC Argentina

Ingresar con la cuenta titular, abrir el dominio `fisicaestadistica.com.ar` y elegir **Delegar**. Cargar como servidores de nombres:

```text
brady.ns.cloudflare.com
lola.ns.cloudflare.com
```

Guardar la delegación. Se usan los nombres asignados por Cloudflare; no se elige autodelegación ni se cargan las IP de GitHub como servidores DNS. Si el trámite muestra servidores anteriores, revisarlos y reemplazarlos por los asignados a esta zona.

## Secuencia

1. Publicar la web en GitHub Pages y comprobar la dirección temporal.
2. Confirmar el proveedor DNS de `fisicaestadistica.com.ar`. Si no tiene uno, elegirlo y crear la zona DNS antes de delegar desde NIC Argentina.
3. Verificar el dominio en GitHub mediante el registro TXT que indique la cuenta; su valor es específico de esa verificación.
4. Guardar el dominio en Settings → Pages → Custom domain.
5. Crear los registros de la tabla en el proveedor DNS y delegar el dominio a sus servidores desde NIC Argentina, según corresponda.
6. Cambiar `url` al dominio confirmado y `baseurl` a una cadena vacía en `_config.yml`; conservar el archivo `CNAME` que crea GitHub si se publica desde una rama.
7. Comprobar DNS, HTTPS y páginas internas. Activar Enforce HTTPS cuando GitHub lo habilite.

## Registros de GitHub Pages

Archivo preparado para importar en Cloudflare: [fisicaestadistica.com.ar.zone](fisicaestadistica.com.ar.zone). Usar **DNS only**, sin proxy, para la configuración inicial de estos registros. Los nombres de servidores que se cargan en NIC Argentina serán los asignados por Cloudflare a esta zona.

Valores consultados en la documentación oficial el 1 de diciembre de 2026:

| Nombre | Tipo | Destino |
| --- | --- | --- |
| @ | A | 185.199.108.153 |
| @ | A | 185.199.109.153 |
| @ | A | 185.199.110.153 |
| @ | A | 185.199.111.153 |
| www | CNAME | javoxa.github.io |

El CNAME de `www` apunta al usuario de GitHub, sin el nombre del repositorio. Los servidores NS que se cargan en NIC Argentina son los del proveedor DNS; las direcciones A de esta tabla se configuran dentro de la zona DNS.

Fuentes: [GitHub Pages: dominio propio](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site), [NIC Argentina: delegación de dominios](https://nic.ar/es/ayuda/instructivos/delegacion-de-dominios).
