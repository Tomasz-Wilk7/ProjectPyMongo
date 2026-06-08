from PyMongoApp.get_mongodb import get_database
from bson import ObjectId
DB = get_database()
COL = DB["products"]


# Product-related find operations
def find_by_id(product_id):                 return COL.find_one({"_id": ObjectId(product_id)})
def find_by_name(name):                     return list(COL.find({"name": {"$regex": name}}))
def find_by_category(category):             return list(COL.find({"category": category}))
def find_by_price_range(min_p, max_p):      return list(COL.find({"price": {"$gte": min_p, "$lte": max_p}}))
def find_by_min_rating(min_rating):         return list(COL.find({"rating": {"$gte": min_rating}}))
def find_out_of_stock():                    return list(COL.find({"stock": 0}))
def find_by_stock_below(threshold):         return list(COL.find({"stock": {"$lt": threshold}}))


# Product-related update operations
def update_product_price(name, new_price):
    return COL.update_one({"name": name}, {"$set": {"price": new_price}})
def update_product_stock(name, new_stock):
    return COL.update_one({"name": name}, {"$set": {"stock": new_stock}})
def update_product_rating(name, new_rating):
    return COL.update_one({"name": name}, {"$set": {"rating": new_rating}})
def add_tag_to_product(name, tag):
    return COL.update_one({"name": name}, {"$addToSet": {"tags": tag}})
def increment_stock(name, amount):
    return COL.update_one({"name": name}, {"$inc": {"stock": amount}})
def apply_discount_to_category(category, factor):
    return COL.update_many({"category": category}, {"$mul": {"price": factor}})


# Product-related delete operations
def delete_by_id(product_id):
    return COL.delete_one({"_id": ObjectId(product_id)})
def delete_product_by_name(name):
    return COL.delete_one({"name": name})
def delete_by_category(category):
    return COL.delete_many({"category": category})
def delete_out_of_stock():
    return COL.delete_many({"stock": 0})