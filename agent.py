import json
import os
from pyexpat.errors import messages
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

# model  = ChatOpenAI( model="gemini-3.5-flash-lite",
#     temperature=0.1,
#     api_key=os.environ["GEMINI_API_KEY"],
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",)

PRICES = {"shoes": 799, "hat": 399, "bag": 1420, "shorts": 1299, "pants": 1699}

def get_price(item):
    print(f"tool called: get_price({item})")
    return f"₹{PRICES.get(item.lower(), 'unknown')}"

tools = [{
    "type": "function",                                      # ①
    "function": {
        "name": "get_price",                                 # ②
        "description": "Get the price of a shop item the user asks about.",  # ③
        "parameters": {                                       # ④
            "type": "object",
            "properties": {"item": {"type": "string", "description": "the item name"}},
            "required": ["item"],
        },
    },
}]

def agent(user_message):
    messages = [{"role": "user", "content": user_message}]
    client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
    response = client.chat.completions.create(          # ① send message + tools menu
        model="gemini-3.5-flash-lite", messages=messages, tools=tools)
    msg = response.choices[0].message

    if msg.tool_calls:                                  # ② did it ask for a tool?
        messages.append(msg)
        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)  # ③ read its request, run it
            result = get_price(args["item"])
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
        response = client.chat.completions.create(      # ④ send it all back → nice answer
            model="gemini-3.5-flash-lite", messages=messages)
        msg = response.choices[0].message

    return msg.content

if __name__ == "__main__":
    print(agent("How much are the hat?"))
    print(agent("Is the hat cheaper than the shorts?"))
    print(agent("Hi! What can you help with?"))