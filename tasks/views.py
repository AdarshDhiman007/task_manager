from rest_framework import viewsets, permissions
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsOwnerOrReadOnly

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    filterset_fields = ['completed']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'updated_at']

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated and user.is_staff:
            return Task.objects.all()
        if user.is_authenticated:
            return Task.objects.filter(owner=user)
        # for anonymous users, we return empty queryset for safety
        return Task.objects.none()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)