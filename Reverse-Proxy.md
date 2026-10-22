![TLS in front of your relay](https://raw.githubusercontent.com/wiki/nostrcg/devguide/images/hdr-Reverse-Proxy.svg)

Relays speak plain `ws://`. A reverse proxy adds TLS so clients can reach `wss://relay.example.com`. These configs for nginx, Caddy and HAProxy were tested in Oct 2026 against a local relay (`nak serve`): they pass WebSocket upgrades, NIP-11 requests and the client's real IP.

## 🔌 What every proxy must do

| Job | Why |
|---|---|
| Pass the WebSocket upgrade (`Upgrade` and `Connection` headers, HTTP/1.1) | Without it, clients get a 400 or a plain HTTP response. |
| Keep idle connections open for a long time | Clients hold one socket open for hours. Default proxy timeouts (60 s) drop them. |
| Send `GET /` with `Accept: application/nostr+json` to the relay | That is the [NIP-11](https://github.com/nostr-protocol/nips/blob/master/11.md) info document. Clients and monitors read it. If you serve a website on the same host, don't let it catch these requests. |
| Set the client IP in a header the relay trusts | Rate limits and IP bans need the real IP, not `127.0.0.1`. |

> [!IMPORTANT]
> **Overwrite `X-Forwarded-For`, don't append to it.** nginx's `$proxy_add_x_forwarded_for` and HAProxy's `option forwardfor` add your client's IP after whatever the client sent. khatru-based relays (including HAVEN) take the first public IP in the header, so a client could forge its IP. Use `$remote_addr` (nginx) or `set-header` (HAProxy). Caddy replaces the header by default.
>
> khatru believes `X-Forwarded-For` from anyone, proxy or not. Bind it to `127.0.0.1` so that only your proxy can reach it.

Then tell the relay which header to read:

| Relay | Setting |
|---|---|
| strfry | `relay.realIpHeader = "x-real-ip"` in `strfry.conf` (must be lower case) |
| nostr-rs-relay | `remote_ip_header = "x-forwarded-for"` in `config.toml` |
| nostream | `network.remoteIpHeader` and `network.trustedProxies` in `.nostr/settings.yaml` |
| khatru-based relays, HAVEN | always read `X-Forwarded-For`; bind to `127.0.0.1` |

## nginx

The `location` block was tested with nginx 1.28, and the whole block passes `nginx -t` with a test certificate. The certificate paths are the usual Let's Encrypt ones (`certbot --nginx` creates them).

```nginx
server {
    listen 443 ssl;
    server_name relay.example.com;
    ssl_certificate     /etc/letsencrypt/live/relay.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/relay.example.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:7777;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $remote_addr;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 1d;
        proxy_send_timeout 1d;
    }
}
```

If the relay also serves Blossom uploads, add `client_max_body_size 100m;` (the nginx default is 1 MB).

## Caddy

Caddy gets a certificate for the domain by itself, proxies WebSocket upgrades without extra config, and sets `X-Forwarded-For` to the real client IP. Tested with Caddy 2.11.

**Relay only:**

```caddyfile
relay.example.com {
	reverse_proxy localhost:7777
}
```

**Relay and a website on the same domain.** WebSocket and NIP-11 requests go to the relay. Everything else gets the static site:

```caddyfile
relay.example.com {
	@websocket {
		header Connection *Upgrade*
		header Upgrade websocket
	}
	reverse_proxy @websocket localhost:7777

	@nip11 header Accept *application/nostr+json*
	reverse_proxy @nip11 localhost:7777

	root * /var/www/html
	file_server
}
```

The `@nip11` matcher only helps relays that answer NIP-11 at their WebSocket URL. [fonstr](fonstr) 0.0.25 does not (it serves the document only at `/relay/info`), so proxying it this way still returns 404.

## HAProxy

The `frontend` and `backend` were tested with HAProxy 3.2, and the whole file passes `haproxy -c`. `timeout tunnel` keeps WebSockets open after the upgrade. The TLS `bind` line follows the [nostr-rs-relay reverse-proxy guide](https://github.com/scsibug/nostr-rs-relay/blob/master/docs/reverse-proxy.md): the `.pem` holds the certificate and key together.

```haproxy
defaults
    mode http
    timeout connect 5s
    timeout client 50s
    timeout server 50s

frontend fe_relay
    bind :443 ssl crt /etc/certs/relay.example.com.pem alpn h2,http/1.1
    bind :80
    http-request redirect scheme https code 301 unless { ssl_fc }
    http-request set-header X-Real-IP %[src]
    http-request set-header X-Forwarded-For %[src]
    default_backend relay

backend relay
    timeout tunnel 1h
    server relay 127.0.0.1:7777
```

The nostr-rs-relay guide says Firefox can have WebSocket trouble over HTTP/2 on HAProxy 2.3 and older. Upgrade HAProxy, or drop `h2` from `alpn`.

## 🧪 Check it works

```bash
# NIP-11 document (should be JSON, not your website)
curl -H 'Accept: application/nostr+json' https://relay.example.com

# WebSocket round trip
nak event -c 'proxy test' wss://relay.example.com
nak req -k 1 -l 1 wss://relay.example.com
```

> [!TIP]
> Behind Cloudflare's proxy, your relay sees Cloudflare's IP. Read the `CF-Connecting-IP` header instead (nostr-rs-relay: `remote_ip_header = "cf-connecting-ip"`).

More setups: [nostr-rs-relay docs/reverse-proxy.md](https://github.com/scsibug/nostr-rs-relay/blob/master/docs/reverse-proxy.md) (also Traefik), and the [HAVEN README](https://github.com/barrydeen/haven) (nginx, Apache, Caddy).

---

**← [Run a relay](Tutorials)** &nbsp;·&nbsp; **Next: [Hosting →](Hosting)**
