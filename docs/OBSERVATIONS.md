# Observations — net-capstone

1. A thin wrapper is enough. Importing each project's modules and calling their
   existing `main()` works, but only if each module's `main()` accepts argv
   or reads `sys.argv`. Had to shim `sys.argv` for dns/scan/latency.

2. Reuse beats duplication. The capstone doesn't reimplement DNS parsing,
   TCP scanning, or TLS inspection — it just routes to the existing code. That
   proves the portfolio is actually modular, not seven unrelated scripts.

3. The full stack in one place: DNS resolution, port probing, latency
   measurement, HTTP fetch, TLS inspection all behind a single CLI. `echo` and
   `chat` print pointers to their projects (they're interactive servers).

4. Works against real network (example.com TLS, google.com DNS) and against
   localhost (scanner against 127.0.0.1, http against the test server).
