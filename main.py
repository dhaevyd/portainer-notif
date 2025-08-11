import os
import socket
import docker
import requests
from dotenv import load_dotenv

load_dotenv()

WEBHOOK_URL = os.getenv('WEBHOOK_URL')
NODE_NAME = os.getenv('NODE_NAME', socket.gethostname())  # Prefer env var, fallback to hostname

if not WEBHOOK_URL:
    raise ValueError("WEBHOOK_URL not set in environment")

def send_webhook(message):
    data = {
        "content": message
    }
    try:
        response = requests.post(WEBHOOK_URL, json=data)
        response.raise_for_status()
    except Exception as e:
        print(f"Failed to send webhook: {e}")

def notify_non_running_containers(client):
    containers = client.containers.list(all=True)
    for container in containers:
        if container.status != 'running':
            message = (f"Node: **{NODE_NAME}**\n"
                       f"Container currently not running: {container.name} ({container.id[:12]}) - status: {container.status}")
            print(message)
            send_webhook(message)

def main():
    client = docker.from_env()

    notify_non_running_containers(client)

    events = client.events(decode=True)
    print("Listening for container stop events...")

    try:
        for event in events:
            if event.get('Type') == 'container' and event.get('Action') == 'stop':
                container_id = event['id'][:12]
                attributes = event.get('Actor', {}).get('Attributes', {})
                container_name = attributes.get('name', 'unknown')

                message = (f"Node: **{NODE_NAME}**\n"
                           f"Container stopped: {container_name} ({container_id})")
                print(message)
                send_webhook(message)
    except KeyboardInterrupt:
        print("\nStopping listener... Goodbye!")

if __name__ == "__main__":
    main()
