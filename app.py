import os
import socket
from flask import Flask
import redis

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis")
redis_port = int(os.getenv("REDIS_PORT", "6379"))
app_version = os.getenv("APP_VERSION", "v1")

cache = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)


@app.route("/")
def hello():
    count = cache.incr("visits")
    pod_name = os.getenv("HOSTNAME", socket.gethostname())
    greeting = "Hello World!" if app_version == "v1" else f"Hello World {app_version}!"
    return f"{greeting} I have been seen {count} times. My name is: {pod_name}"
