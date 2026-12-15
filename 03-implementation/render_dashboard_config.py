from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ENV_FILE = ROOT / ".env"
TEMPLATE = ROOT / "config" / "wazuh_dashboard" / "wazuh.yml"
OUTPUT = ROOT / "config" / "generated" / "wazuh.yml"


def read_env(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"Malformed .env line: {raw!r}")
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()
    return values


def main() -> None:
    if not ENV_FILE.is_file():
        raise SystemExit("Missing .env. Copy .env.example to .env and set unique secrets first.")

    values = read_env(ENV_FILE)
    password = values.get("WAZUH_API_PASSWORD", "")
    if not re.fullmatch(r"[A-Za-z0-9.*+?-]{8,64}", password):
        raise SystemExit("WAZUH_API_PASSWORD must be 8-64 characters and use only letters, digits, . * + ? -")
    if not (re.search(r"[A-Z]", password) and re.search(r"[a-z]", password)
            and re.search(r"[0-9]", password) and re.search(r"[.*+?-]", password)):
        raise SystemExit("WAZUH_API_PASSWORD must contain upper/lowercase letters, a digit and a symbol.")

    template = TEMPLATE.read_text(encoding="utf-8")
    if "__WAZUH_API_PASSWORD__" not in template:
        raise SystemExit("Dashboard template placeholder is missing; refusing to overwrite output.")
    rendered = template.replace("__WAZUH_API_PASSWORD__", password)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(rendered, encoding="utf-8")
    OUTPUT.chmod(0o600)
    print(f"Rendered dashboard API configuration to {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
