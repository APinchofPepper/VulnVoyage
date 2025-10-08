# VulnVoyage — Exercises (Beginner)

Follow these progressive steps. Hints given below each question.

## Setup (local)
1. Install Docker & Docker Compose.
2. Clone the repo and `cd vulnvoyage`.
3. Start the lab:
```bash
docker compose up --build
```
4. Open http://127.0.0.1:5000 in your browser.

## Goal
Find the final flag: `FLAG{...}` shown only on the admin page.

## Steps / Questions

### 1) Recon
Find endpoints and functionality in the app. What endpoints exist?
*Hint:* browse the home page; try `/login`, `/user`, `/comments`, `/admin`.

### 2) Enumerate users
Use the `/user` endpoint to view user records. Can you retrieve the `admin` password?
*Hint:* Try passing different `username` values in the URL, e.g. `/user?username=alice`. Think about how the backend builds the query.

Tools: browser, `curl`, or `httpie`. Optional: `sqlmap` for automation.

### 3) Log in as admin
Once you have admin credentials (or another way to impersonate admin), log in via `/login` and visit `/admin`. What do you see?

### 4) Stored XSS (bonus)
Post a comment on `/comments` that demonstrates a stored XSS. (Do not target other users outside the lab.)
*Hint:* Use a small `<script>alert('xss')</script>` payload and view the result.

### Final
After completing the steps you should be able to view the flag at `/admin`.

## Hints
- The `/user` page intentionally constructs SQL unsafely. Try characters commonly used in SQL injection such as `'` or ` OR `.
- Start manually (try `' OR '1'='1`), then learn how to automate with tools like `sqlmap` if desired.
- Use browser developer tools and network tab to inspect requests.

## Safety
- Run in isolated environment only.
- Do not target external systems.
