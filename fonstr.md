![fonstr: a relay in one command](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-fonstr.svg)

[fonstr](https://github.com/nostrapps/fonstr) is a small dev/test relay: one `npx` command starts a Nostr relay plus a static web server. It is pure JavaScript, needs only Node.js 18+, and runs on Linux, macOS, Windows and Android (Termux). Events are kept in memory (1,000 max) and NIP-11 is served only at a non-standard path, so use it for local development and tests, not as a public or personal relay. For a full relay, see [Relay software](Relay-Implementations); for a relay on an Android phone, use Citrine.

| | |
|---|---|
| **Version** | npm `fonstr` 0.0.25 (May 2026) |
| **Engine** | [JavaScriptSolidServer](https://github.com/JavaScriptSolidServer/JavaScriptSolidServer) 0.0.186 with its Nostr relay enabled |
| **NIPs** | NIP-01. NIP-11 only at the non-standard `/relay/info` path (see below). |
| **Status** | 🟢 0.0.25, May 2026 |

🟢 active (commit or release in the last ~6 months) · 🟡 quiet (6–12 months) · 🔴 archived, dead or unmaintained · checked Oct 2026

## 🚀 Run it

```bash
# relay at ws://localhost:4444/relay,
# web root at http://localhost:4444
npx fonstr

# different port (positional argument)
npx fonstr 8080
```

Environment variables work too:

```bash
PORT=4457 DATA_ROOT=./data2 npx fonstr
```

It listens on all interfaces (`0.0.0.0`), not only localhost. Firewall the port if you are on a shared network.

What goes where:

- **Events** are held in memory, capped at 1,000 (`--nostr-max-events` in `npx fonstr --help`). Restarting the relay loses them.
- **Files**: on first run it creates `./fonstr-data/` with a default `index.html`. Your landing page and static files go there, and they stay on disk.

> [!WARNING]
> In 0.0.25 the README's `--port 8080` form fails with `error: option '-p, --port <number>' argument missing` (and `--root ./data` with `error: option '-r, --root <path>' argument missing`). The wrapper passes flags through to the server but drops their values. Use the positional port and `PORT` / `DATA_ROOT` instead.

## 🧪 Check it works

Tested Oct 2026 with fonstr 0.0.25 and nak v0.21.2:

```bash
# NIP-11 relay info (non-standard path)
curl -s http://localhost:4444/relay/info

# publish a note and read it back
nak event -c "hello fonstr" ws://localhost:4444/relay
nak req -k 1 -l 5 ws://localhost:4444/relay
```

> [!WARNING]
> **fonstr is not NIP-11 compliant.** NIP-11 serves the info document at the relay URL itself when the request has `Accept: application/nostr+json`. fonstr 0.0.25 answers that request with **404**. Only `GET /relay/info` returns the document. So `nak relay`, monitors such as nostr.watch, and clients will not see its name or supported NIPs. A [reverse proxy](Reverse-Proxy) `Accept` matcher does not fix this, because the relay itself has no handler at `/relay`.

## 🧰 Options

`npx fonstr --help` prints the underlying JavaScriptSolidServer `start` options. fonstr always adds `--nostr --single-user --no-idp`. Flags without a value pass straight through, but fonstr's own flags still apply: in our test, `npx fonstr 4444 --multiuser` started fine and still ran in single-user mode.

The other JavaScriptSolidServer options are listed in `npx fonstr --help`; they are not covered here. For TLS, put a [reverse proxy](Reverse-Proxy) in front of `localhost:4444`.

> [!TIP]
> Stop it with Ctrl+C. If you started it in the background, `npx` runs the server as a child `node … jss.js start` process. Killing only the `npx` process leaves that child running, so stop both.

## 📚 Links

- Repo: [nostrapps/fonstr](https://github.com/nostrapps/fonstr) · site: [fonstr.com](https://fonstr.com/)
- Run it on a phone: [Termux guide on dev.to](https://dev.to/melvincarvalho/run-a-nostr-relay-on-your-phone-with-termux-and-fonstr-4cmg)
- Other relays: [Relay software](Relay-Implementations)

---

**← [Snippets](Snippets)** &nbsp;·&nbsp; **Next: [RSS bridges →](RSS)**
