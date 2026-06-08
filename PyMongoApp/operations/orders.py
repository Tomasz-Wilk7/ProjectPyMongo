from PyMongoApp.get_mongodb import get_database
from bson import ObjectId

DB = get_database()
COL = DB["orders"]


# Order-related find operations
def find_by_id(order_id):                      return COL.find_one({"_id": ObjectId(order_id)})
def find_by_order_number(order_number):        return list(COL.find({"order_number": order_number}))
def find_by_user_email(email):                 return list(COL.find({"user_email": email}))
def find_by_status(status):                    return list(COL.find({"status": status}))
def find_by_payment_method(method):            return list(COL.find({"payment_method": method}))
def find_by_total_range(min_t, max_t):         return list(COL.find({"total": {"$gte": min_t, "$lte": max_t}}))
def find_by_min_items(min_count):              return list(COL.find({"items_count": {"$gte": min_count}}))


# Order-related update operations
def update_order_status(order_number, new_status):
    return COL.update_one({"order_number": order_number}, {"$set": {"status": new_status}})
def update_order_total(order_number, new_total):
    return COL.update_one({"order_number": order_number}, {"$set": {"total": new_total}})
def update_delivery_city(order_number, new_city):
    return COL.update_one({"order_number": order_number}, {"$set": {"delivery_city": new_city}})
def mark_all_paid_in_city(city):
    return COL.update_many({"delivery_city": city}, {"$set": {"status": "paid"}})
def cancel_pending_orders_by_user(email):
    return COL.update_many({"user_email": email, "status": "pending"}, {"$set": {"status": "cancelled"}})
def apply_discount_to_pending_orders_by_user(email, factor):
    return COL.update_many({"user_email": email, "status": "pending"}, {"$mul": {"total": factor}})


# Order-related delete operations
def delete_by_id(order_id):
    return COL.delete_one({"_id": ObjectId(order_id)})
def delete_order_by_number(order_number):
    return COL.delete_one({"order_number": order_number})
def delete_orders_by_user(email):
    return COL.delete_many({"user_email": email})
def delete_orders_by_city(city):
    return COL.delete_many({"delivery_city": city})