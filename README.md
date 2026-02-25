# NetSim — Wireshark Demo Project

A self-contained HTTP traffic simulator designed to demonstrate live packet
capture with Wireshark. All traffic is **plaintext HTTP** — credentials and
request bodies are fully visible in Wireshark.

## Architecture

```
Browser → http://localhost:8080   (nginx frontend)
              │
              └──► http://localhost:5000  (Flask backend)

Wireshark → http://localhost:3000  (linuxserver/wireshark, host network)
```

## Quick Start

```bash
# 1. Build and start all containers
docker compose up --build -d

# 2. Open the demo app
open http://localhost:8080

# 3. Open Wireshark
open http://localhost:3000
```

## Wireshark Setup (inside the browser UI)

1. Open **http://localhost:3000**
2. Click the **shark fin** icon to start a new capture
3. Select the interface:
   - Look for `br-XXXXXXXX` — this is the `demo-net` Docker bridge
   - Or capture on `any` to catch everything
4. Click **Start**

## Useful Wireshark Display Filters

| Goal | Filter |
|------|--------|
| All HTTP traffic | `http` |
| Capture login credentials | `http.request.method == "POST"` |
| Inspect GET requests | `http.request.method == "GET"` |
| Filter by backend host | `http.host == "localhost"` |
| See response bodies | `http.response` |
| Watch heartbeat only | `http.request.uri == "/heartbeat"` |
| Follow a TCP stream | Right-click a packet → Follow → TCP Stream |

## Demo Credentials (sent in plaintext!)

| Username | Password |
|----------|----------|
| admin    | password123 |
| alice    | hunter2 |
| bob      | qwerty |

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/login` | Login — credentials in JSON body |
| POST | `/logout` | Logout |
| GET | `/users` | Returns a user list |
| GET | `/data` | Returns random metrics |
| GET | `/heartbeat` | Polling endpoint (every 3s) |
| POST | `/upload` | File upload simulation |

## Captured Files

Wireshark saves `.pcapng` files to `./captures/` on your host machine.
You can open these later in the desktop Wireshark app.

## Stopping

```bash
docker compose down
```
