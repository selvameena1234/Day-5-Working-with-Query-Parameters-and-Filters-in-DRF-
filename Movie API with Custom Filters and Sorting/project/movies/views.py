from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.filters import OrderingFilter, SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Movie
from .serializers import MovieSerializer

# ---------------- API VIEW ----------------
class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['genre', 'release_year']
    search_fields = ['title']
    ordering_fields = ['rating', 'release_year']
    ordering = ['release_year']


# ---------------- TEMPLATE VIEW ----------------
def movie_list(request):
    movies = Movie.objects.all()

    genre = request.GET.get('genre')
    year = request.GET.get('year')
    order = request.GET.get('order')

    if genre:
        movies = movies.filter(genre=genre)

    if year:
        movies = movies.filter(release_year=year)

    if order:
        movies = movies.order_by(order)

    return render(request, 'movies/movie_list.html', {
        'movies': movies
    })
