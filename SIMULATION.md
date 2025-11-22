# Simulación: Diario de un estudiante novato motivado

Este documento registra los pasos, errores y reflexiones diarias sobre la adopción de prácticas DevOps para un proyecto muy simple (una calculadora en Python).

Día 1 — Git

- Acción: Creé el módulo `calculator` con funciones básicas y tests en `tests/test_calc.py`.
- Error simulado: Olvidé cometer los cambios al principio — aprendí que siempre hay que `git add` y `git commit`.
- Reflexión en voz alta (estudiante novato): "No entiendo bien por qué no puedo abrir un PR si no hago commit — ahora lo veo: los PRs se basan en commits. Qué útil es `git status` para recordármelo."

*Problema real durante la ejecución:* Al ejecutar `pytest` en mi máquina, faltaba `pytest` en el entorno. Solución: instalarlo con `python -m pip install --user pytest`. Lección: documentar dependencias o usar un `venv`/`requirements.txt`.

Día 2 — Docker

- Pendiente: Añadir `Dockerfile` y probar que la app funciona en contenedor.

Día 3 — CI

- Pendiente: Añadir workflow de GitHub Actions para ejecutar `pytest` en PRs.

Día 4 — El Desastre

- Simulación: Otro compañero sube código roto en `feature/broken`; los tests fallan y CI nos salva de fusionarlo a `main`.

Día 5 — Conclusión

- Pendiente: Reflexionar cuánto tiempo y riesgo ahorra CI + Docker + Git.
