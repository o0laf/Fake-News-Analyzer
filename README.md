
# Fake News Analyzer

## Descripcion

Fake News Analyzer es una red neuronal que analiza el contenido textual de
noticias y las clasifica segun las categorias que resulten del dataset
seleccionado. El esquema de clasificacion -binario (Real / Fake) o con mas
categorias- se define en la etapa de investigacion y diseno.

El sistema no determina con certeza absoluta si una noticia es verdadera o
falsa. Funciona como un clasificador basado en patrones aprendidos de un
dataset, que devuelve una prediccion junto con un nivel de confianza.

## Objetivo

Desarrollar un sistema de clasificacion de texto con redes neuronales:
seleccion y preparacion de un dataset, diseno y entrenamiento de un modelo,
y evaluacion con metricas estandar de Machine Learning.

## Estructura del proyecto

fake-news-analyzer/

- data/          -> datasets y scripts de procesamiento de datos
- models/        -> modelos entrenados (pesos, tokenizer)
- training/      -> codigo de preprocesamiento, entrenamiento y evaluacion
- tests/         -> tests del proyecto
- docs/          -> documentacion adicional
- requirements.txt
- README.md

## Tecnologias

- Python
- Git
- TensorFlow / Keras

## Estado del proyecto

Estado: Preprocesamiento y arquitectura del modelo en desarrollo

## Roadmap

1. Boilerplate
2. Definicion detallada del problema
3. Investigacion y seleccion del dataset
4. Preprocesamiento de datos (aca estoy)
5. Diseno de la arquitectura
6. Implementacion de la red neuronal
7. Entrenamiento
8. Evaluacion
9. Optimizacion
10. Integracion con el resto del proyecto
11. Feedback loop
12. Documentacion final
