# Río en el Delta

App web que muestra la altura del río, las próximas crecientes y bajantes y el viento en el Delta del Paraná (zona Caraguatá y San Fernando).

Creada por **Zuka**, con ayuda de Claude.

## Cómo usarla

Abrir `index.html` en un navegador con internet. No necesita instalación ni servidor.

## De dónde salen los datos

- Altura del río y pronóstico en San Fernando: [INA, Alerta Hidrológico](https://alerta.ina.gob.ar/a5/secciones?seriesId=52)
- Viento: [Open-Meteo](https://open-meteo.com/)
- Zona Caraguatá: lecturas del arroyo Carapachay, en la escala de San Fernando, y una estimación propia a partir del pronóstico del INA. El cálculo está en `herramientas/calibrar.py`.

## Importante

No es una app oficial. Para navegar o ante una crecida, consultar los [avisos de Hidrografía Naval](https://www.hidro.gob.ar/oceanografia/pronostico.asp) y Defensa Civil (103).
