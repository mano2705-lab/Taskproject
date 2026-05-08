from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('tasks.urls')),  
]

LOGIN_REDIRECT_URL = 'task_list'
LOGOUT_REDIRECT_URL = 'login'