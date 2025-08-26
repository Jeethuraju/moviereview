"""
URL configuration for moviereview project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/',views.Registration.as_view(),name='register'),
    path('login/',views.Login.as_view(),name="login"),
    path('movieadd/',views.Movieadd.as_view(),name="movieadd"),
    path('movieread/',views.Movieread.as_view(),name="movieread"),
    path('moviedelete/<int:pk>',views.Moviedelete.as_view(),name="moviedelete"),
    path('movieupdate/<int:pk>',views.Movieupdate.as_view(),name="movieupdate"),
    path('moviedetail/<int:pk>',views.Moviedetail.as_view(),name="moviedetails"),
    path('reviewadd/<int:pk>/',views.Review_add.as_view(),name="addreview"),
    path('reviewupdate/<int:pk>',views.Reviewupdate.as_view(),name='reviewupdate'),
    path('reviewdelete/<int:pk>',views.Reviewdelete.as_view(),name='reviewdelete'),
    path('reviewdetail/<int:pk>',views.Reviewdetail.as_view(),name="reviewdetails"),
    path('reviewread/',views.Reviewread.as_view(),name='reviewread')

]
