from llm import client, MODEL
from tools import TOOLS, execute_tool

messages = [
    {
        "role": "system",
        "content": "You are a company research assistant."
    },
    {
        "role": "user",
        "content": "Search Wikipedia for Tesla company."
    }
]

response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    tools=TOOLS,
    tool_choice="auto"
)

message = response.choices[0].message

print("\nAssistant content:")
print(message.content)

print("\nRequested tool calls:")

if message.tool_calls:

    for tool_call in message.tool_calls:

        print("Tool ID:", tool_call.id)

        print("Function:", tool_call.function.name)

        print("Arguments:", tool_call.function.arguments)
        
        result = execute_tool(tool_call)

        print("\nTool execution result:")

        print(result)
else:

    print("No tool calls requested.")