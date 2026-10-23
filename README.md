# net-capstone — unified CLI for the networking portfolio

One tool to rule them all. Instead of running 7 separate projects, `net` pulls
them together behind subcommands. It reuses the existing code from every
project — proof that the whole stack actually connects.

## The Portfolio

| Project | What it taught | In the capstone |
|---|---|---|
| `tcp-echo` | Sockets, bind/listen/accept | `net echo` (info) |
| `tcp-chat` | Threads, locks, broadcast | `net chat` (info) |
| `dns-lookup` | DNS, UDP, wire format | `net dns` |
| `port-scanner` | TCP handshake probing, concurrency | `net scan` |
| `latency-analyzer` | UDP vs TCP, loss/reorder/jitter | `net latency` |
| `http-tool` | HTTP over TCP, parsing | `net http` |
| `tls-inspector` | TLS handshake, certificates | `net tls` |

## Usage

```powershell
cd net-capstone

# DNS
python net.py dns google.com

# Port scan
python net.py scan 127.0.0.1 --ports 1-100

# Latency (needs servers running, see latency-analyzer)
python net.py latency udp 9000 --count 50
python net.py latency compare 9000 --tcp-port 9001 --count 50

# HTTP
python net.py http get http://httpbin.org/get
python net.py http head http://httpbin.org/get
python net.py http https https://httpbin.org/get

# TLS inspection
python net.py tls example.com
python net.py tls expired.badssl.com

# Originals
python net.py echo
python net.py chat
```

## How it works

`net.py` adds each project's directory to `sys.path` and calls their existing
functions/CLI entry points. Where a project's `main()` expects `sys.argv`, the
capstone shims it. No code was duplicated from the other projects — they're
imported and reused as-is.

## Project Structure

```
net-capstone/
├── net.py           # unified CLI
├── docs/
│   └── OBSERVATIONS.md
├── .gitignore
├── LICENSE
└── README.md
```

## Testing

The capstone is a thin integration layer; its value is that it actually runs
the real projects together. Smoke tested against live DNS, real TLS
handshakes, local port scans, and the http-tool test server.

## License

MIT — see [LICENSE](LICENSE).
