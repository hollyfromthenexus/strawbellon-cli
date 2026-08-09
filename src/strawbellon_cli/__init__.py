from importlib.metadata import version
from typing import Optional

from strawbellon_cli.echo import echo
from strawbellon_cli.styling import style_text_centered

from .cli import cli

__version__ = version("strawbellon-cli")


def invoke(args: Optional[list[str]] = None) -> None:  # pragma: no cover
    echo(style_text_centered("[✨️🍓🍈 strawberry + melon = strawbellon :3 🍈🍓✨️]"))
    echo()

    if args is None:
        cli()
    else:
        cli(args, standalone_mode=False)


__all__ = ["invoke", "__version__"]
