# Chapter 01 — Your First ADK Agent

This chapter builds the simplest possible agent using Google's Agent Development Kit (ADK). It registers two mock tools (`get_current_time` and `greet_user`) and wires them to a Gemini model so the agent can decide which tool to call based on the user's message.

## What it does

- `get_current_time(city)` — returns a hardcoded time for a given city (mock, no real API call)
- `greet_user(name)` — returns a greeting for a given name
- `root_agent` — an ADK `Agent` backed by `gemini-2.5-flash-lite` that routes user requests to the appropriate tool

## Prerequisites

- Python 3.9+
- Google ADK installed: `pip install google-adk`
- A `.env` file in this directory with your Gemini API key:
  ```
  GOOGLE_API_KEY=your_key_here
  ```

## How to run

From the repo root, use the ADK CLI to launch the agent in your terminal:

```bash
adk run chapter-01
```

Or to open the ADK web UI:

```bash
adk web
```

Then select `root_agent` from the dropdown and start chatting — try prompts like:
- "What time is it in Tokyo?"
- "Greet me, my name is Vishal."
