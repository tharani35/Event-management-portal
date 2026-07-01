INTERN ID:CITS1784

#Event Management System

A web-based **Event Management System** developed using **Flask** and **PostgreSQL** for managing events, organizers, venues, participants, and registrations. This project demonstrates CRUD operations, database design, SQL queries, and integration between a Python backend and PostgreSQL database.

---

## 📌 Features

- View all available events
- Add new events
- Register participants for events
- Prevent duplicate event registrations
- View all participant registrations
- PostgreSQL database integration
- Responsive web interface using HTML templates
- Environment variable support using `.env`

---

## 🛠️ Tech Stack

### Backend
- Python
- Flask

### Database
- PostgreSQL
- psycopg2

### Frontend
- HTML
- CSS
- Jinja2 Templates

---

## 📂 Project Structure

```
dbms-lab/
│
├── app.py
├── requirements.txt
├── schema.sql
├── sample_data.sql
├── .env
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── add_event.html
│   ├── register.html
│   └── registrations.html
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/event-management-system.git
```

```bash
cd event-management-system
```

---

### 2. Create a Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure PostgreSQL

Create a PostgreSQL database.

Example:

```
Database Name: event_management_db
```

Execute the SQL files:

```sql
schema.sql
```

Then

```sql
sample_data.sql
```

---

### 5. Configure Environment Variables

Create a `.env` file in the project root.

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=event_management_db
DB_USER=postgres
DB_PASSWORD=your_password
SECRET_KEY=your_secret_key
```

---

### 6. Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## 📖 Database Modules

The project manages the following entities:

- Event
- Organizer
- Venue
- Participant
- Registration

---

## ✨ Functionalities

### Home Page

- Display all events
- Show organizer details
- Show venue information
- Display event date

### Add Event

- Create a new event
- Select organizer
- Select venue
- Save event to PostgreSQL

### Register Participant

- Register participant for an event
- Reuse existing participant based on email
- Prevent duplicate registrations

### View Registrations

- Display registered participants
- Show payment status
- Display registration date

---

## 📸 Screenshots

Add screenshots here.

Example:

```
screenshots/
│── home.png
│── add-event.png
│── register.png
│── registrations.png
```

---

## 🔐 Validation

- Prevent duplicate event registrations
- Database connection error handling
- User-friendly success and error messages

---

## 📦 Dependencies

- Flask
- psycopg2

Install with:

```bash
pip install -r requirements.txt
```

---

## 🚀 Future Enhancements

- Update and delete events
- Event search and filtering
- Admin login system
- Email notifications
- Dashboard with statistics
- Export registrations to CSV/PDF
- Payment gateway integration

---

## 👩‍💻 Author

**Divyatharani E**

- B.Tech Artificial Intelligence and Data Science
- KPR Institute of Engineering and Technology

---

## 📄 License

This project is developed for educational and DBMS laboratory purposes.
