# Wazuh 5.0.0 local deployment

This lab uses the official Wazuh Docker 5.0.0 single-node deployment. It is a local training environment, not a production reference architecture. All published service ports are bound to loopback.

## Host requirements

- Docker Engine and Docker Compose v2.
- Linux host with at least 4 CPU cores, 8 GB RAM and 50 GB free disk for a practical single-node lab.
- Set `vm.max_map_count=262144` on the Linux Docker host.
- Keep the Docker host patched and restrict access to this project directory.

## 1. Prepare certificates and credentials

From the repository root:

```bash
cd 03-implementation
cp .env.example .env
chmod 600 .env
bash setup_wazuh.sh
```

The setup script downloads the Wazuh 5.0.0 certificate utility from the official Wazuh package repository, creates certificates for the local Compose hostnames, and generates unique passwords for the Indexer, Manager and Dashboard using Wazuh's password policy.

The generated credentials are stored in `config/credentials/`; certificates are stored under `config/`. These are local secrets and are excluded from Git. Keep the credential files securely: they are needed to recover the generated passwords. Do not commit them or publish them in CI logs.

The default certificate configuration uses `127.0.0.1` and the Compose DNS name `wazuh.manager`. It is designed for local agents and local API access only. If agents must connect from another host, update `config.yml` with the Docker host's reachable address and DNS name before running the setup script, then regenerate certificates.

## 2. Start the stack

```bash
docker compose --env-file .env pull
docker compose --env-file .env up -d
docker compose --env-file .env ps
```

Allow the Indexer and Manager health checks to become healthy before using the Dashboard. First startup may take several minutes while services initialize.

## 3. Access the Dashboard

Open `https://127.0.0.1:8443`. The administrator username is `admin`; retrieve the generated password locally:

```bash
grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' config/credentials/indexer.env | cut -d= -f2-
```

The Dashboard uses a locally generated certificate. Your browser may warn that the certificate is not publicly trusted; verify the certificate fingerprint and use this only on the local lab host.

## 4. Validate the deployment

- Confirm the Indexer, Manager and Dashboard containers remain healthy.
- Confirm the Dashboard is reachable on loopback only.
- Enrol a local test agent and verify its connection.
- Generate a test event, confirm it is indexed, and verify that the mounted local rule produces the expected alert.
- Retain the alert ID, timestamp, rule ID and relevant container health output as evidence.

A successful `docker compose config` check validates YAML and variable interpolation only. It does not prove that certificates, credentials, the Indexer security database or services are operational. The deployment has not been represented as runtime-verified until these checks are executed on a Docker host.

## 5. Stop and clean up

```bash
docker compose --env-file .env down
```

This stops containers but preserves named volumes and local credentials. Do not add `-v` unless you intentionally want to destroy the lab's stored data and indexes. Securely archive or remove generated credentials and certificates when the lab is decommissioned.
