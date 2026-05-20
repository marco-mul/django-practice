from django import forms
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User # This line imports the built-in User model from Django's authentication system, which is used to create and manage user accounts in the application.

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True) # This line adds an email field to the registration form, which is required for users to provide their email address during registration.

    class Meta:
        model = User # This line specifies that the form will be based on the built-in User model provided by Django, which includes fields for username, email, password, and other user-related information.
        fields = ["username", "email", "password1", "password2"] # This line specifies the fields that will be included in the registration form and their order.
