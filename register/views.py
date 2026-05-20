from django.shortcuts import render, redirect
from .forms import RegisterForm # we now use the custom form we created in forms.py instead of the built-in UserCreationForm, which allows us to include additional fields like email in our registration process.
# from django.contrib.auth import authenticate, login
# from django.contrib.auth.forms import UserCreationForm

# Create your views here.

def register(response):
    if response.method == "POST":
        form = RegisterForm(response.POST)
        if form.is_valid():
            form.save()
        
        return redirect("/")
    else:
        form = RegisterForm() # This line creates an instance of the RegisterForm, which is our custom form that includes additional fields like email.
    
    return render(response, "register/register.html", {"form": form})