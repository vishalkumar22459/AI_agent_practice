from google.adk.agents.llm_agent import Agent

# Mock tool implementation
def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    return {"status": "success", "city": city, "time": "10:30 AM"}

def greet_user(name: str) -> dict:
    """Greets the user by name."""
    return {"status": "success", "message": f"Hello, {name}!"}

root_agent = Agent(
    model='gemini-2.5-flash-lite',
    name='root_agent',
    description="Tells the current time in a specified city.",
    instruction="You are a helpful assistant that tells the current time in cities. Use the 'get_current_time' tool for this purpose.",
    tools=[get_current_time, greet_user],
)