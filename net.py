#!/usr/bin/env python3
"""
net-capstone - one CLI for the entire networking portfolio
"""
import argparse
import os
import sys

# add all project dirs to path
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for d in ["tcp-echo", "tcp-chat", "dns-lookup", "port-scanner", "latency-analyzer", "http-tool", "tls-inspector"]:
    p = os.path.join(BASE, d)
    if p not in sys.path:
        sys.path.insert(0, p)


def cmd_dns(args):
    import sys
    import os
    BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.join(BASE, "dns-lookup"))
    import resolver
    old = sys.argv
    sys.argv = ["resolver", args.target]
    try:
        resolver.main()
    finally:
        sys.argv = old


def cmd_scan(args):
    import sys, os
    BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.join(BASE, "port-scanner"))
    import scanner
    argv = [args.host, "--ports", args.ports, "--threads", str(args.threads),
            "--timeout", str(args.timeout)] + (["--banners"] if args.banners else [])
    old = sys.argv; sys.argv = ["scanner"] + argv
    try:
        scanner.main()
    finally:
        sys.argv = old


def cmd_latency(args):
    import sys, os
    BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.join(BASE, "latency-analyzer"))
    import analyzer
    old = sys.argv
    if args.compare:
        sys.argv = ["analyzer", "compare", str(args.udp_port), "--tcp-port", str(args.tcp_port), "--count", str(args.count)]
    elif args.proto == "tcp":
        sys.argv = ["analyzer", "tcp", str(args.port), "--count", str(args.count)]
    else:
        sys.argv = ["analyzer", "udp", str(args.port), "--count", str(args.count), "--burst"]
    try:
        analyzer.main()
    finally:
        sys.argv = old


def cmd_http(args):
    import sys, os
    BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.join(BASE, "http-tool"))
    from http_tool import http_get, http_head, http_get_https
    if args.proto == "https":
        url, code, hdrs, body = http_get_https(args.url, timeout=args.timeout)
        print(f"HTTPS GET {args.url} -> {code}")
    elif args.proto == "head":
        url, code, hdrs, body = http_head(args.url, timeout=args.timeout)
        print(f"HTTP HEAD {args.url} -> {code}")
    else:
        url, code, hdrs, body = http_get(args.url, timeout=args.timeout)
        print(f"HTTP GET {args.url} -> {code}")
    for k,v in hdrs.items():
        print(f"  {k}: {v}")
    if isinstance(body, bytes):
        body = body.decode(errors="replace")
    print(body[:500])


def cmd_tls(args):
    import sys, os
    BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.join(BASE, "tls-inspector"))
    from tls_inspector import inspect_tls, format_cert
    data = inspect_tls(args.host, args.port, timeout=args.timeout)
    print(f"TLS inspect: {data['host']}:{data['port']}")
    print(f"Protocol: {data['proto']}")
    print(f"Cipher:   {data['cipher'][0]} (bits {data['cipher'][2]})")
    print(format_cert(data['cert'], verified=data['verified']))


def cmd_echo(args):
    print("tcp-echo: see C:\\Users\\dhans\\Desktop\\github\\tcp-echo\\server.py and client.py")
    print("Usage: run server.py in one terminal, client.py in another.")


def cmd_chat(args):
    print("tcp-chat: see C:\\Users\\dhans\\Desktop\\github\\tcp-chat\\server.py and client.py")
    print("Usage: run server.py, then multiple clients.py to chat.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="net",
        description="net-capstone - unified CLI for the networking portfolio")
    sub = parser.add_subparsers(dest="cmd", required=True)
    
    p_dns = sub.add_parser("dns", help="resolve domain / reverse IP / compare DNS servers")
    p_dns.add_argument("target")
    p_dns.set_defaults(func=cmd_dns)
    
    p_scan = sub.add_parser("scan", help="TCP port scanner")
    p_scan.add_argument("host")
    p_scan.add_argument("--ports", default="1-1024")
    p_scan.add_argument("--threads", type=int, default=50)
    p_scan.add_argument("--timeout", type=float, default=1.0)
    p_scan.add_argument("--banners", action="store_true")
    p_scan.set_defaults(func=cmd_scan)
    
    p_lat = sub.add_parser("latency", help="UDP vs TCP latency/loss/reorder")
    p_lat.add_argument("proto", choices=["udp", "tcp"])
    p_lat.add_argument("port", type=int)
    p_lat.add_argument("--count", type=int, default=100)
    p_lat.add_argument("--compare", action="store_true")
    p_lat.add_argument("--udp-port", type=int, default=9000)
    p_lat.add_argument("--tcp-port", type=int, default=9001)
    p_lat.set_defaults(func=cmd_latency)
    
    p_http = sub.add_parser("http", help="HTTP GET/HEAD/HTTPS")
    p_http.add_argument("proto", choices=["get", "head", "https"])
    p_http.add_argument("url")
    p_http.add_argument("--timeout", type=float, default=5.0)
    p_http.set_defaults(func=cmd_http)
    
    p_tls = sub.add_parser("tls", help="inspect TLS handshake and cert")
    p_tls.add_argument("host")
    p_tls.add_argument("--port", type=int, default=443)
    p_tls.add_argument("--timeout", type=float, default=5.0)
    p_tls.set_defaults(func=cmd_tls)
    
    p_echo = sub.add_parser("echo", help="tcp-echo info")
    p_echo.set_defaults(func=cmd_echo)
    
    p_chat = sub.add_parser("chat", help="tcp-chat info")
    p_chat.set_defaults(func=cmd_chat)
    
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())