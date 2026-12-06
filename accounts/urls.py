
from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('lecturer/', views.lecturer_dashboard, name='lecturer_dashboard'),

    path('requests/create/', views.create_request, name='create_request'),
    path('requests/my/', views.my_requests, name='my_requests'),
    path('requests/review/', views.review_requests, name='review_requests'),
    path(
        'requests/<int:request_id>/update/',
        views.update_request_status,
        name='update_request_status'
    ),
]
