from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('<str:collection_name>/insert/', views.insert_documents, name='insert-documents'),
    path('<str:collection_name>/list/', views.list_collection, name='list-collection'),
    path('<str:collection_name>/find/', views.find_examples, name='find-examples'),
    path('<str:collection_name>/<str:objectid>/', views.update_object, name='update-object'),
    path('<str:collection_name>/<str:objectid>/delete/', views.delete_object, name='delete-object'),
]