from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).parent
# Existing content is trusted HTML. Escape text at the caller with html.escape.
env = Environment(
    loader=FileSystemLoader(ROOT / "templates"), undefined=StrictUndefined, keep_trailing_newline=True
)


def render(template: str, **context: object) -> str:
    return env.get_template(template + ".jinja").render(**context)


def asset(name: str) -> str:
    return (ROOT / "assets" / name).read_text()
