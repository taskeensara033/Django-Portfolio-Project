from django.urls import path
from . import views

urlpatterns=[
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('education/',views.education,name='education'),
    path('projects/',views.projects,name='projects'),
    path('hobbies/',views.hobbies,name='hobbies'),
    path('achievements/',views.achievements,name='achievements'),
    path('details/',views.details,name='details'),
]