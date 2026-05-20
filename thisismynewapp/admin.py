from django.contrib import admin
from .models import ToDoList, ToDoItem
admin.site.register(ToDoList) # This line registers the ToDoList model with the Django admin site, allowing you to manage ToDoList objects through the admin interface.
admin.site.register(ToDoItem) # This line registers the ToDoItem model with the Django admin site, allowing you to manage ToDoItem objects through the admin interface.
# Register your models here.

