import time
import os

file_path = "/data/log.db"

print("📦 DB Mock iniciando...")

time.sleep(5)  # simula arranque lento

with open(file_path, "w") as f:
    f.write("DB READY\n")

print("✅ DB lista")

while True:
    with open(file_path, "a") as f:
        f.write("DB heartbeat\n")
    print("💾 Escribiendo en DB...")
    time.sleep(3)