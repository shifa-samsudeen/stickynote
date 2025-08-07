from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from .models import Note
from .serializers import NoteSerializer

class NotePagination(PageNumberPagination):
    page_size = 5

class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all().order_by('-created_at')
    serializer_class = NoteSerializer
    pagination_class = NotePagination
