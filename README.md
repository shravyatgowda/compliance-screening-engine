# Vendor Compliance Screening Engine
Python screens entities against a mock Node.js vendor API, with deduplication, retries and an audit table.

## Run
    docker compose up
Without Docker (uses SQLite): `node src/vendor/server.js`, then `python src/engine/screen.py`.

## Folders
`src/` code, `data/` synthetic input, `output/` results, `tests/`.

## Limits
One mock vendor, not a real sanctions check. Retries are in-memory, not a durable queue.
