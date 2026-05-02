# 🚀 Sistema de Procesamiento de Logs Resiliente

## 📌 Descripción

Este proyecto implementa una arquitectura de microservicios basada en contenedores utilizando **Docker Compose**, diseñada para simular un sistema resiliente de procesamiento de logs.

El sistema está compuesto por tres servicios desacoplados:

* **db-mock**: Simula una base de datos escribiendo en un archivo compartido.
* **backend-api**: Servicio intermedio que depende de la disponibilidad de la base de datos.
* **health-checker**: Monitor que verifica continuamente el estado del sistema.

---

## 🧱 Arquitectura del Sistema

```
proyecto-final/
├── database/
│   ├── Dockerfile
│   └── db.py
├── backend/
│   ├── Dockerfile
│   └── app.py
├── monitor/
│   ├── Dockerfile
│   └── monitor.py
└── docker-compose.yml
```

---

## ⚙️ Tecnologías utilizadas

* Docker
* Docker Compose
* Python 3.11 (Alpine)
* Volúmenes compartidos

---

## 🔗 Comunicación entre servicios

* Se utiliza un volumen compartido (`shared-data`) para persistencia.
* El servicio `db-mock` escribe en `/data/log.db`.
* El `backend-api` y `health-checker` leen este archivo para validar el estado del sistema.

---

## 🔄 Gestión de dependencias

Se implementa `depends_on` en Docker Compose:

* `backend-api` depende de `db-mock`
* `health-checker` depende de `backend-api`

⚠️ Nota: Se implementó lógica de espera activa en el backend, ya que `depends_on` no garantiza disponibilidad del servicio.

---

## 🔁 Políticas de reinicio

* `backend-api` → `restart: on-failure`
* `health-checker` → `restart: always`

Esto permite mantener la continuidad del sistema ante fallos.

---

## 🧪 Ejecución del proyecto

### 1. Construcción y despliegue

```bash
docker compose up --build
```

---

### 2. Ver logs en tiempo real

```bash
docker compose logs -f
```

---

## 💥 Prueba de resiliencia

Para simular la caída del backend:

```bash
docker compose stop backend-api
```

### Resultado esperado:

* El servicio `backend-api` se detiene
* El `health-checker` continúa ejecutándose
* El sistema sigue operando parcialmente

---

## 📊 Verificación del estado

```bash
docker compose ps
```

---

## 🧠 Consideraciones técnicas

* Se utilizó Python en modo **unbuffered (`-u`)** para garantizar la visualización en tiempo real de logs.
* Se emplearon imágenes ligeras (`alpine`) para optimización de recursos.
* Se diseñó una arquitectura desacoplada que permite tolerancia a fallos.

---

## ✅ Conclusión

El sistema demuestra una arquitectura resiliente donde:

* Los servicios pueden fallar de forma independiente
* Se mantiene la operación parcial del sistema
* Se garantiza la observabilidad mediante logs en tiempo real

---

## 👨‍💻 Autor

Proyecto desarrollado como parte del programa de **Ingeniería de Sistemas**.
