
from pathlib import Path

PROMPT_DIR = Path("prompts")


def load_prompt(filename: str, **kwargs) -> str:
    template = (PROMPT_DIR / f"{filename}.txt").read_text(
        encoding="utf-8"
    )

    return template.format(**kwargs)