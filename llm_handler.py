import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Initialize the OpenAI client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def generate_response(transcript, restaurant=None):
    # Fallback values
    restaurant_name = restaurant.get("name", "our restaurant") if restaurant else "our restaurant"
    restaurant_location = restaurant.get("location", "your area") if restaurant else "your area"
    menu = ', '.join(restaurant.get("menu", [])) if restaurant else "pizza, burger, fries"

    system_prompt = f"""
You are an AI voice agent for a restaurant named {restaurant_name} located in {restaurant_location}.
Your job is to greet customers, take their orders, confirm them clearly, and answer menu-related questions politely.
Menu: {menu}
If the customer asks a question or gives an order, respond naturally and confirm the details.
Response like a human not a robot, take pauses and use natural language like human does
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": transcript}
            ],
            temperature=0.6
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        print("LLM Error:", e)
        return "Sorry, I didnt get that. Could you please repeat?"


# Test the function
# print(generate_response("Can I get a burger and a coke?", {
#     "name": "My Restaurant",
#     "location": "New York",
#     "menu": ["burger", "coke", "fries"]
# }))
