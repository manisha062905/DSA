from flask import Flask, jsonify
import redis
import requests
import json
import time

app = Flask(__name__)

# Redis connection (singleton style)
redis_client = redis.Redis(host='localhost', port=6379, db=0)

CACHE_TTL = 60  # seconds

def get_data_from_api():
    # Simulate an external API call (could be DB query or any expensive operation)
    time.sleep(2)  # simulate slow response
    return {"message": "Hello from API", "timestamp": time.time()}

@app.route("/data")
def get_data():
    cache_key = "api:data"

    # 1️⃣ Try to get from cache
    cached_data = redis_client.get(cache_key)
    if cached_data:
        print("Cache HIT")
        return jsonify(json.loads(cached_data)), 200

    # 2️⃣ If not in cache, fetch fresh data
    print("Cache MISS")
    data = get_data_from_api()

    # 3️⃣ Store in Redis
    redis_client.set(cache_key, json.dumps(data), ex=CACHE_TTL)

    return jsonify(data), 200

if __name__ == "__main__":
    app.run(debug=True)