import click

from .commands import hello


@click.group()
@click.version_option(package_name="strawbellon-cli")
def cli() -> None:
    pass


cli.add_command(hello)
