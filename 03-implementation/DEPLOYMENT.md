# Wazuh 4.7.0 local deployment

This is a local training stack, not a production reference architecture. It binds service ports to loopback. Do not expose it directly to the Internet.

## Host requirements

- Docker Engine and Docker Compose v2.
- At least 4 CPU cores, 8 GB RAM and 50 GB free disk for a practical single-node lab.
- On Linux, set `vm.max_map_count=262144` for the indexer host.
- Keep the Docker host patched and restrict access to the project directory.

## 1. Prepare secrets

From this directory:

```bash
cp .env.example .env
chmod 600 .env
```

Replace every placeholder with a unique random secret. The API password must be 8-64 characters and include uppercase and lowercase letters, a digit and one of `. * + ? -`. Do not commit `.env`.

The indexer `admin` and `kibanaserver` passwords must also be reflected as password hashes in `config/wazuh_indexer/internal_users.yml`. The checked-in hashes are upstream demonstration hashes and must not be used as credentials.

## 2. Generate TLS certificates

```bash
docker compose -f generate-indexer-certs.yml run --rm generator
```

The generated certificates are local secrets. Do not commit `config/wazuh_indexer_ssl_certs/`.

## 3. Set indexer password hashes before starting the stack

Generate a bcrypt hash separately for the `admin` and `kibanaserver` passwords using the pinned Wazuh 4.7.0 image:

```bash
docker run --rm -it wazuh/wazuh-indexer:4.7.0 bash /usr/share/wazuh-indexer/plugins/opensearch-security/tools/hash.sh
```

Replace the corresponding `hash` values in `config/wazuh_indexer/internal_users.yml` with the generated hashes. Do not paste plaintext passwords into that file.

Start only the indexer:

```bash
docker compose up -d wazuh.indexer
```

After the indexer is healthy, apply the mounted security configuration:

```bash
docker compose exec wazuh.indexer bash -lc 'export JAVA_HOME=/usr/share/wazuh-indexer/jdk; bash /usr/share/wazuh-indexer/plugins/opensearch-security/tools/securityadmin.sh -cd /usr/share/wazuh-indexer/opensearch-security/ -nhnv -cacert /usr/share/wazuh-indexer/certs/root-ca.pem -cert /usr/share/wazuh-indexer/certs/admin.pem -key /usr/share/wazuh-indexer/certs/admin-key.pem -p 9200 -icl'
```

## 4. Render dashboard API credentials and start services

```bash
python render_dashboard_config.py
docker compose up -d
docker compose ps
```

The dashboard configuration is generated under `config/generated/` and excluded from Git. The Wazuh API password in `.env` and the generated dashboard configuration must match.

## 5. Verify the stack

- Confirm the indexer health check passes.
- Confirm all three services remain running.
- Access the dashboard through `https://127.0.0.1` and authenticate with the `admin` password configured above.
- Confirm the Wazuh API is reachable from the Compose network.
- Validate a test event against the local rules and retain the alert ID and timestamp as evidence.

A successful `docker compose config` check validates YAML and variable interpolation only. It does not prove that certificates, credentials, the indexer security database or services are operational. The deployment has not been represented as runtime-verified until these checks are executed on a Docker host.
