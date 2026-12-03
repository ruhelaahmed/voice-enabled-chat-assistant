# db_handler.py

import os
import datetime
from pymongo import MongoClient
from datetime import datetime, timezone
from dotenv import load_dotenv

load_dotenv()

# MongoDB connection
MONGO_URI = os.getenv("MONGODB_URI")
client = MongoClient(MONGO_URI)
db = client["restaurant_ai"]  # Database
orders_collection = db["orders"]  # Collection


def save_order(restaurant_id, customer_number, transcript, llm_response, order_items):
    """
    Save the customer order to MongoDB.
    """
    utc_now = datetime.now(timezone.utc) # Get current UTC time

    # Create the order and save it to the database
    order_doc = {
        "restaurant_id": restaurant_id,
        "customer_number": customer_number,
        "transcript": transcript,
        "llm_response": llm_response,
        "order_items": order_items,
        "timestamp": utc_now
    }

    result = orders_collection.insert_one(order_doc)
    print(f" Order saved with ID: {result.inserted_id}")
    return result.inserted_id

# test the function to save an order
# save_order("restaurant_123", "+1234567890", "I'd like a burger and fries.", "Your order is a burger and fries.", ["burger", "fries"])


def delete_order(order_id):
    """
    Delete an order from MongoDB using the order ID.
    """
    from bson.objectid import ObjectId  # Import ObjectId to handle MongoDB ObjectId

    try:
        result = orders_collection.delete_one({"_id": ObjectId(order_id)})
        if result.deleted_count > 0:
            print(f"Order with ID {order_id} has been deleted.")
            return True
        else:
            print(f"No order found with ID {order_id}.")
            return False
    except Exception as e:
        print(f"An error occurred while deleting the order: {e}")
        return False

# test the function to delete an order
# delete_order('6811f82f8bff98bb81ed54bc')

