import shutil
import typer
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich import box

app = typer.Typer()
console = Console()

# --- File type mapping ---
EXTENSION_MAP = {
	"Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico", ".tiff"],
	"Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", "webm"],
	"Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma"],
	"Documents": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".md", ".csv"],
	"Archives": [".zip", ".tar", ".gz", ".bz2", ".rar", ".7z", ".x2"],
	"Code": [".py", ".js", ".ts", ".html", ".css", ".json", ".yaml", ".yml", ".sh", ".env"],
	"Fonts": [".ttf", ".otf", ".woff", ".woff2"],
	"Executables": [".exe", ".deb", ".rpm", ".AppImage", ".bin", ".dmg"],
}

def get_category(extension: str) -> str:
	"""Return the category folder name for a given file extension."""
	ext = extension.lower()
	for category, extensions in EXTENSION_MAP.items():
		if ext in extensions:
			return category
		return "Misc"


@app.command()
def organize(
	directory: Path = typer.Argument(
		default=".",
		help="Directory to organize. Defaults to current directory.",
	)
	dry_run: bool = typer.Option(
		True, "--dry-run/--no-dry-run", "-d/-D",
		help="Preview changes without moving anything (default: on).",
	),
):
	"""
	Organize files into subfolders by type (Images, Documents, etc.).
	Runs as a dry-run by default - pass --no-dry-run to apply chnages.
	"""
	directory = directory.resolve()
	
	if not directory.exists() or not directory.is_dir():
	

