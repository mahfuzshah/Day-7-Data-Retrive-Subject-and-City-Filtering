
from django.contrib import admin
from django.urls import path
from myApp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
]


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomePage, name='home'),
    path('student', StudentPage, name='student'),
    path('teacher', TeacherPage, name='teacher'),
]