## Caddy

```
$YOUR_RELAY_URL {

    #...other stuff

    @websocket {
        header Upgrade websocket
    }
    reverse_proxy @websocket http://127.0.0.1:7777 {
        header_up X-Real-IP {remote_host}
    }

    @nostrJson header Accept application/nostr+json
    reverse_proxy @nostrJson http://127.0.0.1:7777 {
        header_down Content-Type "application/nostr+json; charset=utf-8"
    }

    root * /var/www/html
    file_server

}
```

## Haproxy

```
acl b_ws hdr(upgrade) -i websocket

backend bk_ws
   # don't hang when client is done
   option http-server-close
   # how long ws sockets can stay open
   timeout tunnel 1h
   # bump to 4444
   server relay localhost:4444
```