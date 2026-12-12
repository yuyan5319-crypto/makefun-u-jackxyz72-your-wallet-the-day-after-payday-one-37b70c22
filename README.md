# Your Wallet the Day After Payday: One Honest Line

> Yesterday I held $2,140 like a landlord; today rent took $1,450, a Steam sale took $89, my cousin's wedding envelope took $100, and I'm guarding $6.37 like it's next month's rent.

One honest line from the wallet itself, the day after payday — naming the
exact rent, sale, and wedding envelope that emptied it.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set), after checking it is a single sentence of at
most 200 characters, then reads it back and re-validates it.
