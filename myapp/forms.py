from django import forms

from myapp.models import Movie,Review


class User_form(forms.Form):

    username = forms.CharField(max_length=100,widget=forms.TextInput(attrs={"class":"form-control"}))

    first_name = forms.CharField(max_length=100,widget=forms.TextInput(attrs={"class":"form-control"}))

    last_name = forms.CharField(max_length=100,widget=forms.TextInput(attrs={"class":"form-control"}))

    email = forms.EmailField(widget=forms.EmailInput(attrs={"class":"form-control"}))

    password = forms.CharField(widget=forms.PasswordInput(attrs={"class":"form-control"}))

class Login_form(forms.Form):

    username = forms.CharField(max_length=100,widget=forms.TextInput(attrs={"class":"form-control"}))

    password = forms.CharField(widget=forms.PasswordInput(attrs={"class":"form-control"}))

class Movie_form(forms.ModelForm):

    class Meta:

        model = Movie

        fields = ["movie_name","director","language","genre"]

        widgets = {
            "movie_name": forms.TextInput(attrs={"class": "form-control"}),
            "director": forms.TextInput(attrs={"class": "form-control"}),
            "language": forms.TextInput(attrs={"class": "form-control"}),
            "genre": forms.TextInput(attrs={"class": "form-control"}),
        }

class Review_form(forms.ModelForm):  
    class Meta:
        model = Review 
        fields = ["comment", "rating"] 

        widgets = {  
            "comment": forms.TextInput(attrs={"class": "form-control"}),  
            "rating": forms.NumberInput(attrs={"class": "form-control"}),
            
        }

    



