# DNS Resolver

A simple command-line DNS resolver written in Python. Resolves domain names to
IP addresses, caches recent lookups in memory, and keeps a persistent history
of every query on disk.

## Project structure

```
dns-resolver/
├── main.py           # CLI entry point
├── resolver.py       # DNS resolution logic
├── cache.py          # In-memory TTL cache
├── history.txt       # Persistent query log
├── README.md
└── requirements.txt
```

## Setup

```bash
pip install -r requirements.txt
```

The resolver uses only the Python standard library, so the requirements file
is empty by default.

## Usage

```bash
python main.py
```

At the prompt:

- Type a domain name (e.g. `example.com`) to resolve it.
- Type `history` to print all past queries.
- Type `clear` to empty the in-memory cache.
- Type `quit` or `exit` to leave.

Cached results are reused for 5 minutes by default. Every lookup — cached or
network — is appended to `history.txt` with a timestamp.
