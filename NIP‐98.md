![NIP-98: HTTP auth with Nostr keys](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-NIP-98.svg)

[NIP-98](https://github.com/nostr-protocol/nips/blob/master/98.md) lets an HTTP server know which Nostr key made a request, with no passwords, cookies or OAuth. The client signs a short-lived event that describes the request and sends it in the `Authorization` header. Read this if you are building an API, upload server or relay admin endpoint for Nostr users.

**Jump to:** [The event](#the-event) · [Server checklist](#server-checklist) · [nak curl](#-try-it-with-nak-curl) · [Code](#-in-code-nostr-tools) · [Where it's used](#-where-nip-98-is-used)

## The event

A kind 27235 event (the number refers to RFC 7235, HTTP auth). `content` should be empty.

| Tag | Required | Value |
|---|---|---|
| `u` | yes | The absolute request URL, including the query string |
| `method` | yes | The HTTP method: `GET`, `POST`, … |
| `payload` | for requests with a body: SHOULD | Hex SHA-256 of the request body |

```json
{
  "kind": 27235,
  "created_at": 1792654709,
  "content": "",
  "tags": [
    ["u", "https://api.example.com/upload?folder=pics"],
    ["method", "POST"],
    ["payload", "93a23971a914e5eacbf0a8d25154cda309c3c1c72fbb9914d47c60f3cb681588"]
  ],
  "pubkey": "…",
  "id": "…",
  "sig": "…"
}
```

## The header

Base64-encode the signed event JSON and use the `Nostr` scheme:

```http
Authorization: Nostr eyJraW5kIjoyNzIzNSwiaWQiOiI0ODg2YTEz…
```

Decode one you received:

```bash
echo '<base64 part>' | base64 -d | jq .
```

## Server checklist

Based on the spec: steps 3–6 are its MUST checks, and steps 1–2 are what any server has to do first. If a check fails, respond `401 Unauthorized` (the spec says SHOULD).

1. Header present, scheme is `Nostr`, base64 decodes to JSON.
2. `id` and `sig` are valid (standard event verification).
3. `kind` is `27235`.
4. `created_at` is within a short window of now (spec suggests 60 seconds).
5. `u` matches the absolute request URL **exactly**, query string included. Behind a reverse proxy, rebuild the public URL (scheme, host, path) before comparing.
6. `method` matches the request method.
7. If the request has a body and you check `payload` (the spec says MAY): hash the **raw body bytes** and compare.

Then decide whether that `pubkey` may do the thing. NIP-98 proves who signed; authorization is up to you.

> [!TIP]
> Also remember the event `id`s you have seen for the length of the time window and reject repeats. The spec doesn't require it, but it stops replay within those 60 seconds.

## 🧪 Try it with nak curl

[nak](NAK) wraps your system `curl` and adds the header for you:

```bash
# a throwaway key; nak reads it from the environment
export NOSTR_SECRET_KEY=$(nak key generate)

nak curl https://api.example.com/private
nak curl -X POST -H 'Content-Type: application/json' \
  -d '{"hello":"world"}' https://api.example.com/thing
```

nak sends the `u` and `method` tags only. It does **not** add a `payload` tag, so servers that check the body reject its POSTs; the server below answers the second command with `401 payload mismatch`. For relay admin calls use `nak admin`, which does add `payload`.

## 🧱 In code: nostr-tools

nostr-tools ships a `nip98` module. Its `validateEvent` checks the signature, kind, time, `u` and `method`. For the body it hashes `JSON.stringify` of a parsed object rather than the bytes you received, so this server checks `payload` against the raw bytes itself. The client and server round trip runs as-is with nostr-tools 2.25.2 on Node 24:

```js
import http from 'node:http'
import { createHash } from 'node:crypto'
import { generateSecretKey, finalizeEvent } from 'nostr-tools/pure'
import * as nip98 from 'nostr-tools/nip98'

const sha256hex = (buf) => createHash('sha256').update(buf).digest('hex')

// --- server ---
const server = http.createServer(async (req, res) => {
  const chunks = []
  for await (const chunk of req) chunks.push(chunk)
  // the raw bytes, exactly as received
  const body = Buffer.concat(chunks)
  // the public URL the client signed
  const url = `http://localhost:8098${req.url}`
  try {
    const auth = req.headers.authorization
    const event = await nip98.unpackEventFromToken(auth)
    // checks sig, kind, created_at, u, method
    await nip98.validateEvent(event, url, req.method)
    if (body.length > 0) {
      const tag = event.tags.find((t) => t[0] === 'payload')
      if (tag?.[1] !== sha256hex(body)) throw new Error('payload mismatch')
    }
    res.end(`hello ${event.pubkey}\n`)
  } catch (err) {
    res.writeHead(401).end(`unauthorized: ${err.message}\n`)
  }
})
server.listen(8098)

// --- client ---
// in a browser: sign with window.nostr.signEvent instead
const sk = generateSecretKey()
const sign = (e) => finalizeEvent(e, sk)
const url = 'http://localhost:8098/api/thing'
const payload = { hello: 'world' }
// getToken hashes JSON.stringify(payload)
const token = await nip98.getToken(url, 'POST', sign, true, payload)
const res = await fetch(url, {
  method: 'POST',
  headers: { Authorization: token, 'Content-Type': 'application/json' },
  // so send exactly those bytes
  body: JSON.stringify(payload),
})
// 200 hello <pubkey>
console.log(res.status, await res.text())
server.close()
```

Tested cases against this server: the exact bytes pass; the same JSON with different spacing, a body with no `payload` tag, a tampered body and a wrong method all get `401`; a request with no body and no `payload` passes.

For a body that isn't JSON (a file upload), build the event yourself from the raw bytes, reusing `sha256hex`, `sign` and `url` from above:

```js
import fs from 'node:fs'

const file = await fs.promises.readFile('photo.jpg')
const event = sign({
  kind: 27235,
  created_at: Math.floor(Date.now() / 1000),
  content: '',
  tags: [['u', url], ['method', 'POST'], ['payload', sha256hex(file)]],
})
const auth = 'Nostr ' + Buffer.from(JSON.stringify(event)).toString('base64')
await fetch(url, { method: 'POST', headers: { Authorization: auth }, body: file })
```

## 📚 Where NIP-98 is used

- **[NIP-86](https://github.com/nostr-protocol/nips/blob/master/86.md) relay management API.** Admin JSON-RPC calls (`banpubkey`, `allowkind`, …) are HTTP POSTs to the relay URL with a NIP-98 header. Here the `payload` tag is **required** and `u` is the relay URL. `nak admin` does this for you.
- Upload and API servers built for Nostr users. Blossom servers use their own kind 24242 auth event instead ([BUD-11](https://github.com/hzrd149/blossom/blob/master/buds/11.md)).

Spec: [nips.nostr.com/98](https://nips.nostr.com/98) · Basics of events and signing: [Protocol basics](Protocol-Basics) · Browser login that produces this header: [Signers & login](Extensions).

---

**← [Signers & login](Extensions)** &nbsp;·&nbsp; **Next: [Open-source clients →](Client-Implementations)**
