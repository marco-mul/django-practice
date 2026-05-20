from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from .models import ToDoList, ToDoItem
from .forms import CreateNewList

# Create your views here.

def home(response):
    return render(response, "thisismynewapp/home.html", {"name": "test"}) # This line renders the home.html template located in the thisismynewapp/templates/thisismynewapp/ directory. The empty dictionary {} is used to pass any context variables to the template, but in this case, there are none.

def index(response, id):
    ls = ToDoList.objects.get(id=id) # This line retrieves a ToDoList object from the database with the specified id. The get method is used to retrieve a single object that matches the given criteria (in this case, the id). If no object is found, it will raise a DoesNotExist exception. If multiple objects are found, it will raise a MultipleObjectsReturned exception.
    
    if ls in response.user.todolist_set.all(): # This line checks if the retrieved ToDoList (ls) is associated with the currently authenticated user (response.user). The todolist_set attribute is a reverse relation that allows access to all ToDoList objects that are associated with the User through a foreign key relationship. The all() method retrieves all related ToDoList objects as a queryset, and the in operator checks if ls is present in that queryset.

        if response.method == "POST": # This line checks if the HTTP method of the incoming request is POST. If it is, it means that the form has been submitted and the server should process the form data. If it is not a POST request, it means that the user is accessing the page for the first time or refreshing it, and the server should display the existing list items.
            if response.POST.get("save"): # This line checks if the "save" button was clicked in the submitted form. The get method is used to retrieve the value of the "save" key from the POST data. If the "save" button was clicked, it will return a non-empty value (e.g., "Save"), which evaluates to True in a boolean context.
                for item in ls.todoitem_set.all(): # This line iterates over all ToDoItem objects related to the retrieved ToDoList (ls). The todoitem_set attribute is a reverse relation that allows access to all ToDoItem objects that are associated with the ToDoList through a foreign key relationship. The all() method retrieves all related ToDoItem objects as a queryset.
                    if response.POST.get("c" + str(item.id)) == "clicked": # This line checks if a checkbox corresponding to a specific ToDoItem was checked in the submitted form. The get method is used to retrieve the value of a checkbox input with a name attribute formatted as "c" followed by the item's id (e.g., "c1", "c2", etc.). If the checkbox was checked, it will return "clicked", which evaluates to True in a boolean context.
                        item.complete = True # This line sets the complete attribute of the ToDoItem object to True, indicating that the item has been marked as complete.
                    else:
                        item.complete = False # This line sets the complete attribute of the ToDoItem object to False, indicating that the item has not been marked as complete.
                    item.save() # This line saves any changes made to the ToDoItem object back to the database. The save method is used to persist changes to an existing object or create a new object in the database.

            elif response.POST.get("newItem"): # This line checks if the "newItem" button was clicked in the submitted form. The get method is used to retrieve the value of the "newItem" key from the POST data. If the "newItem" button was clicked, it will return a non-empty value (e.g., "Add Item"), which evaluates to True in a boolean context.
                txt = response.POST.get("new") # This line retrieves the value of the "new" key from the POST data, which is expected to be the text input for a new to-do item. The get method is used to retrieve the value of the "new" key from the POST data submitted by the user.
                if len(txt) > 2: # This line checks if the length of the retrieved text (txt) is greater than 2 characters. This is likely a validation step to ensure that the new to-do item has a meaningful name before it is added to the list.
                    ls.todoitem_set.create(text=txt, complete=False) # This line creates a new ToDoItem object related to the ToDoList (ls) with the specified text and complete status. The create method is used to create and save a new object in one step. The text attribute is set to the value retrieved from the form, and the complete attribute is set to False, indicating that the new item is not yet marked as complete.
            else:
                print("Invalid")    
        return render(response, "thisismynewapp/list.html", {"ls": ls}) # This line renders the list.html template located in the thisismynewapp/templates/thisismynewapp/ directory. The dictionary {"ls": ls} is used to pass the retrieved ToDoList object (ls) to the template, allowing it to be accessed and displayed within the template.
    return render(response, "thisismynewapp/view.html", {}) # If the retrieved ToDoList (ls) is not associated with the currently authenticated user, this line renders the view.html template located in the thisismynewapp/templates/thisismynewapp/ directory. The empty dictionary {} is used to pass any context variables to the template, but in this case, there are none.

def create(response):
    # response.user # Allows to accesses the user attribute of the response object, and then make any type of checks on it, such as checking if the user is authenticated or has specific permissions. This can be useful for implementing user-specific functionality or restricting access to certain views based on the user's authentication status.
    if response.method == "POST": # This line checks if the HTTP method of the incoming request is POST. If it is, it means that the form has been submitted and the server should process the form data. If it is not a POST request, it means that the user is accessing the page for the first time or refreshing it, and the server should display an empty form.
        form = CreateNewList(response.POST) # This line creates an instance of the CreateNewList form using the data submitted in the POST request. The response.POST dictionary contains the form data submitted by the user.
        if form.is_valid(): # This line checks if the form data is valid according to the validation rules defined in the CreateNewList form class. If the form is valid, it means that all required fields are filled out correctly and any custom validation rules are satisfied.
            n = form.cleaned_data["name"] # This line retrieves the cleaned data for the "name" field from the form. The cleaned_data attribute is a dictionary that contains the validated and cleaned data from the form fields. In this case, it retrieves the value entered by the user in the "name" field of the form.
            t = response.user.todolist_set.create(name=n) # This line creates a new ToDoList object related to the currently authenticated user (response.user) with the specified name. The todolist_set attribute is a reverse relation that allows access to all ToDoList objects that are associated with the User through a foreign key relationship. The create method is used to create and save a new object in one step. The name attribute of the new ToDoList is set to the value retrieved from the form.
            # the below line was used to create a list, but now we want to save it to a specific user
            # t = ToDoList(name=n) # This line creates a new instance of the ToDoList model with the name set to the value retrieved from the form. The ToDoList model is likely defined in the models.py file and represents a database table for storing to-do lists.
            t.save() # This line saves the newly created ToDoList instance to the database. The save method is used to persist the object to the database, allowing it to be retrieved and displayed later.
        
        return HttpResponseRedirect("/%i" % t.id) # This line redirects the user to a new URL after successfully processing the form. The HttpResponseRedirect function is used to send an HTTP redirect response to the client, instructing it to navigate to the specified URL. In this case, it redirects to a URL that includes the id of the newly created ToDoList instance (t.id), allowing the user to view the details of the newly created list.
    
    else:
        form = CreateNewList() # This line creates an instance of the CreateNewList form defined in the forms.py file. This form will be used to render the form fields in the create.html template and handle form submissions.
    return render(response, "thisismynewapp/create.html", {"form": form}) # This line renders the create.html template located in the thisismynewapp/templates/thisismynewapp/ directory. The empty dictionary {} is used to pass any context variables to the template, but in this case, there are none.

def view(response):
    return render(response, "thisismynewapp/view.html", {}) # This line renders the view.html template located in the thisismynewapp/templates/thisismynewapp/ directory. The empty dictionary {} is used to pass any context variables to the template, but in this case, there are none.