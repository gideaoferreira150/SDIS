import tkinter as tk
from tkinter import messagebox
import json
import time
import paho.mqtt.client as mqtt
import requests

BROKER = "mosquitto-broker"
PORT = 1883

mqtt_client = mqtt.Client()
for i in range(10):
    try:
        mqtt_client.connect(BROKER, PORT, 60)
        print("Cliente GUI: conectado ao broker MQTT")
        break
    except Exception as e:
        print(f"Cliente GUI: broker não pronto, tentando novamente em 2s... ({i+1}/10)")
        time.sleep(2)
else:
    print("Cliente GUI: não conseguiu conectar ao broker. Saindo.")
    exit(1)

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        if msg.topic == "resultado/numbers":
            messagebox.showinfo("Resultado Servidor A", f"Números processados: {data}")
        elif msg.topic == "resultado/text":
            messagebox.showinfo("Resultado Servidor B", f"Análise de texto: {data}")
    except Exception as e:
        messagebox.showerror("Erro MQTT", f"Erro ao processar a mensagem: {e}")

mqtt_client.on_message = on_message
mqtt_client.subscribe("resultado/numbers")
mqtt_client.subscribe("resultado/text")
mqtt_client.loop_start()

def process_data():
    numbers = entry_numbers.get()
    text = entry_text.get()

    try:
        numbers_list = [float(n.strip()) for n in numbers.split(",")]
    except:
        messagebox.showerror("Erro", "Números inválidos. Separe por vírgula.")
        return

    try:
        r1 = requests.post("http://servidor-a:5001/process-numbers", json={"numbers": numbers_list})
        r2 = requests.post("http://servidor-b:5002/analyze-text", json={"text": text})
    except Exception as e:
        messagebox.showerror("Erro HTTP", f"Erro ao conectar aos servidores: {e}")
        return

    messagebox.showinfo("Dados enviados", "Os dados foram enviados aos servidores. Aguardando resultados via MQTT...")

root = tk.Tk()
root.title("Cliente Distribuído GUI")

tk.Label(root, text="Números (vírgula separados):").pack()
entry_numbers = tk.Entry(root, width=40)
entry_numbers.pack()

tk.Label(root, text="Texto:").pack()
entry_text = tk.Entry(root, width=40)
entry_text.pack()

tk.Button(root, text="Processar", command=process_data).pack(pady=10)

root.mainloop()
