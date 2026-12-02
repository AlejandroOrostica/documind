# Aprendizajes: DocuMind

Resumen por módulo: qué construimos, decisiones, conceptos clave y lo que costó.

---

## M0: Entorno y costos (2026-12-02)

### Qué construimos

- Proyecto Python 3.12 gestionado con **uv** (layout `src/`, `uv.lock` versionado).
- **ruff** (reglas E, W, F, B, SIM, N, S, RUF, I, UP; `S101` ignorado en `tests/`) y **pytest** con `--strict-markers`.
- **PostgreSQL 18 + pgvector** en Docker Compose, expuesto solo en `127.0.0.1`, con healthcheck y la extensión `vector` creada en el primer arranque.
- `.gitignore` que excluye secretos, `.venv` y los documentos fuente. `.env.example` como plantilla.
- `scripts/first_call.py`: la primera llamada a Claude Haiku 5.5, que imprime la respuesta, el `stop_reason`, los tokens y el costo real.
- Repo público en GitHub (`documind`), con `CLAUDE.md` fuera del historial.

### Decisiones

- Dominio: normativa chilena de comercio exterior → [ADR-0001](decisions/0001-domain-chilean-customs-regulation.md).
- Embeddings: modelo local primero, API después → [ADR-0002](decisions/0002-local-embeddings-first.md).
- En desarrollo, solo Postgres corre en Docker; la app corre en local con uv. Python 3.12 fijado para que coincida con la futura imagen de producción.
- GitHub en vez de GitLab, por visibilidad como portafolio, y para sumar GitHub Actions a la experiencia que ya tengo con GitLab CI.

### Conceptos clave

- **Token:** la unidad del vocabulario del modelo. Es la unidad de lectura, de generación, de cobro y de ventana de contexto. Su largo varía: lo de "~4 caracteres" es un promedio, no un límite. El español usa más tokens que el inglés.
- **Costo** = `tokens × precio / 1.000.000`, con entrada y salida por separado. Haiku 5.5: $0,10 / $0,50 por MTok.
- **Por qué la salida cuesta más:** la entrada se procesa en paralelo (prefill) y la salida se genera token a token (decode), con una pasada completa del modelo por cada token.
- **Los tokens de razonamiento se cobran como salida** y cuentan para `max_tokens`. En la primera llamada, cerca del 80% de la salida fue razonamiento.
- **`stop_reason`:** `max_tokens` significa una respuesta cortada. Hay que revisarlo siempre.
- **`effort`:** con `low`, la salida bajó de 963 a 249 tokens (−73% de costo) en una pregunta simple.
- **Distancia coseno vs. L2:** el coseno mide el ángulo e ignora el largo del vector, y por eso sirve para comparar significados.
- **Alucinación observada:** con `effort` medium, el modelo inventó dos veces una "tasa de despacho del 0,5% del CIF", con total seguridad. Que una respuesta se repita no la hace correcta. Es la motivación de RAG con citas.
- **Una corrida no es evidencia:** comparar configuraciones requiere un eval (M7).

### Lo que me costó

- **Estimar el costo:** mi primera estimación fue $0,60 contra unos $0,0003 reales, porque olvidé que el precio es por millón de tokens.
- **Errores de configuración silenciosos o casi:** `line-lenght` en ruff, `"E,W"` como un solo selector y `user.mail` en git (que git no reconoce).
- El formato de `messages` (una lista de dicts con `role` y `content`) y `usage` anidado en la respuesta. El `TypedDict` del SDK no valida en tiempo de ejecución.
- Permisos: una carpeta creada con `sudo` quedó de root. No usar `sudo` dentro del proyecto.

### Costo del módulo

3 llamadas a Haiku 5.5: **≈ $0,0011**.
