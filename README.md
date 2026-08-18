
# Fake News Analyzer

## Descripción

Fake News Analyzer es una red neuronal que analiza el contenido textual de
noticias y las clasifica según las categorías que resulten del dataset
seleccionado. El esquema de clasificación —binario (Real / Fake) o con más
categorías— se define en la etapa de investigación y diseño, según los
datasets disponibles y su calidad.

El sistema no determina con certeza absoluta si una noticia es verdadera o
falsa. Funciona como un clasificador basado en patrones aprendidos de un
dataset, que devuelve una predicción junto con un nivel de confianza.

## Objetivo

Desarrollar un sistema de clasificación de texto con redes neuronales:
selección y preparación de un dataset, diseño y entrenamiento de un modelo,
y evaluación con métricas estándar de Machine Learning.

## Funcionamiento esperado

\`\`\`text
Noticia
   ↓
Preprocesamiento
   ↓
Red neuronal
   ↓
Predicción
   ↓
Resultado
\`\`\`

La arquitectura concreta del preprocesamiento y de la red neuronal se define
en etapas posteriores.

## Estructura del proyecto

\`\`\`text
fake-news-analyzer/
├── data/          → datasets y scripts de procesamiento de datos
├── models/        → modelos entrenados
├── training/      → código de preprocesamiento, entrenamiento y evaluación
├── tests/         → tests del proyecto
├── docs/          → documentación adicional
├── requirements.txt
└── README.md
\`\`\`
