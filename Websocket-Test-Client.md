![Talk to a relay from your browser](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Websocket-Test-Client.svg)

Sometimes you want to poke a relay by hand from the browser: paste a `REQ`, watch what comes back, try a malformed filter. This page is for developers debugging a relay or a filter, and covers three ways to do it with nothing to install beyond the browser.

## Option 1: the DevTools console (any browser)

Every browser has `WebSocket` built in. Open DevTools (F12) → Console, and paste:

```js
const ws = new WebSocket('wss://relay.primal.net')
ws.onopen = () => ws.send(JSON.stringify(['REQ', 'test', { kinds: [1], limit: 3 }]))
ws.onmessage = (m) => {
  const msg = JSON.parse(m.data)
  console.log(msg[0], msg[2]?.content ?? msg[1])
  if (msg[0] === 'EOSE') ws.send(JSON.stringify(['CLOSE', 'test'])), ws.close()
}
```

Some sites block connections to other hosts with a Content-Security-Policy, so run it from a blank tab (`about:blank`). The same snippet runs unchanged in Node 22+, which has a global `WebSocket`.

## Option 2: WebSocket Test Client (Chrome extension)

[WebSocket Test Client](https://chromewebstore.google.com/detail/websocket-test-client/fgponpodhbmadfljofbimhhlengambbn) (Chrome Web Store, updated Sep 2026) works in Chrome and other Chromium browsers.

1. Install it and click its toolbar icon.
2. Enter a relay URL, e.g. `wss://relay.primal.net`, and connect.
3. Paste a message into the request box and send it:

   ```json
   ["REQ", "test", {"kinds": [0, 1], "limit": 5}]
   ```

4. Events arrive in the message log as `["EVENT","test",{…}]`, then `["EOSE","test"]`.
5. Send `["CLOSE", "test"]` to end the subscription, then disconnect.

The filter field is `kinds`, with hex pubkeys and ids in `authors` and `ids`.

## Option 3: nak web

[nak.nostr.com](https://nak.nostr.com) is the browser version of [nak](NAK). Use it to build filters, sign events with your NIP-07 extension, and decode `npub`/`nevent` codes, then paste the JSON into either tool above.

## Publishing an event

Relays only accept events with a valid `id` and `sig`, so you can't type one by hand. Sign it first, then send it wrapped in `["EVENT", …]`:

```bash
nak event -c 'hello world' </dev/null | jq -c '["EVENT", .]'
```

Paste the output into the extension. The relay replies `["OK","<id>",true,""]`, or `false` with a reason. Point it at a test relay (`nak serve` → `ws://localhost:10547`) rather than a public one.

## 📚 Message reference

Every client and relay message, the `OK`/`CLOSED` prefixes and the filter rules are in [Protocol basics → Talking to a relay](Protocol-Basics#-talking-to-a-relay).

---

**← [websocat](Websocat)** &nbsp;·&nbsp; **Next: [Snippets →](Snippets)**
