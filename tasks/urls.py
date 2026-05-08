from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name="task_list"),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'), 
    path('delete/<int:id>/', views.delete_task, name='delete_task'),
    path('toggle/<int:id>/', views.toggle_task, name='toggle_task'),
    path('edit/<int:id>', views.edit_task, name='edit_task'),
]
