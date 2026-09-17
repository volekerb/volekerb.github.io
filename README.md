# Personal website — Vsevolod Brekelov

Static site for [brekelov.com](https://brekelov.com), served from GitHub Pages (`main`) with Cloudflare DNS.

## Local preview

Open `index.html` in a browser, or from this directory:

```bash
python3 -m http.server 8080
```

## Contact form

The form posts to [Formsubmit](https://formsubmit.co). The first live submission sends a confirmation email to `vsevolod.brekelov@gmail.com` — approve that once, then messages arrive as usual.

## HTTPS

GitHub Pages cannot issue a certificate while Cloudflare proxies the domain. In Cloudflare:

1. SSL/TLS → **Full (strict)**
2. Edge Certificates → **Always Use HTTPS**
3. Redirect `www.brekelov.com` to `https://brekelov.com` (HTTPS, 301)

The site also upgrades `http://` and `www` in the page itself as a fallback.

## License

MIT
