import os
import argparse
import json
import sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get('OPENROUTER_API_KEY')

if api_key is None:
    raise RuntimeError('API key was not found')

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]
for _ in range(20):
    
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )

    if args.verbose:
        print(f'User prompt: {args.user_prompt}') 
        print('Prompt tokens:', response.usage.prompt_tokens)
        print('Response tokens:', response.usage.completion_tokens)
    message = response.choices[0].message
    messages.append(message)
    if message.tool_calls:
        for tool_call in message.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            ## print(f"Calling function: {tool_call.function.name}({function_args})")
            result_message = call_function(tool_call)
            messages.append(result_message)
            if not result_message['content']:
                raise Exception(f'Error: the result of tool call for {tool_call.function.name} was empty!')
            if args.verbose:
                print(f"-> {result_message['content']}")
    else:
        print('Response:\n', message.content)
        break
else:
    print("Error: maximum LLM calls reached!")
    sys.exit(1)
