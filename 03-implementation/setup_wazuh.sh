#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"

if [ ! -f .env ]; then
  cp .env.example .env
  chmod 600 .env
fi
if [ ! -f config.yml ]; then
  cp config.yml.example config.yml
  chmod 600 config.yml
fi

if [ ! -x wazuh-certs-tool.sh ]; then
  curl -fsS -o wazuh-certs-tool.sh https://packages.wazuh.com/production/5.x/installation-assistant/wazuh-certs-tool-5.0.0.sh
  chmod 700 wazuh-certs-tool.sh
fi

if [ "$(id -u)" -eq 0 ]; then
  echo "Run this script as a normal user with sudo available; generated credentials are returned to that user." >&2
  exit 1
fi

sudo sysctl -w vm.max_map_count=262144
sudo bash tools/utils/deployment/certificates-conf.sh --cert --copy --priv
sudo bash tools/utils/deployment/credentials-conf.sh

docker compose --env-file .env config --quiet
echo "Wazuh 5.0.0 certificates and unique component credentials are prepared."
echo "Start the stack with: docker compose --env-file .env up -d"
