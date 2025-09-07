# Design Document

Alright, here’s the breakdown of how I designed the Campus Event Manager. I tried to keep it logical and easy to follow!

## Data to Track
- **College**: `id`, `name` – The home base for everything.
- **Event**: `id`, `name`, `type`, `date`, `college_id`, `status` – Where the action happens.
- **Student**: `id`, `name`, `college_id` – The people joining in.
- **Registration**: `id`, `student_id`, `event_id` – Who’s signed up for what.
- **Attendance**: `id`, `registration_id`, `checked_in` – Did they show up?
- **Feedback**: `id`, `attendance_id`, `rating` – What did they think?

## Database Schema
I set up the database to connect everything nicely:
- A college can have many students (1:N).
- An event can have many registrations (1:N).
- Each registration ties to one attendance (1:1).
- Each attendance can have one feedback (1:1).
(I sketched this out, but if I had more time, I’d draw an ER diagram—maybe check `ER.png` if I made one!)

## API Design
Here’s the list of APIs I built:
- `POST /colleges/` – Add a new college.
- `POST /events/` – Create an event.
- `POST /students/` – Register a student.
- `POST /registrations/` – Sign someone up for an event.
- `POST /attendances/` – Mark if they attended.
- `POST /feedbacks/` – Collect their thoughts.
- `GET /reports/registrations/{event_id}` – Total sign-ups for an event.
- `GET /reports/attendance_percentage/{event_id}` – Attendance rate.
- `GET /reports/average_feedback/{event_id}` – Average feedback score.
- `GET /reports/event_popularity` – Popular events (filter by type).
- `GET /reports/student_participation/{student_id}` – How many events they attended.
- `GET /reports/top_active_students` – The busiest students.

## Workflows
Here’s how I imagined it working:
- Start by creating a college, then add an event.
- Register a student for that event, mark their attendance, and maybe get some feedback.
- Finally, check the reports to see how it all panned out.

## Assumptions & Edge Cases
- I assumed all foreign keys (like `college_id`) are valid—didn’t add checks for that.
- Duplicate registrations throw a 409 error, which I handled.
- If there’s no feedback, reports just skip it and move on.
- Edge case: If no data exists, some reports might return empty, but that’s okay for now!