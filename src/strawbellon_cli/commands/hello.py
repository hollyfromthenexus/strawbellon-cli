import click


@click.command()
@click.argument("name")
def hello(name: str) -> None:
    click.echo(f"Hello, {name}!")
