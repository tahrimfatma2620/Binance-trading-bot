import typer
from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from bot.validators import validate_inputs
from bot.orders import place_order
from bot.logging_config import setup_logger

app = typer.Typer()
console = Console()
logger = setup_logger("cli")


@app.command()
def order(
    symbol: str = typer.Option(..., "--symbol", help="Trading pair e.g. BTCUSDT"),
    side: str = typer.Option(..., "--side", help="BUY or SELL"),
    order_type: str = typer.Option(..., "--type", help="MARKET, LIMIT, or STOP"),
    quantity: float = typer.Option(..., "--quantity", help="Order quantity"),
    price: Optional[float] = typer.Option(None, "--price", help="Price for LIMIT/STOP"),
):
    # Validate
    try:
        validate_inputs(symbol, side, order_type, quantity, price, stop_price)
    except ValueError as e:
        console.print(Panel(f"[red]Validation Error:[/red] {e}", title="❌ Error"))
        raise typer.Exit(1)

    # Print request summary
    console.print(Panel(
        f"Symbol: [cyan]{symbol.upper()}[/cyan]\n"
        f"Side: [yellow]{side.upper()}[/yellow]\n"
        f"Type: [magenta]{order_type.upper()}[/magenta]\n"
        f"Quantity: {quantity}"
        + (f"\nPrice: {price}" if price else "")
        + (f"\nStop Price: {stop_price}" if stop_price else ""),
        title="📋 Order Request Summary"
    ))

    # Place order
    try:
        resp = place_order(symbol, side, order_type, quantity, price, stop_price)
    except Exception as e:
        console.print(Panel(f"[red]{e}[/red]", title="❌ Order Failed"))
        logger.error(f"Order failed | {e}")
        raise typer.Exit(1)

    # Print response table
    table = Table(title="Order Response", style="green", show_lines=True)
    table.add_column("Field", style="bold")
    table.add_column("Value")

    fields = ["orderId", "symbol", "status", "side", "type",
              "origQty", "executedQty", "avgPrice", "price"]
    for field in fields:
        table.add_row(field, str(resp.get(field, "N/A")))

    console.print(table)
    console.print(Panel(
        "[bold green]✓ Order placed successfully![/bold green]",
        title="✅ Success"
    ))


if __name__ == "__main__":
    app()