from django.urls import path
from . import views

urlpatterns = [
    path('about/', views.about_view, name='about'),
    path('signup/', views.signup_view, name='signup'),
    path('signin/', views.login_view, name='login'),
    path('login/', views.login_view, name='login'),
    path('schedule/', views.schedule_page, name='schedule'),
    path('trainers/<slug:slug>/', views.trainer_detail, name='trainer_detail'),
    path('contact/', views.contact_view, name='contact'),
    path('logout/', views.logout_view, name='logout'),
    path('services/', views.services, name='services'),
    path('my-services/', views.user_services, name='user_services'),
    path('service/<int:service_id>/payment/', views.service_payment, name='service_payment'),
    path('service/payment/callback/', views.service_payment_callback, name='service_payment_callback'),
    path('search/', views.search_view, name='search'),
    path('memberships/', views.memberships, name='memberships'),
    path('membership/payment/<int:membership_id>/', views.membership_payment, name='membership_payment'),
    path('services/<int:id>/', views.service_detail, name='service_detail'),
    path('my-services/', views.user_services, name='my_services'),
    path('service-list/', views.service_list, name='service_list'),
    path('membership/payment/<int:membership_id>/', views.membership_payment, name='membership_payment'),
    path('payment/callback/', views.payment_callback_view, name='payment_callback')
    # Add other URLs for your app here
]
