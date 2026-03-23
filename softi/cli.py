#!/usr/bin/env python3
"""softi CLI entry point."""

import click


@click.group()
@click.version_option(version="0.1.0", prog_name="softi")
def main() -> None:
    """softi - SDLC-Oriented Framework for Tool Integration."""
    pass


@main.command()
def setup() -> None:
    """Initialize softi in your project."""
    click.echo("softi setup - not implemented yet")


@main.command()
@click.argument("description")
def feature(description: str) -> None:
    """Start a feature workflow (W2)."""
    click.echo(f'softi feature "{description}" - not implemented yet')


@main.command()
@click.argument("description")
def fix(description: str) -> None:
    """Quick bug fix workflow (W1)."""
    click.echo(f'softi fix "{description}" - not implemented yet')


@main.command()
@click.argument("description")
def epic(description: str) -> None:
    """Full epic workflow with ADRs (W3)."""
    click.echo(f'softi epic "{description}" - not implemented yet')


@main.command()
def review() -> None:
    """Code review workflow (W5)."""
    click.echo("softi review - not implemented yet")


@main.command()
def test() -> None:
    """QA and testing workflow (W8)."""
    click.echo("softi test - not implemented yet")


@main.command()
def docs() -> None:
    """Documentation generation (W9)."""
    click.echo("softi docs - not implemented yet")


if __name__ == "__main__":
    main()
