#!/usr/bin/env bash
# Exporta cada variable VAR_FILE=/ruta como VAR=<contenido del archivo>.
# Asi los Docker secrets quedan disponibles como variables de entorno
# (OPENAI_API_KEY, GOOGLE_API_KEY, ...) para cualquier libreria.
set -e

for var in $(env | grep -E '^[A-Z0-9_]+_FILE=' | cut -d= -f1); do
    name="${var%_FILE}"
    file="${!var}"
    if [ -z "${!name:-}" ] && [ -s "$file" ]; then
        export "$name"="$(tr -d '\r\n' < "$file")"
    fi
done

exec "$@"
