import typer
from rich.console import Console 
from rich.table import Table
from datetime import date
from .db import get_conn, init_db


app = typer.Typer()
console = Console()

@app.command()
def hello(name: str = 'World'):
    typer.echo(f"Hello {name}")
    

@app.command()
def add(amount: float=typer.Argument(..., help='Amount(negative = expense)'),
        category: str=typer.Argument(..., help='Category e.g food, salary'),
        note: str=typer.Option('','--note', '-n', help='Optional note')
    ):
    init_db()
    today = date.today().isoformat()
    with get_conn() as conn:
        conn.execute(
            'INSERT INTO transactions(amount, category, note, date) '
            'VALUES (?, ?, ?, ?)',
            (amount, category, note, today),
        )
    sign = '+' if amount >= 0 else ''
    typer.secho(f"Added {sign}{amount}[{category}]", fg=typer.colors.GREEN)


@app.command(name="list")
def list_transactions(
    category: str = typer.Option(None, '--category', '-c'),
    limit: int = typer.Option(20, '--limit', '-l'),
    ):

    init_db()
    query = 'SELECT * FROM transactions'
    params = []

if __name__ == '__main__':
    app()

# python -m budget.main add 5000 salary --note "may salary"
# python -m budget.main add -- -450 food --note "Groceries"
# python -m budget.main add --note "Groceries" -- -450 food