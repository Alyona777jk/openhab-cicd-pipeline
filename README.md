# OpenHAB IoT CI/CD Pipeline

![Validate](https://github.com/YOUR_USERNAME/YOUR_REPO/actions/workflows/validate.yml/badge.svg)
![Tests](https://github.com/YOUR_USERNAME/YOUR_REPO/actions/workflows/test.yml/badge.svg)
![Build & Scan](https://github.com/YOUR_USERNAME/YOUR_REPO/actions/workflows/build.yml/badge.svg)
![Deploy](https://github.com/YOUR_USERNAME/YOUR_REPO/actions/workflows/deploy.yml/badge.svg)

Автоматизований CI/CD пайплайн для валідації конфігурації розумного дому на базі **OpenHAB 4**, модульного та інтеграційного тестування правил, збірки захищеного Docker-образу та безперервної доставки.

## Архітектура Pipeline

```text
[Git Push / PR] 
       │
       ├──► 1. validate.yml (YAML lint, PEP8, OpenHAB .items/.things/.rules syntax)
       │
       ├──► 2. test.yml (Pytest Unit & Regression tests + JUnit Artifact)
       │
       └──► 3. build.yml (Multi-stage Docker build -> Trivy Security Scan -> GHCR Push)
                 │ (тільки при успіху в гілці main)
                 ▼
            4. deploy.yml (Rolling Update Deployment в середовище Production)
Опис Workflows
validate.yml: Швидкий статичний аналіз (Quality Gate #1). Блокує некоректні відступи YAML, помилки в стилі коду Python та синтаксичні помилки в DSL-файлах OpenHAB.

test.yml: Запускає набір тестів pytest для перевірки логіки автоматизації освітлення та зберігає XML-звіт результатів у артефакти збірки.

build.yml: Використовує multi-stage Dockerfile для пакування перевіреної конфігурації в образ openhab/openhab:4.2.2-alpine, сканує вразливості через Trivy та публікує образ у GitHub Container Registry (ghcr.io) з тегами sha-<commit> та latest.

deploy.yml: Запускається автоматично після успішного завершення збірки в main (workflow_run) і виконує стратегію Rolling Update.

Стратегія тестування
Configuration Tests (tests/integration/test_openhab_config.py): Перевіряють валідність типів Items, баланс фігурних дужок у Things/Sitemaps та цілісність блоків rule / when / then / end.

Unit & Regression Tests (tests/unit/test_light_logic.py): Перевіряють граничні значення датчика освітленості, обробку винятків (від'ємні значення) та захист від повторного надсилання команди ON.
