from django.shortcuts import render,redirect

from django.views.generic import View,CreateView,UpdateView,DeleteView,DetailView,ListView

from myapp.forms import User_form,Login_form,Movie_form,Review_form

from django.contrib.auth import authenticate,login,logout

from django.urls import reverse_lazy

from myapp.models import User,Movie,Review

from django.utils.decorators import method_decorator



# def is_user(fn):

#     def wrapper(request,**kwargs):

#         id = kwargs.get("pk")

#         obj = Movie.objects.get(id=id)

#         if obj.user_id == request.user :

#             return fn(request,**kwargs)
        
#         else :

#             return redirect("login")
        
#     return wrapper

class Registration(View):

    def get(self,request):

        form = User_form

        return render(request,"register.html",{"form":form})
    
    def post(self,request):

        form = User_form(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            User.objects.create_user(**form.cleaned_data)

        

            return redirect("login")
        

class Login(View):

    def get(self,request):

        form = Login_form

        return render(request,"login.html",{"form":form})
    
    def post (self,request):

        form = Login_form(request.POST)

        if form.is_valid():

            user_name = form.cleaned_data.get("username")

            password = form.cleaned_data.get("password")

            user = authenticate(request,username=user_name,password=password)

            if user:

                print("valid credentials")

                login(request,user)

                print(request.user)

                return redirect("movieadd")
            
            else :

                print("not found")

                return render(request,"login.html",{"form":form})
            

class Movieadd(View):

    def get(self,request):

        form = Movie_form

        

        return render(request,"moviepage.html",{"form":form})
    
    def post(self,request):

        form = Movie_form(request.POST)

        if form.is_valid():

            Movie.objects.create(**form.cleaned_data)

            

            return render(request,"moviepage.html",{"form":form})
        
        else :

            print("not valid")

class Movieread(View):

    def get(self,request):

        data = Movie.objects.all()

        return render(request,"movieread.html",{"data":data})
    
class Moviedelete(View):


    def get(self,request,**kwargs):

        id=kwargs.get("pk")

        Movie.objects.get(id=id).delete()

        return render(request,"moviedelete.html")
  
class Movieupdate(View):

    def get(self,request,**kwargs):

        id=kwargs.get("pk")

        data=Movie.objects.get(id=id)

        form=Movie_form(instance=data)

        return render(request,"movieupdate.html",{"form":form})
    
    def post(self,request,**kwargs):

        id = kwargs.get("pk")

        data = Movie.objects.get(id=id)

        form = Movie_form(request.POST,instance=data)

        if form.is_valid():

            form.save()

        return render(request,"movieupdate.html",{"form":form})
 
class Moviedetail(View):

    def get(self,request,**kwargs):

     id = kwargs.get("pk")

     data = Movie.objects.get(id=id)

     return render(request,"moviedetail.html",{"data":data})
    

class Review_add(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        form = Review_form

        return render(request,"reviewadd.html",{"form":form})
    
    def post(self,request,**kwargs):

        id = kwargs.get("pk")

        data = Movie.objects.get(id=id)

        print(data)

        form = Review_form(request.POST)

        if form.is_valid():

            Review.objects.create(**form.cleaned_data,user=request.user,movie=data)

            return redirect("reviewread")
        

class Reviewupdate(UpdateView):

    model = Review

    template_name = "reviewupdate.html"

    fields = ["comment","rating"]

    success_url = reverse_lazy("register")

class Reviewdelete(DeleteView):

    model = Review

    template_name = "review_confirm_delete.html"

    success_url = reverse_lazy("register")


class Reviewread(View):

    def get(self,request):

        data = Review.objects.all()

        return render(request,"reviewread.html",{"data":data})
    
class Reviewdetail(View):

    def get(self,request,**kwargs):

     id = kwargs.get("pk")

     data = Review.objects.get(id=id)

     return render(request,"reviewdetail.html",{"data":data})
    

        

        














        


            


