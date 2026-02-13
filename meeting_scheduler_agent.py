import dateparser
import re
from datetime import datetime, timedelta
import openai

# 🔐 Add your OpenAI API Key here
openai.api_key = "YOUR_OPENAI_API_KEY"


class SmartAIMeetingAgent:
    def __init__(self):
        self.meetings = {}

    # ==========================
    # Conflict Detection
    # ==========================
    def check_conflict(self, new_time):
        for meeting in self.meetings.values():
            existing = meeting["datetime"]

            # Assume 1-hour meetings
            if abs((existing - new_time).total_seconds()) < 3600:
                return meeting["title"]
        return None

    # ==========================
    # AI Title Generator
    # ==========================
    def generate_title(self, user_input):
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Generate a short professional meeting title."},
                    {"role": "user", "content": user_input}
                ]
            )
            return response['choices'][0]['message']['content'].strip()
        except:
            return "General Meeting"

    # ==========================
    # Delete Meeting
    # ==========================
    def delete_meeting(self, user_input):
        text = user_input.lower()

        for key in list(self.meetings.keys()):
            if key in text:
                del self.meetings[key]
                return f"🗑 Meeting '{key}' deleted successfully."

        return "❌ Meeting not found."

    # ==========================
    # Main Processor
    # ==========================
    def process(self, user_input):

        text = user_input.lower()

        # DELETE
        if any(w in text for w in ["delete", "cancel", "remove"]):
            return self.delete_meeting(user_input)

        # Extract datetime
        dt = dateparser.parse(user_input, settings={"PREFER_DATES_FROM": "future"})

        if not dt:
            return "🤖 Please provide valid date and time."

        if dt.hour == 0:
            return "🤖 Please specify time."

        # Conflict detection
        conflict = self.check_conflict(dt)
        if conflict:
            return f"⚠ You already have a meeting '{conflict}' around that time. Please choose another slot."

        # AI title generation
        title = self.generate_title(user_input)

        # Save meeting
        self.meetings[title.lower()] = {
            "title": title,
            "datetime": dt
        }

        # Natural confirmation
        return f"""
✅ Your meeting is confirmed!

📌 Title: {title}
📅 Date: {dt.strftime('%d %b %Y')}
⏰ Time: {dt.strftime('%I:%M %p')}

Have a productive meeting! 🚀
"""

# ==========================
# Run Chat
# ==========================

agent = SmartAIMeetingAgent()

while True:
    user = input("You: ")
    if user.lower() in ["exit", "quit"]:
        break
    print(agent.process(user))
