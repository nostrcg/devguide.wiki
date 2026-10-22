![Copy-paste recipes](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Snippets.svg)

Multi-step shell recipes for everyday Nostr chores: pipelines that combine [nak](NAK), [websocat](Websocat), `curl` and `jq`. They are for developers who already have nak installed; single commands live on the [nak](NAK) page. Each recipe was run in October 2026 with nak v0.21.2. Write examples point at a local test relay (`nak serve` → `ws://localhost:10547`).

**Jump to:** [jq](#pull-content-out-of-a-stream) · [Profile](#get-a-profile-from-an-indexer) · [Relay list](#-publish-your-relay-list-kind-10002) · [Firehose](#sample-the-firehose) · [Many relays](#send-one-note-to-a-list-of-relays) · [NIP-11](#compare-relays-nip-11) · [NIP-05](#nip-05-lookup-with-curl)

Start with a throwaway key; every nak command that signs reads it:

```bash
export NOSTR_SECRET_KEY=$(nak key generate)
```

## Pull content out of a stream

```bash
# from nak (one event per line)
nak req -k 1 -l 5 wss://relay.primal.net | jq -r .content

# from websocat (raw relay messages)
echo '["REQ","x",{"kinds":[1],"limit":5}]' \
  | timeout 5 websocat -n wss://relay.primal.net \
  | jq -r 'select(.[0]=="EVENT") | .[2].content'
```

## Get a profile from an indexer

`wss://purplepag.es` serves profiles, follow lists, relay lists (10002, 10050) and other replaceable lists. It's an indexer, not a place to read notes. The profile is JSON inside `content`, so parse it twice:

```bash
PK=32e1827635450ebb3c5a7d12c1f8e7b2b514439ac10a67eef3d9fd9c5c68e245
nak req -k 0 -a $PK wss://purplepag.es \
  | jq -r .content | jq '{name, nip05}'
```

`nak fetch` asks several relays and prints every old version they still hold. Keep the newest:

```bash
nak fetch -k 0 npub1xtscya34g58tk0z605fvr788k263gsu6cy9x0mhnm87echrgufzsevkk5s \
  | jq -s 'max_by(.created_at) | .content | fromjson | .name'
# "jb55"
```

## 🔌 Publish your relay list (kind 10002)

A kind 10002 event ([NIP-65](https://github.com/nostr-protocol/nips/blob/master/65.md)) lists the relays you write to and read from. `r` tags with no marker mean both. Try it on the local relay first:

```bash
nak event -k 10002 \
  -t r=wss://relay.primal.net \
  -t 'r=wss://relay.nostr.net;write' \
  -t 'r=wss://nos.lol;read' \
  ws://localhost:10547
```

Read it back with its markers:

```bash
ME=$(echo "$NOSTR_SECRET_KEY" | nak key public)
nak req -k 10002 -a $ME ws://localhost:10547 \
  | jq -r '.tags[] | select(.[0]=="r")
      | "\(.[1]) \(.[2] // "read+write")"'
# wss://relay.primal.net read+write
# wss://relay.nostr.net write
# wss://nos.lol read
```

The same jq works on anyone's list: swap in their hex pubkey and `wss://purplepag.es`.

> [!CAUTION]
> Kind 10002 is replaceable: publishing one **replaces your existing relay list** everywhere it lands. Mentions and DMs to you are routed by it, so a wrong list makes you unreachable. Fetch your current list first, edit it, then publish **once** to your own relays plus an indexer:
>
> ```bash
> nak req -k 10002 -a <your-hex-pubkey> wss://purplepag.es
> ```
>
> ```bash
> # with your real key; replace every <…> first
> nak event -k 10002 \
>   -t r=<your-relay> \
>   -t 'r=<your-inbox-relay>;read' \
>   <your-relay> wss://purplepag.es
> ```

## Sample the firehose

```bash
# 30 seconds of new notes, then stop
timeout 30 nak req -k 1 -l 0 --stream wss://relay.primal.net \
  > sample.jsonl
wc -l < sample.jsonl

# busiest authors in the sample
jq -r .pubkey sample.jsonl | sort | uniq -c | sort -rn | head

# or watch the first 10 live
nak req -k 1 -l 0 --stream wss://relay.primal.net | head -n 10 \
  | jq -r '"\(.pubkey[0:8])  \(.content | gsub("\n"; " ") | .[0:80])"'
```

`-l 0` skips stored events; `--stream` keeps the subscription open. Always bound it with `timeout` or `head`.

## Send one note to a list of relays

One signed event, every relay in the file:

```bash
printf '%s\n' ws://localhost:10547 ws://localhost:10548 > relays.txt
nak event -c 'hello' $(cat relays.txt)
# publishing to ws://localhost:10547... success.
# publishing to ws://localhost:10548... success.
```

In a `while read` loop, add `</dev/null` to each nak call (see [nak → Gotchas](NAK#%EF%B8%8F-gotchas)):

```bash
while read -r relay; do
  nak event -c 'hi' "$relay" </dev/null
done < relays.txt
```

## Compare relays (NIP-11)

A relay serves its NIP-11 info document over HTTPS when asked for `application/nostr+json`:

```bash
for r in relay.primal.net relay.nostr.net offchain.pub; do
  curl -s -m 10 -H 'Accept: application/nostr+json' "https://$r" \
    | jq -c '{name, software, supported_nips}'
done
```

Check `supported_nips` before you rely on a feature, e.g. `45` for counts.

## NIP-05 lookup with curl

`name@domain` lives at `https://domain/.well-known/nostr.json?name=name`:

```bash
curl -s 'https://damus.io/.well-known/nostr.json?name=jb55' \
  | jq -r '.names.jb55'
# 32e1827635450ebb3c5a7d12c1f8e7b2b514439ac10a67eef3d9fd9c5c68e245
```

`_@domain` is shown as just `domain`; look it up with `name=_`. `nak decode jb55@damus.io` does the same and adds relay hints.

---

**← [Browser WebSocket client](Websocket-Test-Client)** &nbsp;·&nbsp; **Next: [fonstr →](fonstr)**
