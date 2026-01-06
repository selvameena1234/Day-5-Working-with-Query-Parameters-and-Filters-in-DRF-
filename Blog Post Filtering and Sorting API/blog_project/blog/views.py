# blog/views.py
from rest_framework.viewsets import ReadOnlyModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from .models import BlogPost
from .serializers import BlogPostSerializer
from .filters import BlogPostFilter

class BlogPostViewSet(ReadOnlyModelViewSet):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = BlogPostFilter
from django.shortcuts import render
from .models import BlogPost

def blog_list_page(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'blog/blog_list.html', {'posts': posts})
# views.py
from django.shortcuts import render

def home(request):
    return render(request, 'blog/home.html')

