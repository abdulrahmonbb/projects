import typer
from rich.console import Console
from rich import print as rprint

from fman.commands.scan import scan # import the function directly

app = typer.Typer(
	name="fman",
	help="📦 fman -- your terminal file manager, Scan, organize, dedupe, and clean.",
	add_completion=False
)

console = Console()


def version_callback(value: bool):
	if value:
		rprint("[bold cyan]fman[/bold cyan] version[green]0.1.0[/green]")
		raise typer.Exit()

@app.callback()
def main(
	version: bool = typer.Option(
		None,
		"--version",
		"-v",
		help="Show version and exit.",
		callback=version_callback,
		is_eager=True,
	)
):
	"""fman - file manager for the terminal."""
	pass

app.command("scan")(scan) # register the scan function as a command

if __name__ == "__main__":
	app()	

