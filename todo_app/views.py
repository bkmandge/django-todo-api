from rest_framework import generics, viewsets
from .models import Task, Priority, Reminders
from .serializers import PrioritySerializer, RemindersSerializer, TaskSerializer

# Create list and view task
class TaskListCreateAPIView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    

# Retrieve, update, delete a single task
class TaskRetrieveUpdateDelete(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    

# Handles all CRUD operations for priority model
class PriorityViewSet(viewsets.ModelViewSet):
    queryset = Priority.objects.all()
    serializer_class = PrioritySerializer
    

# Handles all CRUD operations for reminders model
class RemindersViewSet(viewsets.ModelViewSet):
    queryset = Reminders.objects.all()
    serializer_class = RemindersSerializer
        