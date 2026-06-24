from app.agent import root_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

session_service = InMemorySessionService()
session = session_service.create_session_sync(user_id="test_user", app_name="test")

runner = Runner(
    agent=root_agent,
    session_service=session_service,
    app_name="test"
)

message = types.Content(
    role="user",
    parts=[types.Part.from_text(text="帮我提交一笔2500元的差旅费报销，描述是去上海出差")]
)

print("=== Agent 开始响应 ===\n")

for event in runner.run(
    new_message=message,
    user_id="test_user",
    session_id=session.id
):
    if event.content and event.content.parts:
        for part in event.content.parts:
            if part.text:
                print(part.text)