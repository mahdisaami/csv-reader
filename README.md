# 📦 CSV Reader API

A **Django-based backend** for uploading and processing CSV files asynchronously using **Celery** and **Redis**.  
Perfect for scalable data ingestion, analytics pipelines, or admin dashboards needing background data processing.

---

## 🚀 Features

- 📤 Upload CSV files via REST API  
- ⚙️ Asynchronous task execution with **Celery + Redis**  
- 🧠 Real-time task tracking via API  
- 🗃️ Persistent storage with **PostgresSQL**  
- 🐳 Fully **Dockerized** for easy setup and deployment  
- 🔐 Environment-based configuration using `.env`

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-------------|
| Backend | Django, Django REST Framework |
| Task Queue | Celery |
| Message Broker | Redis |
| Database | PostgreSQL |
| Containerization | Docker & Docker Compose |

---

## 📂 API Endpoints

| Endpoint | Method | Description |
|-----------|--------|-------------|
| `/book/upload-csv/` | `POST` | Upload a CSV file to process asynchronously |
| `/book/task-status/<task_id>/` | `GET` | Get the status of a Celery task |
| `/admin/` | `GET` | Django Admin dashboard |

### Example Flow
1. Upload a CSV file via `/book/upload-csv/`  
2. Receive a `task_id`  
3. Poll `/book/task-status/<task_id>/` to monitor progress  
4. Once complete, the data is persisted in PostgreSQL  

---
