# Río en el Delta

App web que muestra la altura del río, las próximas crecientes y bajantes, el viento y el tiempo en el Delta del Paraná (Caraguatá y canal Arias, río Luján y Circunvalación, y San Fernando).

Creada por **Zuka**, con ayuda de Claude.

## Cómo usarla

Abrir `index.html` en un navegador con internet. No necesita instalación ni servidor.

## De dónde salen los datos

- Altura del río y pronóstico en San Fernando: [INA, Alerta Hidrológico](https://alerta.ina.gob.ar/a5/secciones?seriesId=52)
- Viento, tiempo y temperatura estimada del agua: [Open-Meteo](https://open-meteo.com/)
- Contador de uso: [Abacus](https://abacus.jsn.cam). Cada dispositivo suma una vez por día, por semana y por mes, sin enviar datos personales.
- Luján y Circunvalación: datos de San Fernando corridos 30 minutos, según la comparación con las lecturas diarias de Tigre.
- Caraguatá y Arias: lecturas del arroyo Carapachay, en la escala de San Fernando, y una estimación propia a partir del pronóstico del INA. El cálculo está en `herramientas/calibrar.py`.

## Importante

No es una app oficial. Para navegar o ante una crecida, consultar los [avisos de Hidrografía Naval](https://www.hidro.gob.ar/oceanografia/pronostico.asp) y Defensa Civil (103).
