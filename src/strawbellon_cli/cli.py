import click

from .commands import convert_videos, hello


@click.group()
@click.version_option(package_name="strawbellon-cli")
def cli() -> None:
    pass


cli.add_command(convert_videos)
cli.add_command(hello)
