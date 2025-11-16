import chainlit as cl
from agents.f1_agent import run_sync


@cl.on_message
async def on_chat_message(message: cl.Message):
    content = message.content
    data = run_sync(content)
    msg = cl.Message(content="")
    i = 0
    for output in data.split(" "):
        currMessage = output
        if i > 0:
            currMessage = f" {currMessage}"
        await msg.stream_token(currMessage)
        i = i + 1
    await msg.update()
