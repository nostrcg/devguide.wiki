![websocat: raw WebSocket from the shell](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Websocat.svg)

[websocat](https://github.com/vi/websocat) is `netcat` for WebSockets. Nostr relays speak JSON over WebSocket, so websocat lets you type NIP-01 messages at a relay by hand and see exactly what comes back. Use it to debug relays; use [nak](NAK) when you need to sign anything.

## 📦 Install

From the [README](https://github.com/vi/websocat):

```bash
# macOS / Linuxbrew
brew install websocat

# any OS with Rust
cargo install websocat

# Termux / FreeBSD
pkg install websocat
```

Or grab a binary from [releases](https://github.com/vi/websocat/releases) (latest v1.14.1, Dec 2025). The examples below were tested with websocat 1.9.0; the flags used have not changed since.

## How Nostr maps onto websocat

A relay is a WebSocket server. You send JSON arrays, one per line, and it answers with JSON arrays, one per line. The messages are defined in [NIP-01](https://github.com/nostr-protocol/nips/blob/master/01.md); the full list is in [Protocol basics](Protocol-Basics#-talking-to-a-relay).

Two flags matter:

| Flag | Why |
|---|---|
| `-n` (`--no-close`) | Don't close the socket when stdin ends. Without it, `echo … \| websocat` disconnects before the relay answers. |
| `-B 1000000` | Raise the 64 KB message buffer. Follow lists and long articles are bigger than that. |

Pair `-n` with `timeout` so the command ends after the relay replies.

## REQ: read events

```bash
# the 2 latest notes
echo '["REQ","x",{"kinds":[1],"limit":2}]' \
  | timeout 5 websocat -n wss://relay.primal.net
```

```text
["EVENT","x",{"content":"…","created_at":1792654865,"id":"…","kind":1,…}]
["EVENT","x",{…}]
["EOSE","x"]
```

Filter by author and kind (hex pubkey, not npub):

```bash
PK=32e1827635450ebb3c5a7d12c1f8e7b2b514439ac10a67eef3d9fd9c5c68e245
echo "[\"REQ\",\"p\",{\"kinds\":[0],\"authors\":[\"$PK\"]}]" \
  | timeout 5 websocat -n -B 1000000 wss://relay.primal.net \
  | jq -r 'select(.[0]=="EVENT") | .[2].content | fromjson | .name'
# jb55
```

## EVENT: publish (sign with nak)

websocat can't sign. Make the event with nak, wrap it in `["EVENT", …]`, and pipe it in. Test against a local relay (`nak serve`, port 10547):

```bash
nak event -c 'hello from websocat' </dev/null \
  | jq -c '["EVENT", .]' \
  | timeout 5 websocat -n ws://localhost:10547
# ["OK","54a51e6b…",true,""]
```

An `OK` with `false` carries a machine-readable reason; the prefixes are listed in [Protocol basics](Protocol-Basics#-talking-to-a-relay).

## CLOSE and COUNT

Send several messages, one per line:

```bash
printf '%s\n' '["REQ","sub1",{"kinds":[1],"limit":1}]' \
  '["CLOSE","sub1"]' \
  | timeout 5 websocat -n ws://localhost:10547

# NIP-45 count, if the relay supports it
# (check supported_nips in its NIP-11 document)
echo '["COUNT","c1",{"kinds":[1]}]' \
  | timeout 5 websocat -n ws://localhost:10547
# ["COUNT","c1",{"count":2}]
```

## Ping a relay

Interactive session that sends a WebSocket ping every 5 seconds and logs the round-trip time:

```bash
websocat -v --ping-interval 5 wss://relay.primal.net
# [INFO  websocat::ws_peer] Received a pong from websocket; RTT = 47.67ms
```

Type REQ lines into it; press Ctrl-C to quit.

## Loop over a list of relays

```bash
printf '%s\n' wss://relay.primal.net wss://relay.nostr.net \
  wss://offchain.pub wss://purplepag.es > relays.txt

PK=32e1827635450ebb3c5a7d12c1f8e7b2b514439ac10a67eef3d9fd9c5c68e245
while read -r relay; do
  name=$(echo "[\"REQ\",\"p\",{\"kinds\":[0],\"authors\":[\"$PK\"]}]" \
    | timeout 5 websocat -n -B 1000000 "$relay" 2>/dev/null \
    | jq -r 'select(.[0]=="EVENT") | .[2].content | fromjson | .name' \
    | head -1)
  echo "$relay: ${name:-(nothing)}"
done < relays.txt
```

Each relay gets its own `timeout`, so a dead one costs you 5 seconds and no more. If a relay answers `503 Service Unavailable`, see the note on [nak](NAK#%EF%B8%8F-gotchas).

> [!TIP]
> To send a header, write `-H='Name: value'` with an `=`. With a space, `-H` swallows the next argument, including the URL.

## 🧰 When to reach for something else

| Task | Tool |
|---|---|
| Sign, publish, decode, fetch by npub/nevent | [nak](NAK) |
| Click around in a browser | [Browser WebSocket client](Websocket-Test-Client) or [nak web](https://nak.nostr.com) |
| Multi-step recipes | [Snippets](Snippets) |

---

**← [nak](NAK)** &nbsp;·&nbsp; **Next: [Browser WebSocket client →](Websocket-Test-Client)**
