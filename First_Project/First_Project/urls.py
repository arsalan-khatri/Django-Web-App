"""
URL configuration for First_Project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from First_Project import views

urlpatterns = [
    path('', views.home_view),
    path('admin/', admin.site.urls),
    path('about-us/', views.about_us),
    path('my-services/', views.services),
    path('categories/', views.categories),
    path('blogs/', views.blogs,name='blogs'),
    # path('blog/<int:postid>',views.dynamic_routs), # Url accept only dynamic integer like(1,2,3) data url
    # path('blog/<str:postid>',views.dynamic_routs), # Url accept only dynamic string like (ABc,symbol) data url
    # path('blog/<slug:postid>',views.dynamic_routs), # Url accept only dynamic slug data url like (blog-1,blog-post)
    path('blog/<postid>',views.dynamic_routs),
    
    path('userform/', views.form),
    path('addition/', views.add),
    path('submit/', views.submit),
    
    
]
