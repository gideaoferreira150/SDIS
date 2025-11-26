from flask import Flask, request, jsonify
import numpy as np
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
        print("Servidor A: conectado ao broker MQTT")
        break
    except Exception as e:
        print(f"Servidor A: broker não pronto, tentando novamente em 2s... ({i+1}/10)")
        time.sleep(2)
else:
    print("Servidor A: não conseguiu conectar ao broker. Saindo.")
    exit(1)

@app.route("/process-numbers", methods=["POST"])
def process_numbers():
    data = request.get_json()
    if "numbers" not in data:
        return jsonify({"error": "Missing 'numbers' field"}), 400
    numbers = data["numbers"]
    arr = np.array(numbers)
    result = {
        "mean": float(np.mean(arr)),
        "median": float(np.median(arr)),
        "std_dev": float(np.std(arr)),
    }

    client.publish("resultado/numbers", json.dumps(result))

    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
