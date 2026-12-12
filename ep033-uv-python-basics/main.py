import requests
from rich import print

r = requests.get("https://pypi.org/pypi/uv/json", timeout=10)
info = r.json()["info"]
print(f"[bold green]{info['name']}[/] latest version: [bold]{info['version']}[/]")
