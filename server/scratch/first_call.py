# server/scratch/<name>.py
# Run from the server/ folder with:  python -m scratch.<name>
import asyncio
import sys

from dotenv import load_dotenv

from llm import send_message

load_dotenv()


async def main():
    bare_prompt = ""
    bare_reply = await asyncio.wait_for(send_message(
        system= bare_prompt,
        messages= [{"role":"user", "content":"What tools do you have for cutting tile?"}],
        ), timeout=3000)
    print("Bare response: ", bare_reply["content"])

    scoped_prompt = "You are the Neighbourhood Tool Library's assistant. You help people with questions about tools in stock. Be blunt and keep it to two to three sentences"
    scoped_reply = await asyncio.wait_for(send_message(
        system= scoped_prompt,
        messages= [{"role":"user", "content":"What tools do you have for cutting tile?"}],
        ), timeout=3000)
    print("Scoped response: ", scoped_reply["content"])

    honest_prompt = scoped_prompt + "You do not know any information on the tools available and you will not make up any information. You will instead redirect them to where they need to look"
    honest_reply = await asyncio.wait_for(send_message(
        system= honest_prompt,
        messages= [{"role":"user", "content":"What tools do you have for cutting tile?"}],
        ), timeout=3000)
    print("Honest response: ", honest_reply["content"])


try:
    asyncio.run(main())
except Exception as err:
    print(err)
    sys.exit(1)