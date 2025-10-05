# VulnVoyage — Intro Lab

A beginner-friendly intentionally vulnerable web app for practicing SQL injection and stored XSS.

## Quick start (local, safe)
1. Install Docker & Docker Compose.
2. Clone this repo:
```bash
git clone
cd vulnvoyage
```
3. Start the lab:
```bash
docker compose up --build
```
4. Open http://127.0.0.1:5000 in your browser.
5. See `exercises/README.md` for the guided HTB-style challenge.

## Safety & legal
This project includes intentionally vulnerable code. DO NOT expose it to the public internet. Only run in isolated lab environments or a VM. See `DISCLAIMER.md` for full details.

## Tools learners should try
- Web browser + devtools
- curl / httpie
- sqlmap (optional)
- Burp Suite Community or OWASP ZAP (optional)

## What *not* to publish
- Real credentials, private keys, logs of real systems, or automated exploit code targeting external systems.
