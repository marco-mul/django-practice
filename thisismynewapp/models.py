from django.db import models
from django.contrib.auth.models import User # This line imports the built-in User model from Django's authentication system


# Create your models here.

class ToDoList(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE) # This creates a relationship between the ToDoList and the User. Each ToDoList is associated with a User. The on_delete=models.CASCADE means that if the User is deleted, all associated ToDoLists will also be deleted.
    name = models.CharField(max_length=200)

    def __str__(self): # This is a special method that tells Python how to represent this object as a string. This is useful for debugging and for displaying the object in the admin interface.
        return self.name
    
class ToDoItem(models.Model):
    text = models.CharField(max_length=300)
    complete = models.BooleanField()
    todolist = models.ForeignKey(ToDoList, on_delete=models.CASCADE) # This creates a relationship between the ToDoItem and the ToDoList. Each ToDoItem is associated with a ToDoList. The on_delete=models.CASCADE means that if the ToDoList is deleted, all associated ToDoItems will also be deleted.

    def __str__(self):
        return self.text