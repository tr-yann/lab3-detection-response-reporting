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

if ! grep -qx 'WAZUH_VERSION=5.0.0' .env || ! grep -qx 'WAZUH_IMAGE_VERSION=5.0.0' .env; then
  echo ".env must pin WAZUH_VERSION and WAZUH_IMAGE_VERSION to 5.0.0; review it before continuing." >&2
  exit 1
fi

# Pin the Wazuh 5.0.0 certificate utility to its published SHA-256 digest.
EXPECTED_WAZUH_CERTS_TOOL_SHA256="087ad70b9a5e5801c9958e525f1a6b2b44b1f4d8b24ef291c4dc37426612de8a"
if ! command -v sha256sum >/dev/null 2>&1; then
  echo "sha256sum is required to verify the Wazuh certificate utility." >&2
  exit 1
fi

curl -fsS -o wazuh-certs-tool.sh.tmp https://packages.wazuh.com/production/5.x/installation-assistant/wazuh-certs-tool-5.0.0.sh
if ! printf '%s  %s\\n' "$EXPECTED_WAZUH_CERTS_TOOL_SHA256" "wazuh-certs-tool.sh.tmp" | sha256sum --check --status; then
  rm -f wazuh-certs-tool.sh.tmp
  echo "Wazuh certificate utility checksum verification failed; refusing to execute it." >&2
  exit 1
fi
chmod 700 wazuh-certs-tool.sh.tmp
mv -f wazuh-certs-tool.sh.tmp wazuh-certs-tool.sh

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
