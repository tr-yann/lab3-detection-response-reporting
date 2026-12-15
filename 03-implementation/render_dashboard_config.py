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


def render(env_file: Path, template_file: Path, output_file: Path) -> Path:
    if not env_file.is_file():
        raise FileNotFoundError("Missing .env. Copy .env.example to .env and set unique secrets first.")

    password = read_env(env_file).get("WAZUH_API_PASSWORD", "")
    if not re.fullmatch(r"[A-Za-z0-9.*+?-]{8,64}", password):
        raise ValueError("WAZUH_API_PASSWORD must be 8-64 characters and use only letters, digits, . * + ? -")
    if not (re.search(r"[A-Z]", password) and re.search(r"[a-z]", password)
            and re.search(r"[0-9]", password) and re.search(r"[.*+?-]", password)):
        raise ValueError("WAZUH_API_PASSWORD must contain upper/lowercase letters, a digit and a symbol.")

    template = template_file.read_text(encoding="utf-8")
    if template.count("__WAZUH_API_PASSWORD__") != 1:
        raise ValueError("Expected exactly one dashboard password placeholder.")
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(template.replace("__WAZUH_API_PASSWORD__", password), encoding="utf-8")
    output_file.chmod(0o600)
    return output_file


def main() -> None:
    try:
        output = render(ENV_FILE, TEMPLATE, OUTPUT)
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc)) from exc
    print(f"Rendered dashboard API configuration to {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
