![fonstr: a relay in one command](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-fonstr.svg)

[fonstr](https://github.com/nostrapps/fonstr) is a small dev/test relay: one `npx` command starts a Nostr relay plus a static web server. It's pure JavaScript, needs only Node.js 18+, and runs on Linux, macOS, Windows and Android (Termux). Events are kept in memory (1,000 by default), so use it for local development, tests and experiments, not as a durable public relay. For a full relay, see [Relay software](Relay-Implementations). For a relay on an Android phone, Citrine is the better fit.

| | |
|---|---|
| **Version** | npm `fonstr` 0.0.26 (Oct 2026) |
| **Engine** | [JavaScriptSolidServer](https://github.com/JavaScriptSolidServer/JavaScriptSolidServer) 0.0.224+, with its Nostr relay enabled |
| **NIPs** | NIP-01, NIP-11 (at the relay URL, and at `/relay/info`) |
| **Status** | 🟢 0.0.26, Oct 2026 |

🟢 active (commit or release in the last ~6 months) · 🟡 quiet (6–12 months) · 🔴 archived, dead or unmaintained · checked Oct 2026

## 🚀 Run it

```bash
# relay at ws://localhost:4444/relay,
# web root at http://localhost:4444
npx fonstr

# a different port and data directory
npx fonstr --port 8080 --root ./data
```

The bare form `npx fonstr 8080` and the variables `PORT` and `DATA_ROOT` work too.

It listens on `127.0.0.1` only. To reach it from other devices, such as a phone relay used from a laptop, add `--host 0.0.0.0`, and firewall the port on shared networks.

What goes where:

- **Events** are held in memory, 1,000 by default (`--nostr-max-events 5000` raises it). Restarting the relay loses them.
- **Files:** on first run it creates `./fonstr-data/` with a default `index.html`. Your landing page and static files go there, and they stay on disk.

## 🧪 Check it works

Tested Oct 2026 with fonstr 0.0.26 and nak v0.21.2:

```bash
# NIP-11 relay info
nak relay ws://localhost:4444/relay

# publish a note and read it back
nak event -c "hello fonstr" ws://localhost:4444/relay
nak req -k 1 -l 5 ws://localhost:4444/relay
```

## 🧰 Options

fonstr handles `--port`, `--root` and `--host`, and passes every other option, with its value, to JavaScriptSolidServer. `npx fonstr --help` lists them all. The useful ones:

```bash
# listen on all interfaces
npx fonstr --host 0.0.0.0

# TLS without a proxy (wss://)
npx fonstr 443 --host 0.0.0.0 --ssl-key privkey.pem --ssl-cert fullchain.pem

# keep more events in memory
npx fonstr --nostr-max-events 5000

# multi-user mode instead of the default single-user pod
npx fonstr --multi-user
```

For a public relay, a [reverse proxy](Reverse-Proxy) in front of `localhost:4444` is usually simpler than `--ssl-key`.

> [!TIP]
> Stop it with Ctrl+C. If you started it in the background, killing the `npx` process leaves the server running, because npx doesn't pass the signal on. Stop the `node … jss.js start` process too, or run `node node_modules/fonstr/index.js` after `npm i fonstr`, which does forward it.

## 📚 Links

- Repo: [nostrapps/fonstr](https://github.com/nostrapps/fonstr) · site: [fonstr.com](https://fonstr.com/)
- Run it on a phone: [Termux guide on dev.to](https://dev.to/melvincarvalho/run-a-nostr-relay-on-your-phone-with-termux-and-fonstr-4cmg)
- Other relays: [Relay software](Relay-Implementations)

---

**← [Snippets](Snippets)** &nbsp;·&nbsp; **Next: [RSS bridges →](RSS)**
