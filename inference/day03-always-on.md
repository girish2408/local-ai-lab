# Day 3: a private AI service that looks after itself

Yesterday my model server lived in a Terminal window. Today it is a real service.

| Test | Result |
|---|---|
| Kill the server | Back by itself, answering again within 25 seconds |
| Ask it from my iPhone | Works over a private link |
| Ports open to the internet | None |

## How

- **launchd** (built into macOS) starts the server at login and restarts it if it dies.
  See `local.llama-server.plist`.
- **Tailscale** connects my own devices. The server itself still listens only on 127.0.0.1.

## What it does not do yet

- A restart rule finds a dead server, not a stuck one. That needs a health check.
- It starts when I log in, so a power cut still needs a login first.
- There are no keys or limits for each app yet. That is the job of a gateway.
