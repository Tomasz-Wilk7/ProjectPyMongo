from datetime import datetime, timezone
from django.http import Http404
from django.shortcuts import render, redirect

from .forms import InsertUserForm, InsertOrderForm, InsertProductForm, FindUserForm, FindProductForm, FindOrderForm
from .get_mongodb import DB, serialize_documents, serialize_value
from .operations import orders, products, users
import pandas as pd

MAX_DOCUMENTS = 50
FIND_LIMIT = 50
ALLOWED_COLLECTIONS = {"users", "products", "orders"}


def get_collection_name(collection_name: str) -> str:
    name = (collection_name or "").strip()
    if name not in ALLOWED_COLLECTIONS:
        raise Http404("Collection not found.")
    return name
def index(request):
    return render(request, 'index.html')

def insert_documents(request, collection_name):
    collection = get_collection_name(collection_name)
    now = datetime.now(timezone.utc)
    context = {
        "errors": [],
        "success": False,
        "inserted_count": 0,
        "inserted_ids": [],
        "collection": collection,
    }
    if collection == "users":
        form = InsertUserForm(request.POST or None)
        context["form"] = form
        if request.method == 'POST':
            if form.is_valid():
                document = {
                    'name': form.cleaned_data['name'],
                    'email': form.cleaned_data['email'],
                    'age': form.cleaned_data['age'],
                    'city': form.cleaned_data['city'],
                    'is_active': form.cleaned_data['is_active'],
                    'loyalty_points': form.cleaned_data['loyalty_points'],
                    'created_at': now
                }
                result = DB[collection].insert_one(document)
                context["success"] = True
                context["inserted_count"] = 1
                context["inserted_ids"] = [result.inserted_id]
    elif collection == 'products':
        form = InsertProductForm(request.POST or None)
        context["form"] = form
        if request.method == 'POST':
            if form.is_valid():
                document = {
                    'name': form.cleaned_data['name'],
                    'category': form.cleaned_data['category'],
                    'price': float(form.cleaned_data['price']),
                    'stock': form.cleaned_data['stock'],
                    'rating': float(form.cleaned_data['rating']),
                    'tags': [tag.strip() for tag in form.cleaned_data['tags'].split(',') if tag.strip()],
                    'created_at': now
                }
                result = DB[collection].insert_one(document)
                context["success"] = True
                context["inserted_count"] = 1
                context["inserted_ids"] = [result.inserted_id]
    elif collection == 'orders':
        form = InsertOrderForm(request.POST or None)
        context["form"] = form
        if request.method == 'POST':
            if form.is_valid():
                document = {
                    'order_number': form.cleaned_data['order_number'],
                    'user_email': form.cleaned_data['user_email'],
                    'item_count': form.cleaned_data['item_count'],
                    'total_price': float(form.cleaned_data['total_price']),
                    'status': form.cleaned_data['status'],
                    'payment_method': form.cleaned_data['payment_method'],
                    'city': form.cleaned_data['city'],
                    'created_at': now
                }
                result = DB[collection].insert_one(document)
                context["success"] = True
                context["inserted_count"] = 1
                context["inserted_ids"] = [result.inserted_id]
    else:
        raise Http404("Collection not found.")
    return render(request, 'insert_documents.html', context)

def list_collection(request, collection_name):
    name = get_collection_name(collection_name)
    context = {
        "documents_json": None,
        "error": None,
        "collection": name,
        "limit": 10,
    }

    if request.method == 'POST':
        limit_raw = request.POST.get("limit", "").strip()
        context["limit"] = limit_raw
        try:
            if not limit_raw:
                raise ValueError("Limit must be a positive integer.")
            limit = int(limit_raw)
            if limit <= 0:
                raise ValueError("Limit must be a positive integer.")
        except (ValueError, TypeError):
            context["error"] = "Limit must be a positive integer."
            limit = context["limit"]
        finally:
            limit = int(limit_raw)
            if limit > MAX_DOCUMENTS:
                context["error"] = f"Limit cannot exceed {MAX_DOCUMENTS}."
                limit = MAX_DOCUMENTS
    else:
        limit = context["limit"]

    # Convert to list FIRST, then transform
    documents = list(DB[name].find({}).limit(limit))
    for obj in documents:
        obj["id"] = str(obj["_id"])

    context["documents_json"] = documents
    pd.set_option('display.max_rows', None)
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", None)
    print(pd.DataFrame(documents))
    return render(request, 'list_collection.html', context)

def find_examples(request, collection_name):
    name = get_collection_name(collection_name)
    context = {
        "error": None,
        "collection": name,
        'form': None,
        'result_json': dict(),
    }
    if name == "users":
        form = FindUserForm(request.POST or None)
        context["form"] = form
        if request.method == 'POST' and form.is_valid():
            under_18 = users.find_under_18()
            by_name = users.find_by_name(form.cleaned_data['name'] if form.cleaned_data['name'] else '')
            by_age_range = users.find_by_age_range(form.cleaned_data['age_min'] if form.cleaned_data["age_min"] is not None else 0, form.cleaned_data['age_max'] if form.cleaned_data["age_max"] is not None else 0)
            by_email_domain = users.find_by_email_domain(form.cleaned_data['email_domain'] if form.cleaned_data['email_domain'] else '')
            active_users = users.find_active_users(form.cleaned_data['is_active'] if form.cleaned_data['is_active'] is not None else False)
            by_city = users.find_by_city(form.cleaned_data['city'] if form.cleaned_data['city'] else '')
            context["result_json"] = {
                "under_18": serialize_documents(under_18),
                "by_name": serialize_documents(by_name),
                "by_age_range": serialize_documents(by_age_range),
                "by_email_domain": serialize_documents(by_email_domain),
                "active_users": serialize_documents(active_users) if active_users is not False else False,
                "by_city": serialize_documents(by_city),
            }
            for key, value in context["result_json"].items():
                print(f"{key}: {len(value) if isinstance(value, list) else value}")
    elif name == "products":
        form = FindProductForm(request.POST or None)
        context["form"] = form
        if request.method == 'POST' and form.is_valid():
            by_name = products.find_by_name(form.cleaned_data['name'] if form.cleaned_data['name'] else '')
            by_category = products.find_by_category(form.cleaned_data['category'] if form.cleaned_data['category'] else '')
            by_price_range = products.find_by_price_range(float(form.cleaned_data['price_min']) if form.cleaned_data['price_min'] is not None else 0, float(form.cleaned_data['price_max']) if form.cleaned_data['price_max'] is not None else 0)
            by_min_rating = products.find_by_min_rating(float(form.cleaned_data['rating_min']) if form.cleaned_data['rating_min'] is not None else 0)
            out_of_stock = products.find_out_of_stock()
            by_stock_below = products.find_by_stock_below(form.cleaned_data['stock_below'] if form.cleaned_data['stock_below'] is not None else 0)
            context["result_json"] = {
                "by_name": serialize_documents(by_name),
                "by_category": serialize_value(by_category),
                "by_price_range": serialize_documents(by_price_range),
                "by_min_rating": serialize_documents(by_min_rating),
                "out_of_stock": serialize_documents(out_of_stock),
                "by_stock_below": serialize_documents(by_stock_below),
            }
            for key, value in context["result_json"].items():
                print(f"{key}: {len(value) if isinstance(value, list) else value}")
    elif name == "orders":
        form = FindOrderForm(request.POST or None)
        context["form"] = form
        if request.method == 'POST' and form.is_valid():
            by_order_number = orders.find_by_order_number(form.cleaned_data['order_number'] if form.cleaned_data['order_number'] else '')
            by_user_email = orders.find_by_user_email(form.cleaned_data['user_email'] if form.cleaned_data['user_email'] else '')
            by_status = orders.find_by_status(form.cleaned_data['status'] if form.cleaned_data['status'] else '')
            by_payment_method = orders.find_by_payment_method(form.cleaned_data['payment_method'] if form.cleaned_data['payment_method'] else '')
            by_total_range = orders.find_by_total_range(float(form.cleaned_data['total_min']) if form.cleaned_data['total_min'] is not None else 0, float(form.cleaned_data['total_max']) if form.cleaned_data['total_max'] is not None else 0)
            by_min_items = orders.find_by_min_items(float(form.cleaned_data['items_min']) if form.cleaned_data['items_min'] is not None else 0)
            context["result_json"] = {
                "by_order_number": serialize_documents(by_order_number),
                "by_user_email": serialize_documents(by_user_email),
                "by_status": serialize_documents(by_status),
                "by_payment_method": serialize_documents(by_payment_method),
                "by_total_price_range": serialize_documents(by_total_range),
                "by_min_items": serialize_documents(by_min_items),
            }
            for key, value in context["result_json"].items():
                print(f"{key}: {len(value) if isinstance(value, list) else value}")
    return render(request, 'find_examples.html', context)

def update_object(request, collection_name, objectid):
    name = get_collection_name(collection_name)
    context = {
        "error": None,
        "collection": name,
    }

    if name == 'users':
        document = users.find_by_id(objectid)
        print(f"User before update: {document}")
        if not document:
            context['error'] = "Document not found."
            return render(request, 'update_examples.html', context)
        document['id'] = str(document['_id'])

        if request.method == 'POST':
            form = InsertUserForm(request.POST)
            if form.is_valid():
                update_doc = {
                    'name': form.cleaned_data['name'],
                    'email': form.cleaned_data['email'],
                    'age': form.cleaned_data['age'],
                    'city': form.cleaned_data['city'],
                    'is_active': form.cleaned_data['is_active'],
                    'loyalty_points': form.cleaned_data['loyalty_points'],
                }
                DB[name].update_one({"_id": document['_id']}, {"$set": update_doc})
                document.update(update_doc)
                print(f"User after update: {document}")
                return redirect('list-collection', collection_name=name)
        else:
            form = InsertUserForm(initial={
                'name': document.get('name'),
                'email': document.get('email'),
                'age': document.get('age'),
                'city': document.get('city'),
                'is_active': document.get('is_active'),
                'loyalty_points': document.get('loyalty_points'),
            })
        context['form'] = form
        context['document'] = document

    elif name == 'products':
        document = products.find_by_id(objectid)
        print(f"Product before update: {document}")
        if not document:
            context['error'] = "Document not found."
            return render(request, 'update_examples.html', context)
        document['id'] = str(document['_id'])

        if request.method == 'POST':
            form = InsertProductForm(request.POST)
            if form.is_valid():
                update_doc = {
                    'name': form.cleaned_data['name'],
                    'category': form.cleaned_data['category'],
                    'price': float(form.cleaned_data['price']),
                    'stock': form.cleaned_data['stock'],
                    'rating': float(form.cleaned_data['rating']),
                    'tags': [tag.strip() for tag in form.cleaned_data['tags'].split(',') if tag.strip()],
                }
                DB[name].update_one({"_id": document['_id']}, {"$set": update_doc})
                document.update(update_doc)
                print(f"Product after update: {document}")
                return redirect('list-collection', collection_name=name)
        else:
            form = InsertProductForm(initial={
                'name': document.get('name'),
                'category': document.get('category'),
                'price': document.get('price'),
                'stock': document.get('stock'),
                'rating': document.get('rating'),
                'tags': ', '.join(document.get('tags', [])),
            })
        context['form'] = form
        context['document'] = document

    elif name == 'orders':
        document = orders.find_by_id(objectid)
        print(f"Order before update: {document}")
        if not document:
            context['error'] = "Document not found."
            return render(request, 'update_examples.html', context)
        document['id'] = str(document['_id'])
        if request.method == 'POST':
            form = InsertOrderForm(request.POST)
            if form.is_valid():
                update_doc = {
                    'order_number': form.cleaned_data['order_number'],
                    'user_email': form.cleaned_data['user_email'],
                    'items_count': int(form.cleaned_data['items_count']),
                    'total': float(form.cleaned_data['total']),
                    'status': form.cleaned_data['status'],
                    'payment_method': form.cleaned_data['payment_method'],
                    'delivery_city': form.cleaned_data['delivery_city'],
                }
                DB[name].update_one({"_id": document['_id']}, {"$set": update_doc})
                document.update(update_doc)
                print(f"Order after update: {document}")
                return redirect('list-collection', collection_name=name)
        else:
            form = InsertOrderForm(initial={
                'order_number': document.get('order_number'),
                'user_email': document.get('user_email'),
                'items_count': document.get('items_count'),
                'total': document.get('total'),
                'status': document.get('status'),
                'payment_method': document.get('payment_method'),
                'delivery_city': document.get('delivery_city'),
            })
        context['form'] = form
        context['document'] = document

    else:
        raise Http404("Collection not found.")

    return render(request, 'update_examples.html', context)

def delete_object(request, collection_name, objectid):
    name = get_collection_name(collection_name)
    context = {
        "error": None,
        "collection": name,
    }

    if name == 'users':
        document = users.find_by_id(objectid)
        if not document:
            context['error'] = "Document not found."
            return redirect('list-collection', collection_name=name)
        users.delete_by_id(objectid)
        return redirect('list-collection', collection_name=name)

    elif name == 'products':
        document = products.find_by_id(objectid)
        if not document:
            context['error'] = "Document not found."
            return redirect('list-collection', collection_name=name)
        products.delete_by_id(objectid)
        return redirect('list-collection', collection_name=name)

    elif name == 'orders':
        document = orders.find_by_id(objectid)
        if not document:
            context['error'] = "Document not found."
            return redirect('list-collection', collection_name=name)
        document['id'] = str(document['_id'])
        orders.delete_by_id(objectid)
        return redirect('list-collection', collection_name=name)

    else:
        raise Http404("Collection not found.")
