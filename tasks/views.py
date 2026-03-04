from rest_framework import generics
from .models import Task
from .serializers import TaskSerializer

#Get + Post
class TaskListCreateView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

#Get by ID + Put update + Delete
class TaskRetriveUpdateDestroyview(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer