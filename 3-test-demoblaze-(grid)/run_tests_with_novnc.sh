#!/bin/bash
set -e

docker compose down --remove-orphans || true

docker compose up -d selenium-hub chrome-node firefox-node edge-node

sleep 5

if [ "$CI" != "true" ]; then
    echo "Opening noVNC viewers..."

    for port in 7900 7901 7902; do
        url="http://localhost:${port}/?autoconnect=true&reconnect=true&resize=scale&password="
        xdg-open "$url" || open "$url" || start "$url"
    done

    sleep 3
fi

docker compose run --rm demoblaze-test-grid uv run pytest ./test.py -v