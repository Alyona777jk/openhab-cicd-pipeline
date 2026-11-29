# Stage 1: Конфігурація та підготовка прав
FROM alpine:3.20 AS config-builder
WORKDIR /build
COPY openhab/conf ./conf
# Видалення можливих системних сміттєвих файлів та перевірка наявності ключових папок
RUN find ./conf -name ".DS_Store" -delete && \
    test -d ./conf/items && test -d ./conf/rules

# Stage 2: Production образ OpenHAB
FROM openhab/openhab:4.2.2-alpine

LABEL org.opencontainers.image.title="OpenHAB Custom SmartHome"
LABEL org.opencontainers.image.description="Validated OpenHAB configuration image"

# Копіюємо підготовлену конфігурацію з правильними правами користувача openhab (UID 9001)
COPY --from=config-builder --chown=9001:9001 /build/conf /openhab/conf

# Healthcheck для перевірки готовності REST API OpenHAB
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
  CMD curl -f http://localhost:8080/rest/ || exit 1
