🧠 Natural Language to SQL System

This project is an AI-powered Natural Language to SQL (NL2SQL) system built using Vanna AI 2.0 and FastAPI. It allows users to query databases using plain English without writing SQL.

---

🚀 Features

- Convert natural language queries into SQL
- FastAPI-based backend API
- Easy integration with databases
- User-friendly and efficient querying system

---

🛠 Tech Stack

- Python
- FastAPI
- Vanna AI 2.0
- SQL Database (SQLite / PostgreSQL)

---

📂 Project Structure

.
├── app/
├── main.py
├── requirements.txt
├── README.md

---

⚙️ Setup Instructions

1. Clone the repository:

git clone https://github.com/Pratikpawar2223/Natural-language-to-sql-system.git
cd Natural-language-to-sql-system

2. Install dependencies:

pip install -r requirements.txt

3. Create a ".env" file and add your API key:

OPENAI_API_KEY=your_api_key_here

4. Run the FastAPI server:

uvicorn main:app --reload

---

💡 Example Usage

Input (Natural Language):
"Show all users where age is greater than 25"

Output (SQL Query):
SELECT * FROM users WHERE age > 25;

---

📌 Future Improvements

- Add frontend UI
- Support multiple databases
- Improve query accuracy

---

👨‍💻 Author

Pratik Pawar

---

📬 Contact

For any queries, feel free to reach out.
