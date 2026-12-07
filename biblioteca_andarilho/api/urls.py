from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import LivroViewSet, UsuarioListView

router = DefaultRouter()
router.register(r'livros', LivroViewSet, basename='livro')

urlpatterns = [
    path('usuarios/', UsuarioListView.as_view(), name='usuario-list'),
    path('', include(router.urls)),
]
