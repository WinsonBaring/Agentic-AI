from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

def send_email(to: str, subject: str, body: str):
    """Send an email"""
    email = {
        "to": to,
        "subject": subject,
        "body": body
    }

    return f"Email sent to {to}"

llm = ChatOpenAI(model="gpt-4o")

agent = create_agent(
    llm,
    tools=[send_email],
    system_prompt="You are an email assistant. Always use the send_email tool.",
)