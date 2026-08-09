import subprocess

from click.testing import CliRunner

from strawbellon_cli.cli import cli


def test_cli_runs_without_error() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0


def test_cli_via_subprocess() -> None:
    result = subprocess.run(
        ["strawbellon", "--help"], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0
    assert "strawberry + melon = strawbellon :3" in result.stdout
