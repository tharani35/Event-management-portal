-- Create database tables for the Event Management System.

CREATE TABLE IF NOT EXISTS Organizer (
    organizer_id SERIAL PRIMARY KEY,
    organizer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    contact_no VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS Venue (
    venue_id SERIAL PRIMARY KEY,
    venue_name VARCHAR(100) NOT NULL,
    location VARCHAR(150) NOT NULL,
    capacity INTEGER NOT NULL CHECK (capacity > 0)
);

CREATE TABLE IF NOT EXISTS Event (
    event_id SERIAL PRIMARY KEY,
    event_name VARCHAR(150) NOT NULL,
    event_type VARCHAR(100) NOT NULL,
    event_date DATE NOT NULL,
    organizer_id INTEGER NOT NULL,
    venue_id INTEGER NOT NULL,
    CONSTRAINT fk_event_organizer
        FOREIGN KEY (organizer_id)
        REFERENCES Organizer (organizer_id)
        ON DELETE RESTRICT,
    CONSTRAINT fk_event_venue
        FOREIGN KEY (venue_id)
        REFERENCES Venue (venue_id)
        ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS Participant (
    participant_id SERIAL PRIMARY KEY,
    participant_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS Registration (
    register_id SERIAL PRIMARY KEY,
    event_id INTEGER NOT NULL,
    participant_id INTEGER NOT NULL,
    registration_date DATE NOT NULL DEFAULT CURRENT_DATE,
    payment_status VARCHAR(20) NOT NULL CHECK (payment_status IN ('Paid', 'Pending')),
    CONSTRAINT fk_registration_event
        FOREIGN KEY (event_id)
        REFERENCES Event (event_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_registration_participant
        FOREIGN KEY (participant_id)
        REFERENCES Participant (participant_id)
        ON DELETE CASCADE,
    CONSTRAINT unique_event_participant UNIQUE (event_id, participant_id)
);
