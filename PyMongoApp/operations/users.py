from PyMongoApp.get_mongodb import get_database
from bson import ObjectId

DB = get_database()
COL = DB["users"]


# User-related find operations
def find_by_id(user_id):                 return COL.find_one({"_id": ObjectId(user_id)})
def find_under_18():                     return list(COL.find({"age": {"$lt": 18}}))
def find_by_name(name):                  return list(COL.find({"name": {"$regex": name}}))
def find_by_age_range(min_age, max_age): return list(COL.find({"age": {"$gte": min_age, "$lte": max_age}}))
def find_by_email_domain(domain):        return list(COL.find({"email": {"$regex": f"@{domain}$"}}))
def find_active_users(is_active):        return list(COL.find({"is_active": bool(is_active)}))
def find_by_city(city):                  return list(COL.find({"city": city}))


# User-related update operations
def update_user_email(name, new_email):
    return COL.update_one({"name": name}, {"$set": {"email": new_email}})
def update_user_city(name, new_city):
    return COL.update_one({"name": name}, {"$set": {"city": new_city}})
def update_user_loyalty_points(name, points):
    return COL.update_one({"name": name}, {"$set": {"loyalty_points": points}})
def activate_user_in_city(city):
    return COL.update_many({"city": city}, {"$set": {"is_active": True}})
def deactivate_user_in_city(city):
    return COL.update_many({"city": city}, {"$set": {"is_active": False}})
def add_loyalty_points_to_users_over_18(points):
    return COL.update_many({"age": {"$gt": 18}}, {"$inc": {"loyalty_points": points}})


# User-related delete operations
def delete_by_id(user_id):
    return COL.delete_one({"_id": ObjectId(user_id)})
def delete_user_by_name(name):
    return COL.delete_one({"name": name})
def delete_users_by_city(city):
    return COL.delete_many({"city": city})
def delete_inactive_users():
    return COL.delete_many({"is_active": False})