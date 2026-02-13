# 🧠 AI Meeting Scheduler Agent

An intelligent AI-powered meeting scheduler built using Python and Generative AI concepts.

This project demonstrates how to build a stateful AI agent that understands natural language, detects scheduling conflicts, generates professional meeting titles using LLMs, and provides human-like confirmations.

---

# 🚀 Project Overview

The AI Meeting Scheduler Agent allows users to:

- Schedule meetings using natural language
- Detect time conflicts automatically
- Generate professional meeting titles using AI
- Delete meetings
- Receive natural conversational confirmations
- Handle flexible prompt order

This project showcases applied Generative AI concepts including:

- Intent detection
- Entity extraction
- Conflict resolution
- LLM integration
- Conversational memory handling

---

# ✨ Features

## ✅ Natural Language Scheduling
Users can enter prompts in flexible format:

Schedule meeting on 24 Feb 2026 at 5pm about budget planning


## ✅ Conflict Detection
Automatically prevents overlapping meetings (1-hour duration assumed).

Example:


⚠ You already have a meeting around that time.


## ✅ AI-Generated Titles
If the user provides context, the system generates a professional meeting title using OpenAI.

Input:


Discuss quarterly revenue analysis


Generated title:


Quarterly Revenue Analysis Meeting


## ✅ Delete Meetings


delete budget meeting


## ✅ Human-Friendly Confirmation
Instead of technical timestamps, responses are formatted clearly:



✅ Your meeting is confirmed!

📌 Title: Budget Planning Meeting
📅 Date: 24 Feb 2026
⏰ Time: 05:00 PM
