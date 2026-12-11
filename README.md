# Now I Live at 142—

A make.fun bounty entry: one line (128 characters) joking about the moment
a phone dies at 1% battery — bargaining with it for just the address,
then losing it mid-address.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the single joke line to `/output/entry.txt`
(falling back to `./output/entry.txt` if `/output` cannot be created).
