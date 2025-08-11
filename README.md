# Portainer Container Stop Notifier

A simple Python script running in Docker that listens for Docker container **stop** events across your Docker host and sends webhook notifications (e.g., Discord, Slack).

---

## Features

- Listens live to Docker container stop events
- Sends customizable webhook notifications
- Supports multiple agents by running on the Docker host or per node
- Configurable via environment variables
- Lightweight Alpine-based Docker image

---

## Requirements

- Docker & Docker Compose installed
- Access to Docker socket (`/var/run/docker.sock`)
- A webhook URL (Discord, Slack, or any service accepting HTTP POST)

---

## Setup

1. Clone this repository

```bash
git clone https://github.com/yourusername/portainer-notif.git
cd portainer-notif
```

2. Create a `.env` file in the repo root with your webhook URL:

```
WEBHOOK_URL=https://your.webhook.url/here
```

3. Build and start the container with Docker Compose:

```bash
docker compose up -d --build
```

4. View logs to verify it’s working:

```bash
docker compose logs -f
```

---

## How it works

* The container runs a Python script that connects to the Docker daemon through the Docker socket.
* It listens for `stop` events from any containers.
* When a container stops, it sends a notification to the configured webhook URL with the container name and ID.

---

## Environment Variables

* `WEBHOOK_URL` — **Required.** The full URL to your webhook endpoint.

---

## Notes

* Make sure the Docker socket is mounted as read-only to avoid security risks.
* Customize the webhook payload in `main.py` if needed for your notification service.
* You can run this container on any node where you want to monitor Docker container events.

---

## License

MIT License

---

## Author

David Dami

---

Let me know if you want me to help add advanced instructions or badges!



version control - 
1.0.0 - Listens for stopped containers and sends container id to discord
1.1.0 - On start, image checks for all container state that is != "running" and sends node name and container name/id to discord
1.2.0 - same as 1.1.0, except you can set node name in the env to use in payload delivery 