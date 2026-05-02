import time
import os

file_path = "/data/log.db"

print("🩺 Monitor iniciando...")

while True:
    if os.path.exists(file_path):
        print("✅ Archivo DB encontrado")
    else:
        print("⚠️ ERROR: DB no encontrada")

    time.sleep(5)