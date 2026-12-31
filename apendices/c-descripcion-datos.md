---
title: "C. Descripción de los datos"
---

Los datos son **simulados** y las emisoras, **ficticias**. Se generan con `datos/generar_datos.py`, que usa una semilla fija para obtener siempre los mismos valores.

## precios_emisoras.csv

Precios diarios de ocho emisoras, del 2 de enero de 2025 al 30 de junio de 2026. El calendario usa todos los días de lunes a viernes, sin descontar feriados.

| Columna | Descripción |
|---|---|
| `fecha` | Día de operación |
| `emisora` | Clave ficticia |
| `sector` | Sector económico |
| `cierre` | Precio de cierre en pesos |
| `volumen` | Acciones operadas en el día |

Incluye errores puestos a propósito: cinco cierres faltantes, un renglón duplicado, un precio en centavos y un día sin operación.

## reportes_trimestrales.csv

Seis reportes por emisora, de diciembre de 2024 a marzo de 2026.

| Columna | Descripción |
|---|---|
| `fecha_corte` | Fin del trimestre que describe |
| `fecha_publicacion` | Día en que se conoció |
| `unidad` | Unidad de los montos; BARRANCA reporta en miles |
| `ingresos`, `utilidad`, `deuda`, `activos` | Cifras del reporte |

## perfiles_emisoras.csv

Resultado del [capítulo 5](../parte-1/cap-05-aplicacion-financiera-1.ipynb): un renglón por emisora con rendimiento, volatilidad, máxima caída, importe operado y endeudamiento.
