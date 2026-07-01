import os
import time
from datetime import date

from flask import Flask, flash, redirect, render_template, request, url_for
import psycopg2
from psycopg2 import OperationalError
from psycopg2.extras import RealDictCursor


def load_env_file():
    """
    Load variables from a local .env file if it exists.
    This keeps setup simple without requiring extra packages.
    """
    env_path = ".env"

    if not os.path.exists(env_path):
        return

    with open(env_path, "r", encoding="utf-8") as env_file:
        for line in env_file:
            line = line.strip()

            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")

            if key and key not in os.environ:
                os.environ[key] = value


load_env_file()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "event-management-secret")


DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "port": os.environ.get("DB_PORT", "5432"),
    "dbname": os.environ.get("DB_NAME", "event_management_db"),
    "user": os.environ.get("DB_USER", "postgres"),
    "password": os.environ.get("DB_PASSWORD", ""),
}

DB_ERROR_MESSAGE = (
    "Database connection failed. Please check your PostgreSQL server and DB settings "
    "in the .env file."
)


def get_db_connection():
    """
    Create and return a PostgreSQL connection.
    Retry a few times so temporary startup timing issues do not break the app.
    """
    last_error = None

    for attempt in range(1, 4):
        try:
            return psycopg2.connect(
                host=DB_CONFIG["host"],
                port=DB_CONFIG["port"],
                dbname=DB_CONFIG["dbname"],
                user=DB_CONFIG["user"],
                password=DB_CONFIG["password"],
                cursor_factory=RealDictCursor,
            )
        except OperationalError as exc:
            last_error = exc
            print(f"Database connection attempt {attempt} failed: {exc}")

            if attempt < 3:
                time.sleep(2)

    raise OperationalError(last_error)


def fetch_all_events():
    """Fetch all events with organizer and venue details."""
    query = """
        SELECT
            e.event_id,
            e.event_name,
            e.event_type,
            e.event_date,
            o.organizer_name,
            v.venue_name,
            v.location
        FROM Event e
        JOIN Organizer o ON e.organizer_id = o.organizer_id
        JOIN Venue v ON e.venue_id = v.venue_id
        ORDER BY e.event_date, e.event_id;
    """

    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                return cur.fetchall()
    except OperationalError:
        raise


def flash_db_error():
    """Show a clean database error message on the UI."""
    flash(DB_ERROR_MESSAGE, "error")


@app.route("/")
def index():
    """Show all events on the home page."""
    try:
        events = fetch_all_events()
    except OperationalError:
        events = []
        flash_db_error()
    except Exception as exc:
        events = []
        print(f"Unexpected error while loading events: {exc}")
        flash("Something went wrong while loading events.", "error")

    return render_template("index.html", events=events)


@app.route("/add_event", methods=["GET", "POST"])
def add_event():
    """Add a new event."""
    if request.method == "POST":
        event_name = request.form["event_name"].strip()
        event_type = request.form["event_type"].strip()
        event_date = request.form["event_date"]
        organizer_id = request.form["organizer_id"]
        venue_id = request.form["venue_id"]

        insert_query = """
            INSERT INTO Event (event_name, event_type, event_date, organizer_id, venue_id)
            VALUES (%s, %s, %s, %s, %s);
        """

        try:
            with get_db_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        insert_query,
                        (event_name, event_type, event_date, organizer_id, venue_id),
                    )
                conn.commit()
            flash("Event added successfully.", "success")
            return redirect(url_for("index"))
        except OperationalError:
            flash_db_error()
        except Exception as exc:
            print(f"Unexpected error while adding event: {exc}")
            flash("Unable to add event right now.", "error")

    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT organizer_id, organizer_name FROM Organizer ORDER BY organizer_name;"
                )
                organizers = cur.fetchall()

                cur.execute("SELECT venue_id, venue_name, location FROM Venue ORDER BY venue_name;")
                venues = cur.fetchall()
    except OperationalError:
        organizers = []
        venues = []
        flash_db_error()
    except Exception as exc:
        organizers = []
        venues = []
        print(f"Unexpected error while loading add-event data: {exc}")
        flash("Unable to load organizer and venue data.", "error")

    return render_template(
        "add_event.html",
        organizers=organizers,
        venues=venues,
        today=date.today().isoformat(),
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register a participant for an event and prevent duplicate registration."""
    if request.method == "POST":
        participant_name = request.form["participant_name"].strip()
        email = request.form["email"].strip()
        phone = request.form["phone"].strip()
        event_id = request.form["event_id"]
        payment_status = request.form["payment_status"]

        try:
            with get_db_connection() as conn:
                with conn.cursor() as cur:
                    # Reuse participant by email if already present, otherwise insert a new one.
                    cur.execute(
                        """
                        SELECT participant_id
                        FROM Participant
                        WHERE email = %s;
                        """,
                        (email,),
                    )
                    participant = cur.fetchone()

                    if participant:
                        participant_id = participant["participant_id"]
                    else:
                        cur.execute(
                            """
                            INSERT INTO Participant (participant_name, email, phone)
                            VALUES (%s, %s, %s)
                            RETURNING participant_id;
                            """,
                            (participant_name, email, phone),
                        )
                        participant_id = cur.fetchone()["participant_id"]

                    # Prevent duplicate registration for the same event.
                    cur.execute(
                        """
                        SELECT register_id
                        FROM Registration
                        WHERE event_id = %s AND participant_id = %s;
                        """,
                        (event_id, participant_id),
                    )
                    existing_registration = cur.fetchone()

                    if existing_registration:
                        flash("This participant is already registered for the selected event.", "error")
                        return redirect(url_for("register"))

                    cur.execute(
                        """
                        INSERT INTO Registration (event_id, participant_id, registration_date, payment_status)
                        VALUES (%s, %s, CURRENT_DATE, %s);
                        """,
                        (event_id, participant_id, payment_status),
                    )

                conn.commit()

            flash("Participant registered successfully.", "success")
            return redirect(url_for("registrations"))
        except OperationalError:
            flash_db_error()
        except Exception as exc:
            print(f"Unexpected error while registering participant: {exc}")
            flash("Unable to register participant right now.", "error")

    try:
        events = fetch_all_events()
    except OperationalError:
        events = []
        flash_db_error()
    except Exception as exc:
        events = []
        print(f"Unexpected error while loading registration page events: {exc}")
        flash("Unable to load events for registration.", "error")

    return render_template("register.html", events=events)


@app.route("/registrations")
def registrations():
    """Show all event registrations."""
    query = """
        SELECT
            r.register_id,
            e.event_name,
            p.participant_name,
            p.email,
            p.phone,
            r.registration_date,
            r.payment_status
        FROM Registration r
        JOIN Event e ON r.event_id = e.event_id
        JOIN Participant p ON r.participant_id = p.participant_id
        ORDER BY r.registration_date DESC, r.register_id DESC;
    """

    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                registrations_list = cur.fetchall()
    except OperationalError:
        registrations_list = []
        flash_db_error()
    except Exception as exc:
        registrations_list = []
        print(f"Unexpected error while loading registrations: {exc}")
        flash("Unable to load registrations right now.", "error")

    return render_template("registrations.html", registrations=registrations_list)


if __name__ == "__main__":
    app.run(debug=True)
