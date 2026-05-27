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

    if category:
        query += 'WHERE category = ?'
        params.append(category)
    
    query += 'ORDER BY date DESC LIMIT ?'
    params.append(limit)

    with get_conn() as conn:
        rows = conn.execute(query, params).fetchall()

    table = Table(show_header=True, header_style='bold_green')

    for col in ('ID', 'Date', 'Category', 'Amount', 'Note'):
        table.add_column(col)

    for r in rows:
        color = 'green' if r['amount'] >= 0 else 'red'
        table.add_row(
            str(r['id']), 
            r['date'], 
            r['category'],
            f'[{color}]{r["amount"]:+ .2f}[/{color}]',
            r['note'] or ''
        )
    
    console.print(table)

@app.command()
def report(
    month: str = typer.Option(None, '--month', '-m', help='YYYY-MM, default = current month') 
    ):
    init_db()
    if not month:
        month = date.today().strftime('%Y-%m')

    with get_conn() as conn:
        rows = conn.execute('''
            SELECT category,
                SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END) as income
                SUM(CASE WHEN amount < 0 THEN amount ELSE 0 END) as expense
            FROM transactions
            WHERE date LIKE ?
            GROUP BY category                          
        ''', (f'{month}%', )).fetchall()

    total_in = sum(r['income'] for r in rows)
    total_out = sum(r['expense'] for r in rows)
    net = total_in + total_out

    console.print(f'[bold]Report for {month}[/bold]')
    console.print(f'Income: [green]+{total_in: .2f}[/green]')
    console.print(f'Expense: [red]-{total_out: .2f}[/red]')

    net_color = 'green' if net >= 0 else 'red'
    console.print(f'Net : [{net_color}]{net: .2f}[/{net_color}]')

@app.command()
def delete(
    id: int = typer.Argument(..., help="Transaction ID to delete"),
    yes: bool = typer.Argument(False, '--yes', '--y', help='Skip Confirmation'),
):
    init_db()
    if not yes:
        confirm = typer.confirm(f"Delete transaction {id}?")
        if not confirm:
            typer.echo("Aborted.")
            raise typer.Exit()
    
    with get_conn() as conn:
        conn.execute('DELETE FROM transactions WHERE id = ?', (id,))
        typer.secho(f'Delete transaction {id}', fg=typer.colors.RED)



if __name__ == '__main__':
    app()

# python -m budget.main add 5000 salary --note "may salary"
# python -m budget.main add -- -450 food --note "Groceries"
# python -m budget.main add --note "Groceries" -- -450 food