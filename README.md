# Campus Event Manager

Hey there! This is my Campus Event Manager project, built as part of the Webknot Technologies assignment. It’s a simple prototype I whipped up to help manage campus events, track registrations, mark attendance, and generate some cool reports. I had a lot of fun figuring this out, and I hope it shows! 😄

## What’s Inside?
This project lets you create colleges, events, and students, then handle registrations, attendance, and even feedback. The best part? It spits out reports like how many people signed up, attendance percentages, and who’s the most active student. It’s all powered by a backend I coded myself, and I used some APIs to make it work smoothly.

## How to Set It Up
Getting this running is pretty straightforward, but you’ll need a few things first. Here’s what I did:

**Install the Dependencies**: Make sure you’ve got Python installed, then run this in your terminal:
- pip install -r requirements.txt

(I included a `requirements.txt` file with all the packages I used, like FastAPI and SQLAlchemy.)

**Run the Server**: Open your terminal, navigate to the project folder (where `app/main.py` is), and start it with:
- uvicorn app.main:app --reload

This kicks off the server, and you should see it running at `http://127.0.0.1:8000`.

- **Check It Out**: Open your browser and go to `http://127.0.0.1:8000/docs` to play with the APIs using the Swagger UI. That’s where the magic happens!

## How to Use It
I designed this to be easy to test and explore. Here’s how I’ve been using it:

- **Add Stuff**: Use the POST endpoints to create data. For example:
- `/colleges/` to add a new college (try `{"name": "Reva University"}`).
- `/events/` to set up an event (like `{"name": "Hackathon", "type": "Workshop", "date": "2025-10-01", "college_id": 1}`).
- `/students/`, `/registrations/`, `/attendances/`, and `/feedbacks/` work the same way—just send the right JSON!

- **Get Reports**: Check out the GET endpoints under `/reports/` to see the results. Some fun ones I like:
- `/reports/top_active_students` to see who’s been the busiest.
- `/reports/event_popularity?type=Workshop` to find the hottest events.
- `/reports/attendance_percentage/1` to check how many showed up.

I tried to make sure everything links up (like college IDs matching students), but it’s a prototype, so it might need some tweaks. Feel free to experiment and see what works!

## My Thoughts
This was my first time building something like this, and I learned a ton about APIs and databases along the way. I hit a few bumps (like those pesky 500 errors!), but figuring them out with some help made it rewarding. The wireframes and screenshots in the folders show my vision for how it could look with a front-end someday.

## Next Steps
If I had more time, I’d add validation, maybe a UI, and some error handling. But for now, this is my baby, and I’m proud of it! Let me know what you think if you get to play with it.

Happy coding!  
- Medara Ashok Kumar  
September 7, 2025