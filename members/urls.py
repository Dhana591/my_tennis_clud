#
# from django.urls import path
# from . import views
# from django.contrib.auth import views as auth_views
# from .views import verify_email
# urlpatterns = [
#     path('', views.dashboard, name='dashboard'),
#     path('member/', views.member_list, name='member_list'),  # View Members
#     path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
#     path('add/', views.add_member, name='add_member'),
#     path('edit/<int:member_id>/', views.edit_member, name='edit_member'),
#     path('delete/<int:member_id>/', views.delete_member, name='delete_member'),
#     path('member/<int:member_id>/', views.member_detail, name='member_detail'),
#     path('register/', views.register, name='register'),
#     path('logout/', views.logout_view, name='logout'),
#     path('view/<int:member_id>/', views.member_detail, name='member_detail'),
#     # path('verify/<uidb64>/<token>/', verify_email, name='verify_email'),
#     path('verify/<uidb64>/', views.verify_email, name='verify_email'),
#     # path('members/<int:member_id>/edit/', views.edit_member, name='edit_member'),
#     # path('', views.member_list, name='member_list'),
#     path('verify/<str:token>/', views.verify_email, name='verify_email'),
#     path('verify/<uidb64>/<token>/', views.verify_email, name='verify_email'),
# ]


from django.urls import path
from . import views

urlpatterns = [
    path('', views.member_list, name='member_list'),
    path('add/', views.add_member, name='add_member'),
    path('edit/<int:member_id>/', views.edit_member, name='edit_member'),
    path('delete/<int:member_id>/', views.delete_member, name='delete_member'),
    path('detail/<int:member_id>/', views.member_detail, name='member_detail'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('verify-email/<uidb64>/<token>/', views.verify_email, name='verify_email'),
    path('verify-email/<path:uid_token>/', views.verify_email, name='verify_email'),
]
