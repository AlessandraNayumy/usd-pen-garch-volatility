# Volatilidad del tipo de cambio USD/PEN | GARCH(1,1)
Volatilidad condicional del tipo de cambio USD/PEN con GARCH(1,1): retornos log, validación cronológica y comparación QLIKE. Ejercicio académico (UNI).

## Objetivo
Estimar la volatilidad condicional del retorno diario del tipo de cambio interbancario venta (S/ por US$) y evaluar si un GARCH(1,1) supera a una varianza constante en una ventana de prueba cronológica. No pronostica el precio del dólar.

## Datos
BCRP, serie PD04638PD (tipo de cambio interbancario venta), 200 observaciones diarias de 12/01/2026 a 30/10/2026, **transcritas** en `datos_bcrp.csv` y sin imputación de feriados. **Pendiente: verificar la transcripción contra la descarga oficial** ([BCRP](https://estadisticas.bcrp.gob.pe/estadisticas/series/diarias/resultados/PD04638PD)). Esta ventana corta no equivale a la muestra prevista 2015–2026.

## Metodología
1. Retornos logarítmicos porcentuales (199 observaciones).
2. GARCH(1,1) gaussiano con media constante, estimado por máxima verosimilitud con restricciones (SLSQP; ω ≥ 1e-8, α, β ∈ [0, 0.999], α+β ≤ 0.999).
3. Entrenamiento cronológico (80 %) y 40 observaciones de prueba con predicción de varianza a un paso y actualización secuencial.
4. Comparación mediante QLIKE frente a varianza constante.

## Herramientas
Python, NumPy, pandas, SciPy, Matplotlib.

## Resultados reproducidos
| Parámetro | Valor |
|---|---|
| ω | 0.033803 |
| α | 0.67737 |
| β | 0.32163 |
| Persistencia α+β | 0.99900 (límite superior de la restricción) |
| QLIKE GARCH (test) | −1.2800 |
| QLIKE varianza constante (test) | −1.0024 |
| Volatilidad pronosticada, siguiente observación | 0.2578 % |

La persistencia llegó a la restricción superior: es una solución de frontera, por lo que **el pronóstico no debe presentarse como robusto**. Validar con una ventana más larga y especificaciones alternativas (asimetría, distribución t, quiebres) antes de extraer conclusiones.

![Volatilidad condicional](volatilidad.png)

## Reproducción
```bash
pip install -r requirements.txt
python analisis.py
```

## Contexto académico y coautoría
Ejercicio independiente basado en el tema de la investigación grupal del curso Análisis de Series de Tiempo (Universidad Nacional de Ingeniería, 2026). El documento de trabajo grupal identifica a Alessandra Nayumy Pozo Polinar, Alessandra Fiorella Cari Guizado, Frank Jefferson Lavado Taipe y Cindy Milagros Conislla Manrique; **no se reproduce ni publica**, y la investigación grupal no se considera concluida. La autora participó en la formulación del problema y de los objetivos del trabajo grupal; el código de este repositorio es un ejercicio complementario.

## Autoría y estado de validación
Ejercicio de aprendizaje preparado con asistencia de IA y publicado con fines académicos y de portafolio. Los resultados de este repositorio se reprodujeron ejecutando el código incluido (8 de diciembre de 2026); la revisión y réplica personal de la autora continúa. No constituye asesoramiento financiero, modelo de decisión crediticia ni publicación científica.
