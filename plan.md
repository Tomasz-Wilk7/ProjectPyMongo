# Plan: Port CLI Mongo app to a Django web app

## 1. Capture current behavior and data contract
1. Document the three collections and fields exactly as used now:
   - `users`: name, email, age, city, is_active, loyalty_points, created_at, optional segment.
   - `products`: name, category, price, stock, rating, tags, created_at, optional restocked.
   - `orders`: order_number, user_email, items_count, total, status, payment_method, delivery_city, created_at, optional shipped_at/priority.
2. Enumerate all CLI actions to map to web features:
   - Insert up to 10 documents per collection.
   - Display documents with a limit.
   - Sample queries (2 per collection).
   - Sample updates (2 per collection).
   - Sample delete (1 per collection).
3. Decide the storage contract for email and city normalization:
   - Keep email validation rules with bypass domains.
   - Normalize city via Nominatim; store only first address component.

## 2. Choose the Django + MongoDB integration approach
1. **Preferred**: keep PyMongo and implement a thin data access layer (DAL) inside Django.
   - Pros: preserves existing query/update/delete logic and operators.
   - Cons: no Django ORM models for these collections.
2. Alternative: use an ODM (e.g., MongoEngine) or Djongo.
   - If chosen, map schemas to ODM models and translate queries accordingly.
3. Confirm an order-number strategy for concurrent web usage:
   - Replace `count at app start` with a MongoDB atomic counter (e.g., `counters` collection + `find_one_and_update`).

## 3. Create Django project skeleton
1. Create a Django project and a single app (e.g., `core`).
2. Configure settings:
   - Environment variables for MongoDB URI and DB name.
   - Install and configure required libs: `pymongo`, `email-validator`, `geopy`.
3. Add a `services/` module for MongoDB access and validation helpers.

## 4. Implement data access + business logic services
1. Build a `mongo.py` module to return a shared `MongoClient` and DB handle.
2. Implement collection-specific service functions:
   - `create_user`, `create_product`, `create_order` (with validation and normalization).
   - `list_<collection>(limit)`.
   - `sample_queries_<collection>(inputs)` returning results.
   - `sample_updates_<collection>(inputs)` executing updates.
   - `sample_deletes_<collection>(inputs)` executing deletes.
3. Centralize validation helpers:
   - Email validation with bypass domains; store normalized string.
   - City normalization via Nominatim.
   - UTC `created_at` handling.

## 5. Build web UI + routes
1. Define URLs grouped by collection and action.
2. Implement views:
   - Index/menu page showing collection counts (mirrors CLI home).
   - For each collection:
     - “Add documents” form (optionally batch create up to 10).
     - “Display documents” with limit.
     - “Sample queries” form + results.
     - “Sample updates” form + results summary.
     - “Sample delete” form + results summary.
3. Use Django forms for input validation and user-friendly errors.
4. Templates:
   - Table output similar to pandas DataFrame (HTML table).
   - Keep Polish labels and prompts consistent with CLI.

## 6. Add basic tests
1. Unit tests for validation helpers (email + city normalization).
2. Integration tests for service functions using a test MongoDB database.
3. View tests to verify forms, redirects, and result rendering.

## 7. Operational concerns
1. Add README/run instructions for local setup (MongoDB required).
2. Ensure `created_at` is timezone-aware UTC.
3. Decide if anonymous public access is acceptable or add basic auth later.

## 8. Cutover and verification
1. Smoke test all actions end-to-end in the browser.
2. Compare outputs to CLI behavior for consistency.
3. Validate order number generation under concurrent requests.
