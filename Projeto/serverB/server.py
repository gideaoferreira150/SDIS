from flask import Flask, request, jsonify
from collections import Counter
import time
import paho.mqtt.client as mqtt
import json

BROKER = "mosquitto-broker"
PORT = 1883

app = Flask(__name__)

client = mqtt.Client()
for i in range(10):
    try:
        client.connect(BROKER, PORT, 60)
        print("Servidor B: conectado ao broker MQTT")
        break
    except Exception as e:
        print(f"Servidor B: broker não pronto, tentando novamente em 2s... ({i+1}/10)")
        time.sleep(2)
else:
    print("Servidor B: não conseguiu conectar ao broker. Saindo.")
    exit(1)

@app.route("/analyze-text", methods=["POST"])
def analyze_text():
    data = request.get_json()
    if "text" not in data:
        return jsonify({"error": "Missing 'text' field"}), 400
    words = data["text"].split()
    counter = Counter(words)
    result = dict(counter.most_common(5))

    client.publish("resultado/text", json.dumps(result))

    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
