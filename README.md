# SNR vs. cMCF — visualización interactiva

Visualización HTML interactiva de la evolución de tres mallas con SNR y cMCF, publicada en GitHub Pages.

## Abrir la animación

- **Sitio:** https://esteargmartacosta.github.io/SNR-/
- **Presentación con reproducción automática:** https://esteargmartacosta.github.io/SNR-/?present=1&autoplay=1
- **Estado del despliegue:** [Publicar SNR vs cMCF](https://github.com/EsteArgMartAcosta/SNR-/actions/workflows/pages.yml)

GitHub Pages está configurado con **GitHub Actions** y HTTPS obligatorio. Los dos paquetes de la animación están incorporados en `main`. El [primer despliegue completo](https://github.com/EsteArgMartAcosta/SNR-/actions/runs/45929789818) verificó los archivos, reconstruyó el sitio y terminó correctamente.

## Contenido y controles

Se muestran seis vistas: `lionhead`, `pegasus` y `xyz`, con SNR arriba y cMCF abajo. Cada trayectoria contiene 65 fotogramas, numerados de 0 a 64.

| Acción | Control |
| --- | --- |
| Reproducir o pausar | Botón de reproducción o barra espaciadora |
| Reiniciar y restaurar cámaras | Inicio, R o Home |
| Elegir fotograma | Deslizador o flechas izquierda/derecha |
| Ir al último fotograma | End |
| Cambiar velocidad | Selector 0.5×, 1× o 2× |
| Rotar una figura | Arrastrar en una vista |
| Acercar o alejar | Rueda del ratón |
| Modo de presentación | Botón Presentación o P |
| Pantalla completa | Botón Pantalla completa o F |

Las cámaras de SNR y cMCF se sincronizan para cada figura. La reproducción se detiene al final; al volver a reproducir comienza desde el inicio.

Parámetros opcionales: `present=1` oculta el encabezado y la ayuda, `autoplay=1` reproduce al terminar la carga y `frame=32` abre un fotograma concreto. La pantalla completa requiere una acción del usuario.

## Uso desde Google Slides

Añade un texto o una imagen a tu diapositiva y asígnale el enlace de presentación mediante **Insertar → Enlace**. El enlace abre esta visualización interactiva en el navegador. Los controles 3D funcionan en la página de GitHub Pages.

La primera visita descarga aproximadamente 40 MB. Abre la página antes de exponer para completar la carga.

## Integridad de los datos

`site-manifest.json` registra el tamaño y SHA-256 de los dos paquetes y de los 27 archivos reconstruidos. `scripts/build_site.py` comprueba los paquetes, rechaza rutas inesperadas, duplicados y diferencias de contenido, y reconstruye `_site/`.

Se verificó que los 15 archivos de datos comprimidos, el índice de las mallas y las dependencias Three.js y OrbitControls corresponden al HTML original. Las tres figuras conservan los 65 estados de ambos métodos. SNR muestra su tiempo `t` y cMCF su tiempo `τ`: avanzar conjuntamente por el índice de fotograma no establece igualdad entre esos tiempos.

Los paquetes conservan los avisos de licencia y todos los recursos se sirven desde este mismo sitio.

## Requisitos y alcance de la comprobación

El navegador necesita WebGL y `DecompressionStream`. El despliegue y la integridad de los archivos están comprobados. En el navegador remoto empleado para la comprobación visual apareció `Error creating WebGL context.`; por ello, la reproducción, la rotación y la pantalla completa no quedaron verificadas visualmente en ese entorno.

Si aparece ese mensaje, comprueba que tu navegador pueda usar WebGL y la aceleración gráfica. Los errores de descarga se muestran en la propia página junto a un botón para reintentar.

## Reconstrucción local

Con los dos ZIP de este repositorio en su ubicación original:

```bash
python3 scripts/build_site.py
python3 -m http.server --directory _site 8000
```

Abre http://localhost:8000/. Para publicar actualizaciones, conserva coherentes los paquetes y sus hashes; el flujo de GitHub Actions valida el contenido antes de desplegar.
