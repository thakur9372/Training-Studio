"""
URL configuration for GymManagement project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name="home"),
    path('', include('gymapp.urls')),
    path('ckeditor5/', include('django_ckeditor_5.urls')), 

    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)












    # path('about-us/', views.about_us, name="about_us"),
    # path('class-details/',views.class_details,name="class_details"),
    # path('services/',views.services,name="services")
    # path('team/',views.team,name="team"),
    # path('blog-details/',views.blog_details,name="blog_details"),
    # path('blog/',views.blog,name="blog"),
    # path('bmi-calculator/',views.bmi_calculator,name="bmi_calculator"),
    # path('class-timetable/',views.class_timetable,name="class_timetable"),
    # path('contact/',views.contact,name="contact.html"),
    # path('gallery/',views.gallery,name="gallery.html")
