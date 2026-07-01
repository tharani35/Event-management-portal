-- Insert sample records for testing the Event Management System.

INSERT INTO Organizer (organizer_name, email, contact_no)
VALUES
    ('Tech Spark', 'contact@techspark.com', '9876543210'),
    ('City Events Club', 'hello@cityevents.com', '9123456780');

INSERT INTO Venue (venue_name, location, capacity)
VALUES
    ('Grand Hall', 'Downtown', 500),
    ('Open Air Arena', 'Riverside', 1000);

INSERT INTO Event (event_name, event_type, event_date, organizer_id, venue_id)
VALUES
    ('Python Workshop', 'Workshop', '2026-04-10', 1, 1),
    ('Music Fest', 'Concert', '2026-04-20', 2, 2);

INSERT INTO Participant (participant_name, email, phone)
VALUES
    ('Aman Kumar', 'aman@example.com', '9000011111'),
    ('Priya Sharma', 'priya@example.com', '9000022222');

INSERT INTO Registration (event_id, participant_id, registration_date, payment_status)
VALUES
    (1, 1, '2026-03-20', 'Paid'),
    (2, 2, '2026-03-21', 'Pending');
