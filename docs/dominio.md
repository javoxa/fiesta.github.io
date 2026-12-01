# Conectar el dominio con GitHub Pages

Dominio confirmado por el titular el 1 de diciembre de 2026: **fisicaestadistica.com.ar**. Su configuración pública sigue pendiente de acceso a GitHub y al proveedor DNS.

## Estado al preparar la publicación

- El repositorio remoto es `https://github.com/javoxa/fiesta.github.io`.
- La prueba de subida del 1 de diciembre de 2026 no pudo autenticarse. Hace falta conectar GitHub o habilitar una sesión de escritura en el repositorio.
- Las consultas DNS públicas iniciales no devolvieron registros NS ni A para `fisicaestadistica.com.ar`, ni NS para `fisicaestadisitica.com.ar`. Esto no permite determinar por sí solo el estado registral; hay que revisar la cuenta de NIC Argentina.

## Secuencia

1. Publicar la web en GitHub Pages y comprobar la dirección temporal.
2. Confirmar el proveedor DNS de `fisicaestadistica.com.ar`. Si no tiene uno, elegirlo y crear la zona DNS antes de delegar desde NIC Argentina.
3. Verificar el dominio en GitHub mediante el registro TXT que indique la cuenta; su valor es específico de esa verificación.
4. Guardar el dominio en Settings → Pages → Custom domain.
5. Crear los registros de la tabla en el proveedor DNS y delegar el dominio a sus servidores desde NIC Argentina, según corresponda.
6. Cambiar `url` al dominio confirmado y `baseurl` a una cadena vacía en `_config.yml`; conservar el archivo `CNAME` que crea GitHub si se publica desde una rama.
7. Comprobar DNS, HTTPS y páginas internas. Activar Enforce HTTPS cuando GitHub lo habilite.

## Registros de GitHub Pages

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
