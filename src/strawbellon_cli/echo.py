import click

from strawbellon_cli.styling import (
    style_text_error,
    style_text_highlight,
    style_text_normal,
    style_text_subtle,
    style_text_success,
    style_text_warning,
)


def echo(text: object = "") -> None:
    click.echo(style_text_normal(text))


def echo_subtle(text: object) -> None:
    click.echo(style_text_subtle(text))


def echo_stepline(text: object) -> None:
    click.echo(style_text_subtle(f"- {text}"))


def echo_note(text: object) -> None:
    click.echo(style_text_highlight(text))


def echo_success(text: object) -> None:
    click.echo(style_text_success(text))


def echo_warning(text: object) -> None:
    click.echo(style_text_warning(text))


def echo_error(text: object) -> None:
    click.echo(style_text_error(text), err=True)
