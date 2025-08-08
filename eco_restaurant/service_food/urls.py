from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns=[
    path('', views.Home , name='home'),
    path('menu/', views.Menu, name='menu'),
    path('about/', views.About, name='about'),
    path('book/', views.book, name='book'),
    path('feedback/', views.FeedBack, name='feedback')
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)