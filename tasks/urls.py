from django.urls import path
from .views import TaskListCreateView ,TaskRetriveUpdateDestroyview

urlpatterns = [
    path('tasks/',TaskListCreateView.as_view(),name='task-list-create'),
    path('tasks/<int:pk>/',TaskRetriveUpdateDestroyview.as_view(),name='task-detail'),
]