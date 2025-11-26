import json
import threading
import paho.mqtt.client as mqtt
import time

BROKER = "mosquitto-broker"

RESULT_A = None
RESULT_B = None

def on_message(client, userdata, msg):
    global RESULT_A, RESULT_B

    if msg.topic == "resultado_a":
        RESULT_A = json.loads(msg.payload.decode())
        print("[Cliente] Resultado do Servidor A recebido:", RESULT_A)

    if msg.topic == "resultado_b":
        RESULT_B = json.loads(msg.payload.decode())
        print("[Cliente] Resultado do Servidor B recebido:", RESULT_B)

def send_requests():
    client.publish("numeros", json.dumps({"numbers": [10,20,30,40,50]}))
    client.publish("texto", json.dumps({"text": "hello world hello mensageria distribuida"}))

def main():
    global client
    client = mqtt.Client()
    client.on_message = on_message
    client.connect(BROKER, 1883, 60)

    client.subscribe("resultado_a")
    client.subscribe("resultado_b")

    client.loop_start()

    threading.Thread(target=send_requests).start()

    for i in range(5):
        print(f"[Cliente] Fazendo outra tarefa... {i}")
        time.sleep(1)

    time.sleep(5)

    print("\n--- RESULTADOS FINAIS ---")
    print("Servidor A:", RESULT_A)
    print("Servidor B:", RESULT_B)

if __name__ == "__main__":
    main()

