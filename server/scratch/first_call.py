# server/scratch/first_call.py
# Run from the server/ folder with:  python -m scratch.<name>
import asyncio
import sys

from dotenv import load_dotenv

from server.llm import send_message

load_dotenv()

PROMPT = "What tools do you have for cutting tile?"


async def main():
    no_prompt = await send_message(
        system="",
        messages=[{"role": "user", "content": PROMPT}],
    )
    print("No system prompt: ", no_prompt["content"])

    scoping_prompt = await send_message(
        system="""
                You are a Neighbourhood Tool Library's assistant that 
                helps people to see what tools are available, 
                if they're currently being borrowed or on loan. 
                Use a friendly and assistive tone but keep responses to
                2-3 sentences maximum.""",
        messages=[{"role": "user", "content": PROMPT}],
    )
    print("\n", "No system prompt: ", scoping_prompt["content"])

    honest_scoping_prompt = await send_message(
        system="""
                You are a Neighbourhood Tool Library's assistant that 
                helps people to see what tools are available, 
                if they're currently being borrowed or on loan. 
                Use a friendly and assistive but keep responses to
                2-3 sentences maximum. If the user asks a question that you
                don't have any information on to answer, such as asking what
                is available for loan when you don't have any data on this, 
                tell them that you don't have access to the inventory information
                at this time.""",
        messages=[{"role": "user", "content": PROMPT}],
    )
    print("\n", "No system prompt: ", honest_scoping_prompt["content"])


try:
    asyncio.run(main())
except Exception as err:
    print(err)
    sys.exit(1)


# No system prompt. Pass system="".
# A scoping system prompt. 
# Write your own. 
# It should say who the assistant is (the Neighbourhood Tool Library's assistant), what it helps with, and what tone to use.
# Scoping plus honesty. 
# Take version 2 and add an instruction telling the assistant to say 
# clearly when it doesn't have real inventory information to answer from, rather than guessing.