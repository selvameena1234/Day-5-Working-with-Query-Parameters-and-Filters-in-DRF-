# blog/filters.py
import django_filters
from .models import BlogPost

class BlogPostFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(
        field_name='title',
        lookup_expr='icontains'
    )

    created_before = django_filters.DateFilter(
        field_name='created_at',
        lookup_expr='lte'
    )

    class Meta:
        model = BlogPost
        fields = ['title', 'created_before']
