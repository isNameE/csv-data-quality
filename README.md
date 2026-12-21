# csv-data-quality

Inspect CSV rows for data-quality errors.

## Run

```sh
python3 check_csv.py fixture.csv
```

## Verify

```sh
python3 -B -m unittest discover -v
```

The bundled fixture intentionally contains bad rows. Expect validation findings when checking it.

AI assistance was used in preparing this repository.
