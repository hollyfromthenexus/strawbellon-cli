import shutil
from typing import Any

import click

progress_bar_fmt = click.style(
    "{l_bar}{bar}| {n:.2f}/{total_fmt} [{elapsed}<{remaining}]",
    fg="blue",
    bg="black",
)


def style_text_normal(text: Any) -> str:  # noqa: ANN401
    return click.style(text, fg="bright_white")


def style_text_centered(text: str) -> str:
    return text.center(shutil.get_terminal_size((80, 20)).columns - 10)


def style_text_subtle(text: Any) -> str:  # noqa: ANN401
    return click.style(text, fg="white")


def style_text_highlight(text: Any) -> str:  # noqa: ANN401
    return click.style(text, fg="bright_magenta", bold=True)


def style_text_success(text: Any) -> str:  # noqa: ANN401
    return click.style(text, fg="bright_green")


def style_text_warning(text: Any) -> str:  # noqa: ANN401
    return click.style(text, fg="bright_yellow")


def style_text_error(text: Any) -> str:  # noqa: ANN401
    return click.style(text, fg="bright_red")
