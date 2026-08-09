from importlib.metadata import version

from strawbellon_cli.echo import echo
from strawbellon_cli.styling import style_text_centered

from .cli import cli

__version__ = version("strawbellon-cli")


def invoke(args: list[str] | None = None) -> None:  # pragma: no cover
    echo(style_text_centered("[✨️🍓🍈 strawberry + melon = strawbellon :3 🍈🍓✨️]"))
    echo()

    if args is None:
        cli()
    else:
        cli(args, standalone_mode=False)


__all__ = ["__version__", "invoke"]
