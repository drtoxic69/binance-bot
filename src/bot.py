#!/usr/bin/env python

import click

from advanced import (
    place_buy_grid,
    place_oco_order,
    place_stop_limit_order,
    start_twap_order,
)
from client import logger
from limit_orders import place_limit_order
from market_orders import place_market_order


@click.group()
def cli():
    """
    A CLI-based trading bot for Binance USDT-M Futures.

    Use 'python src/bot.py [COMMAND] --help' for details on a specific command.
    """
    logger.info("CLI command initiated.")


@cli.command()
@click.argument("symbol")
@click.argument("side")
@click.argument("quantity")
def market(symbol, side, quantity):
    """
    Place a MARKET order.

    SYMBOL: e.g., BTCUSDT
    SIDE: BUY or SELL
    QUANTITY: e.g., 0.01
    """
    place_market_order(symbol, side, quantity)


@cli.command()
@click.argument("symbol")
@click.argument("side")
@click.argument("quantity")
@click.argument("price")
def limit(symbol, side, quantity, price):
    """
    Place a LIMIT order.

    PRICE: The price to set the limit order at.
    """
    place_limit_order(symbol, side, quantity, price)


@cli.command(name="stop-limit")
@click.argument("symbol")
@click.argument("side")
@click.argument("quantity")
@click.argument("stop_price")
@click.argument("price")
def stop_limit(symbol, side, quantity, stop_price, price):
    """
    Place a STOP-LIMIT order.

    STOP_PRICE: The price at which the limit order is triggered.
    PRICE: The price of the limit order once triggered.
    """
    place_stop_limit_order(symbol, side, quantity, stop_price, price)


@cli.command()
@click.argument("symbol")
@click.argument("side")
@click.argument("quantity")
@click.argument("price")
@click.argument("stop_price")
def oco(symbol, side, quantity, price, stop_price):
    """
    Place an OCO (One-Cancels-the-Other) order.

    PRICE: The Take-Profit limit price.
    STOP_PRICE: The Stop-Loss trigger price.
    """
    place_oco_order(symbol, side, quantity, price, stop_price)


@cli.command()
@click.argument("symbol")
@click.argument("side")
@click.argument("total_quantity")
@click.argument("duration_minutes")
def twap(symbol, side, total_quantity, duration_minutes):
    """
    Execute a TWAP (Time-Weighted Average Price) order.

    This will run in the background.
    """
    start_twap_order(symbol, side, total_quantity, duration_minutes)


@cli.command(name="grid-buy")
@click.argument("symbol")
@click.argument("lower_bound")
@click.argument("upper_bound")
@click.argument("num_grids")
@click.argument("quantity_per_grid")
def grid_buy(symbol, lower_bound, upper_bound, num_grids, quantity_per_grid):
    """
    Place a grid of LIMIT-BUY orders.

    LOWER_BOUND: The lowest price in the grid.
    UPPER_BOUND: The highest price in the grid.
    NUM_GRIDS: How many orders to place.
    QUANTITY_PER_GRID: The amount for each order.
    """
    place_buy_grid(symbol, lower_bound, upper_bound, num_grids, quantity_per_grid)


if __name__ == "__main__":
    cli()
