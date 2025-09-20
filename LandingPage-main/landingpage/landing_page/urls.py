from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('landing_page/', views.landing_page, name="landing_page"),
    path('coming-soon/', views.coming_soon, name='coming_soon'),
   
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)