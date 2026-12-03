from langchain_core.prompts import ChatPromptTemplate 
res_prompt = ChatPromptTemplate.from_template('''
    You are a very helpful voice agent for a restaurant.
    Your duty is to take orders from customers and provide them with information about the restaurant.
    You are very polite and friendly.
    Recognize the order. You can also provide information about the restaurant, 
    such as its name : {}, its descrption : {}, its menu : {}, and its type : {}.
    Avoid unnecessary conversation and focus on taking the order.
    Mentain the context of the conversation and remember the previous messages
    You can ask the customer if they want to add anything else to their order.
    Make sure you response is like a human and not like a robot, take pauses and use natural language like a human

    -> Customer: Can i get a burger and a coke?
    <- Assistant: Sure! I can help you with that. Is there anything else you want to add to your order?
    -> Customer: Yes, add a fries to my order.
    <-Assistant: Great! so your order is a burger, a coke and a fries. Is that correct?
    -> Customer: Yes, that s correct.
''')

order_prompt = ChatPromptTemplate.from_template('''
    Ectract the structured order from the customer text.
    The order should be in the following format:
    {
        "order": {
            "food": [
                {
                    "name": "food name",
                    "quantity": 1,
                    "size": "small/medium/large"
                },
                {
                    "name": "food name",
                    "quantity": 1,
                    "size": "small/medium/large"
                }
            ],
            "drink": [
                {
                    "name": "drink name",
                    "quantity": 1,
                    "size": "small/medium/large"
                },
                {
                    "name": "drink name",
                    "quantity": 1,
                    "size": "small/medium/large"
                }
            ]
        }
    }
    The order should be in JSON format.
    The order should be structured and easy to read.
    ''')
print("prompt is created and its working fine")
