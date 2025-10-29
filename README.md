
# Binance Futures Order Bot

This is a CLI-based trading bot for the Binance USDT-M Futures market, built for a technical assignment.

It is built with Python, `click`, and `python-binance`. The project is designed to be scalable, robust, and testable, featuring a "Dummy Client" mode that allows for full application testing without requiring live API keys.

## Key Features

  * **Core Orders**: Market and Limit orders.
  * **Advanced Orders**: Stop-Limit, OCO, TWAP, and Grid strategies.
  * **Structured Logging**: All actions and errors are logged to `bot.log`.
  * **Robust Validation**: Inputs are validated before any API call is made.
  * **Dummy Client:** The bot runs in a "mock" mode by default, logging all intended actions without executing real trades.

## Setup

This project uses `uv` for environment and package management.

1.  **Clone the Repository:**

    ```bash
    git clone https://github.com/drtoxic69/binance-bot.git
    cd binance-bot
    ```

2.  **Create Virtual Environment:**

    ```bash
    uv venv
    ```

3.  **Activate Environment:**

    ```bash
    # On macOS/Linux
    source .venv/bin/activate

    # On Windows (PowerShell)
    .venv\Scripts\Activate.ps1
    ```

4.  **Install Dependencies:**
    This command installs the project in editable mode, along with all dependencies from `pyproject.toml`.

    ```bash
    uv sync 
    # or ..
    uv pip install -e .
    ```

## Configuration

The bot uses a `.env` file to manage API keys.

### 1. Dummy Mode (Default)

**No action needed.** If you do not have a `.env` file or the keys are blank, the bot will automatically initialize in "Dummy Mode." It will log all intended actions to `bot.log` but will not connect to Binance.

### 2. Testnet Mode (Recommended for Final Testing)

1.  Create a free **Binance Futures Testnet** account.
2.  Generate Testnet API keys.
3.  Create a file named `.env` in the project root.
4.  Add your keys to it:
    ```
    BINANCE_API_KEY="your_testnet_key_here"
    BINANCE_API_SECRET="your_testnet_secret_here"
    ```
5.  The bot will automatically detect these keys and connect to the real Testnet.

## Usage

All commands are run from the main `src/bot.py` entry point.

**Get help and see all commands:**

```bash
uv run python src/bot.py --help
```

-----

### Core Orders

**Place a MARKET order**

```bash
uv run python src/bot.py market BTCUSDT BUY 0.001
```

**Place a LIMIT order**

```bash
uv run python src/bot.py limit BTCUSDT SELL 0.001 30000
```

-----

### Advanced Orders

**Place a STOP-LIMIT order**

```bash
# Usage: python src/bot.py stop-limit SYMBOL SIDE QTY STOP_PRICE LIMIT_PRICE
uv run python src/bot.py stop-limit BTCUSDT SELL 0.001 29800 29790
```

**Place an OCO (One-Cancels-the-Other) order**

```bash
# Usage: python src/bot.py oco SYMBOL SIDE QTY TAKE_PROFIT_PRICE STOP_LOSS_PRICE
uv run python src/bot.py oco BTCUSDT BUY 0.001 31000 29000
```

**Execute a TWAP (Time-Weighted Average Price) order**
This command runs in the background.

```bash
# Usage: python src/bot.py twap SYMBOL SIDE TOTAL_QTY DURATION_MINUTES
uv run python src/bot.py twap BTCUSDT BUY 0.01 10
```

**Place a 'buy' grid**

```bash
# Usage: python src/bot.py grid-buy SYMBOL LOWER_BOUND UPPER_BOUND NUM_GRIDS QTY_PER_GRID
uv runpython src/bot.py grid-buy BTCUSDT 28000 29000 5 0.001
```
