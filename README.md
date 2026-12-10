# Análisis de la emigración peruana 2020-2023

Proyecto grupal del curso **Herramientas de Programación** (Universidad del Pacífico, 2025).
Analiza la evolución de la emigración peruana y las características de quienes permanecen en el extranjero, usando datos oficiales y visualizaciones en Python.

## Pregunta de investigación
¿Cómo ha evolucionado la emigración peruana entre 2020 y 2023 y qué perfil tienen quienes no retornan? El trabajo busca además relacionar este fenómeno con el impacto económico en el país (PBI y PNB).

## Datos
Estadísticas oficiales del INEI sobre migración internacional (ver `data/`). [Confirma la fuente exacta de cada archivo.]

## Qué hace el código
- `evolucion_emigrantes.py`: gráfico de línea de los peruanos residentes en el extranjero (2020-2023).
- `estado_civil_edad.py`: barras de emigrantes, retornantes y diferencia por grupo de edad.
- `sexo_edad.py`: diferencia entre quienes emigran y retornan por sexo y grupo de edad.

## Hallazgos
- Los peruanos residentes en el exterior pasaron de 2,94 millones en 2020 a 3,49 millones en 2023 (alrededor de +19%).
- De los emigrantes 2020-2024 analizados, aproximadamente el 89% no retornó.
- La permanencia se concentra en adultos jóvenes de 20 a 49 años.

## Herramientas
Python, pandas, NumPy, Matplotlib, Excel, Spyder.

## Cómo ejecutarlo
```bash
pip install -r requirements.txt
python evolucion_emigrantes.py
```

## Equipo
Proyecto realizado en grupo. Mi rol: [liderazgo y planificación, análisis de datos y gráficos, etc.]
