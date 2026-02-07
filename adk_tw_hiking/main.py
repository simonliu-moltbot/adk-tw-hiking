import asyncio
import os
import sys
from dotenv import load_dotenv

# Ensure we can import from src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from adk_tw_hiking.agent import agent

async def main():
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in environment variables.")
        print("Please set it in .env or export it.")

    print("🏔️ Taiwan Hiking Agent (台灣步道嚮導) - Type 'exit' to quit")
    print("-------------------------------------------------------------")
    
    # Create a chat session
    # Assuming LlmAgent has start_chat method or similar
    # If not, we might need to use client directly, but LlmAgent wraps it.
    try:
        chat = agent.start_chat()
    except AttributeError:
        # Fallback if start_chat is not available on agent object directly
        # It might be agent.client.chats.create(...)
        print("Warning: agent.start_chat() not found. Using direct run.")
        chat = None

    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit", "bye"]:
                break
                
            if chat:
                # Async send message if supported, else sync
                if asyncio.iscoroutinefunction(chat.send_message):
                    response = await chat.send_message(user_input)
                else:
                    response = chat.send_message(user_input)
                print(f"Agent: {response.text}")
            else:
                # Fallback to run/generate_content
                response = agent.generate_content(user_input)
                print(f"Agent: {response.text}")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
