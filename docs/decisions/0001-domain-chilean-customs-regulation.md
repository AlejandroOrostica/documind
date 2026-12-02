# ADR-0001: Dominio de documentos, normativa chilena de comercio exterior

- **Estado:** aceptada
- **Fecha:** 2026-12-02

## Contexto

DocuMind necesita un corpus público para responder preguntas con citas. Se evaluaron tres opciones:

- **A.** Normativa chilena de comercio exterior (Servicio Nacional de Aduanas).
- **B.** Documentación de FastAPI.
- **C.** Documentación de PostgreSQL.

## Decisión

Usar la **normativa chilena de comercio exterior** (opción A).

## Razones

- **Los evals miden el RAG y no la memoria del modelo.** Un LLM ya conoce FastAPI y PostgreSQL de su entrenamiento, así que puede responder bien sin usar los fragmentos recuperados y esconder fallas de recuperación. Con normativa local y específica, una respuesta correcta tiene que venir del contexto. En M0 ya se observó al modelo inventando una tasa que no reconozco en la normativa.
- **Es un dominio real, regulado, en español y con respuestas verificables**, lo que facilita armar un dataset dorado.
- Se conecta con experiencia previa (documentos tributarios del SII) y con el proyecto ImportDocs.

## Consecuencias

- Los documentos vienen mayormente en **PDF**, así que la ingesta es más difícil (tablas, encabezados, numeración de artículos).
- Se requieren **embeddings multilingües** con buen desempeño en español.
- Antes de redistribuir los documentos hay que revisar sus términos de uso. Los documentos no se versionan en git (`data/` está ignorada) y se descargan con un script.
- Para bajar el riesgo, M5 parte con un subconjunto pequeño de documentos (unos 10).
