from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskListCreateAPIView, TaskRetrieveUpdateDelete, PriorityViewSet, RemindersViewSet

router = DefaultRouter()

# creates all URLs for priority and reminders viewsets under path /priority/ and /reminders/
# router auto adds / before and after priority an reminders: i.e. /priority/ , /reminders/
router.register('priority', PriorityViewSet, basename='priority')
router.register('reminders', RemindersViewSet, basename='reminders')

urlpatterns = [
    # Manual URLs for Task CRUD: - /tasks/, /tasks/1/
    path('tasks/', TaskListCreateAPIView.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', TaskRetrieveUpdateDelete.as_view(), name='task-detail'),
    
    # Router URLs for ViewSets
    path('', include(router.urls)),
]
