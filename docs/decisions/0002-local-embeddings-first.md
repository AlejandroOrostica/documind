# ADR-0002: Embeddings con un modelo local primero, API después

- **Estado:** aceptada
- **Fecha:** 2026-12-02

## Contexto

DocuMind necesita un modelo de embeddings multilingüe (el corpus está en español). Las opciones son un modelo open source local (por ejemplo BGE-M3 o multilingual-e5, con sentence-transformers) o una API (por ejemplo Voyage AI).

## Decisión

Empezar con un **modelo local open source** detrás de una interfaz `Embedder`, y agregar una API de embeddings más adelante (M6/M7) para comparar.

## Razones

- **Costo cero** en desarrollo. Re-indexar el corpus cada vez que cambia el chunking es gratis.
- No depende de la red ni de cuotas, y permite entender qué pasa dentro del modelo.
- La interfaz `Embedder` permite cambiar de modelo sin tocar el resto del sistema, y comparar ambos con las métricas de M7.

## Consecuencias

- Para producción, un modelo local implica una imagen pesada (torch), cold starts lentos y más CPU y memoria por instancia. Es probable que en producción se use una API, decisión que se tomará con datos de los evals.
- **Cambiar de modelo obliga a re-indexar todo el corpus**: los vectores de modelos distintos no son comparables. El nombre del modelo se guarda junto a cada embedding.
