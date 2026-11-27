# SNR vs. cMCF — visualización interactiva

Configuración de publicación para el paquete `snr-vs-cmcf-github-pages.zip` proporcionado en la conversación.

## Estado

Este commit prepara la reconstrucción y el despliegue del sitio. **Por sí solo no sube los datos ni activa GitHub Pages.** La visualización se publicará cuando los dos paquetes estén en este repositorio y Pages esté habilitado.

## Finalizar la publicación

1. En [Settings → Pages](https://github.com/EsteArgMartAcosta/SNR-/settings/pages), selecciona **GitHub Actions** como Source.
2. En [Upload files](https://github.com/EsteArgMartAcosta/SNR-/upload/main), sube **juntos** `snr-site-1.zip` y `snr-site-2.zip`, sin descomprimir y sin cambiar sus nombres, a la raíz de la rama `main`. Confirma el commit.

Cada paquete es menor de 25 MiB. Ambos se entregaron en la conversación. **No son el ZIP original de 39 MB**: son dos paquetes preparados específicamente para este despliegue.

El flujo [Publicar SNR vs cMCF](https://github.com/EsteArgMartAcosta/SNR-/actions/workflows/pages.yml) verificará los hashes, reconstruirá los 27 archivos originales y publicará el sitio mediante GitHub Pages. No modifica las simulaciones ni convierte el HTML en video. Si el commit se hizo antes de habilitar Pages, vuelve a ejecutar el flujo desde Actions → Publicar SNR vs cMCF → Run workflow.

## Direcciones esperadas después de un despliegue exitoso

- Sitio: https://esteargmartacosta.github.io/SNR-/
- Presentación: https://esteargmartacosta.github.io/SNR-/?present=1&autoplay=1

Estas direcciones no indican que el despliegue haya terminado. Confirma su estado en Actions antes de compartirlas.

## Integridad y alcance

`site-manifest.json` contiene el tamaño y SHA-256 de los dos paquetes y de los 27 archivos del sitio. `scripts/build_site.py` rechaza archivos faltantes, duplicados, rutas inesperadas y diferencias de contenido; reconstruye el sitio en `_site/`.

Los paquetes conservan el HTML, CSS, JavaScript, Three.js, OrbitControls, los 15 archivos de datos comprimidos, metadatos y avisos de licencia del paquete original. No se añaden dependencias externas a la página. El material será público cuando se suba a este repositorio público.

Para reconstruir localmente, coloca los dos ZIP en la raíz y ejecuta `python3 scripts/build_site.py`; después, `python3 -m http.server --directory _site 8000`. Abre `http://localhost:8000/` y comprueba las seis vistas antes de presentar. Las comprobaciones de integridad no sustituyen una prueba de WebGL en tu navegador.
