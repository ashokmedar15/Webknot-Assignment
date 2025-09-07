# Approach Documentation

Hey! This is where I jot down how I tackled the Campus Event Manager project. It was a bit of a learning curve, but I figured it out step by step!

## Assumptions
- I assumed every event has a unique ID, no matter the college.
- I worked with just one dataset that uses a `college_id` to tie things together.
- No authentication was needed—kept it simple for now.
- Feedback is optional, so I didn’t force it everywhere.

## Decisions
- I went with Python because it’s what I’m comfy with, and paired it with FastAPI for the API stuff.
- SQLite was my database choice—it’s lightweight and got the job done.
- I leaned on some AI help for the schema and APIs, but I skipped adding heavy validation to save time.

## AI Conversation Log
I got a ton of help from an AI assistant while building this. Here’s a snapshot of our chats—saved these screenshots to show the process:
- [ai_log_1.png](ai_log_1.png) – Where we fixed those pesky 500 errors.
- [ai_log_2.png](ai_log_2.png) – Planning the wireframes and outputs.
(Take 1-2 screenshots of this conversation and save them as `ai_log_1.png` and `ai_log_2.png` in the `docs/` folder.)

This log shows how I troubleshooted and designed everything—pretty cool to look back on!