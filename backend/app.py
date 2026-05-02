import time
import os
import sys

file_path = "/data/log.db"

print("🚀 Backend iniciando...")

# Esperar a que la DB esté lista
for i in range(10):
    if os.path.exists(file_path):
        print("✅ DB encontrada")
        break
    print("⏳ Esperando DB...")
    time.sleep(2)
else:
    print("❌ DB no disponible, fallando...")
    sys.exit(1)

print("🔥 Backend corriendo")

while True:
    print("📡 Backend activo")
    time.sleep(4)