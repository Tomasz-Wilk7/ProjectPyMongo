from django import forms

class InsertUserForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100)
    email = forms.EmailField(label='Email')
    age = forms.IntegerField(label='Age', min_value=0)
    city = forms.CharField(label='City', max_length=100)
    is_active = forms.BooleanField(label='Is Active', required=False)
    loyalty_points = forms.IntegerField(label='Loyalty Points', min_value=0)

class InsertProductForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100)
    category = forms.CharField(label='Category', max_length=100)
    price = forms.DecimalField(label='Price', max_digits=10, decimal_places=2)
    stock = forms.IntegerField(label='Stock Quantity', min_value=0)
    rating = forms.DecimalField(label='Rating', max_digits=3, decimal_places=2, min_value=0, max_value=5)
    tags = forms.CharField(label='Tags (comma-separated)', required=False)

class InsertOrderForm(forms.Form):
    order_number = forms.CharField(label='Order Number', max_length=100)
    user_email = forms.EmailField(label='User Email')
    items_count = forms.IntegerField(label='Item Count', min_value=0)
    total = forms.DecimalField(label='Total Price', max_digits=10, decimal_places=2)
    status = forms.ChoiceField(label='Status', choices=[('pending', 'Pending'), ('shipped', 'Shipped'), ('delivered', 'Delivered')])
    payment_method = forms.ChoiceField(label='Payment Method', choices=[('card', 'Credit Card'), ('paypal', 'PayPal'), ('transfer', 'Bank Transfer')])
    delivery_city = forms.CharField(label='City', max_length=100)


class FindUserForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100, required=False)
    age_min = forms.IntegerField(label='Min Age', min_value=0, required=False)
    age_max = forms.IntegerField(label='Max Age', min_value=0, required=False)
    email_domain = forms.CharField(label='Email Domain', max_length=100, required=False)
    is_active = forms.NullBooleanField(label='Is Active', required=False)
    city = forms.CharField(label='City', max_length=100, required=False)

class FindProductForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100, required=False)
    category = forms.CharField(label='Category', max_length=100, required=False)
    price_min = forms.DecimalField(label='Min Price', max_digits=10, decimal_places=2, required=False)
    price_max = forms.DecimalField(label='Max Price', max_digits=10, decimal_places=2, required=False)
    rating_min = forms.DecimalField(label='Min Rating', max_digits=3, decimal_places=2, min_value=0, max_value=5, required=False)
    stock_below = forms.IntegerField(label='Stock Below', min_value=0, required=False)

class FindOrderForm(forms.Form):
    order_number = forms.CharField(label='Order Number', max_length=100, required=False)
    user_email = forms.EmailField(label='User Email', required=False)
    status = forms.ChoiceField(label='Status', choices=[('', 'Any'), ('pending', 'Pending'), ('shipped', 'Shipped'), ('delivered', 'Delivered')], required=False)
    payment_method = forms.ChoiceField(label='Payment Method', choices=[('card', 'Credit Card'), ('paypal', 'PayPal'), ('transfer', 'Bank Transfer')], required=False)
    total_min = forms.DecimalField(label='Min Total Price', max_digits=10, decimal_places=2, required=False)
    total_max = forms.DecimalField(label='Max Total Price', max_digits=10, decimal_places=2, required=False)
    items_min = forms.IntegerField(label='Min Item Count', min_value=0, required=False)