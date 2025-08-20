# 📂 FileParser Backend (Django + REST API)

A backend application that supports **uploading, parsing, storing, retrieving, and deleting files** with **real-time progress tracking**.  
This project is built using **Django + Django REST Framework**.

---

## 🚀 Features

- Upload CSV files
- Store uploaded files with metadata (name, size, upload time)
- Parse and extract data from CSV
- Track parsing progress in real-time
- Retrieve parsed content
- Delete uploaded files
- REST APIs ready for integration
- Postman collection included for quick testing

---

## 🛠️ Tech Stack

- **Python 3.11+**
- **Django 4.2**
- **Django REST Framework**
- **SQLite3** (default DB, can be replaced with PostgreSQL/MySQL)
- **Postman** (for testing)

---

## ⚙️ Setup Instructions

1️⃣ Clone the repo
```bash
git clone https://github.com/susanta7029/FileParser.git
cd FileParser
2️⃣ Create a virtual environment & activate it

bash
Copy
Edit
python -m venv venv
# On Windows
venv\Scripts\activate
# On Linux/Mac
source venv/bin/activate
3️⃣ Install dependencies

bash
Copy
Edit
pip install -r requirements.txt
4️⃣ Run migrations

bash
Copy
Edit
python manage.py migrate
5️⃣ Start the server

bash
Copy
Edit
python manage.py runserver
The server will be running at 👉 http://127.0.0.1:8000/

📡 API Endpoints
Method	Endpoint	Description
POST	/files/upload/	Upload a CSV file
GET	/files/list/	List all uploaded files
GET	/files/progress/<file_id>/	Check parsing progress
GET	/files/parsed/<file_id>/	Retrieve parsed content
DELETE	/files/delete/<file_id>/	Delete a file

📑 Example Usage
Upload File
bash
Copy
Edit
curl -X POST -F "file=@example.csv" http://127.0.0.1:8000/files/upload/
Get List of Files
bash
Copy
Edit
curl http://127.0.0.1:8000/files/list/
🧪 Testing with Postman
Open Postman

Import the file postman_collection.json from this repo

Use the collection to test all endpoints

📂 Project Structure
bash
Copy
Edit
FileParser/
│── app/                # Helper modules
│── files/              # Django app with models, views, serializers
│── fileparser_django/  # Main Django project
│── uploads/            # Uploaded CSV files
│── tests/              # API test cases
│── manage.py           # Django management file
│── requirements.txt    # Dependencies
│── postman_collection.json  # Postman API collection
│── README.md           # Project documentation
🧑‍💻 Author
Susanta Gope
📧 susantagope28@gmail.com
🔗 GitHub

✨ This project was built as part of a backend assignment — but it’s production-ready and can be extended further.

yaml
Copy
Edit

---

👉 Do you also want me to **add API request/response JSON examples** (upload/list/progress/parsed result) in the README for extra clarity?






