import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

# Load environment variables from .env file
load_dotenv()

console = Console()


def get_openai_api_key() -> str:
    """
    Fetches the OpenAI API key from environment variables.
    Raises an error if not found.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "Missing OpenAI API key. Please set OPENAI_API_KEY in your .env file."
        )
    return api_key


def get_serper_api_key() -> str:
    """
    Fetches the Serper.dev API key from environment variables.
    Raises an error if not found.
    """
    api_key = os.getenv("SERPER_API_KEY")
    if not api_key:
        raise ValueError(
            "Missing Serper API key. Please set SERPER_API_KEY in your .env file."
        )
    return api_key


def pretty_print_result(result):
    """
    Nicely prints CrewAI task or agent results to the terminal
    using rich formatting.
    """
    if not result:
        console.print("[bold red]No result to display.[/bold red]")
        return

    title = Text("CrewAI Output", style="bold cyan")
    if isinstance(result, dict):
        text = "\n".join(f"[bold]{k}:[/bold] {v}" for k, v in result.items())
    else:
        text = str(result)

    console.print(Panel(text, title=title, expand=False, border_style="green"))
