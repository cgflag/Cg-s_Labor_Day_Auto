import datetime
import json
import os
from pathlib import Path

import requests


def load_task_config(root: Path) -> dict:
    config_path = root / "scripts" / "task_config.json"
    if not config_path.exists():
        raise FileNotFoundError(f"Missing config file: {config_path}")

    config = json.loads(config_path.read_text(encoding="utf-8"))
    required_keys = ["task_type", "model"]
    missing_keys = [k for k in required_keys if not str(config.get(k, "")).strip()]
    if missing_keys:
        raise RuntimeError(f"Missing required config keys: {', '.join(missing_keys)}")
    return config


def resolve_prompt_file(root: Path, task_type: str) -> Path:
    candidates = [
        root / "prompts" / f"{task_type}.md",
        root / ".github" / "prompts" / f"{task_type}.md",
    ]
    for path in candidates:
        if path.exists():
            return path
    raise FileNotFoundError(
        "Prompt file not found. Expected one of: "
        + ", ".join(str(p) for p in candidates)
    )


def main() -> None:
    api_key = os.getenv("SILICON_FLOW_KEY", "").strip()

    if not api_key:
        raise RuntimeError("Missing SILICON_FLOW_KEY")

    root = Path(__file__).resolve().parents[1]
    config = load_task_config(root)
    task_type = os.getenv("TASK_TYPE", "").strip() or config["task_type"].strip()
    model = config["model"].strip()
    api_base_url = str(config.get("api_base_url", "https://api.siliconflow.cn/v1")).rstrip("/")

    prompt_file = resolve_prompt_file(root, task_type)
    prompt = prompt_file.read_text(encoding="utf-8")

    out_dir = root / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()
    out_file = out_dir / f"{task_type}-{today}.md"

    url = f"{api_base_url}/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "你是严谨的自动化助手，输出中文，避免编造。"},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.6,
    }

    response = requests.post(url, headers=headers, json=payload, timeout=120)
    response.raise_for_status()
    data = response.json()

    content = data["choices"][0]["message"]["content"].strip()
    out_file.write_text(content + "\n", encoding="utf-8")
    print(f"Generated: {out_file}")


if __name__ == "__main__":
    main()
