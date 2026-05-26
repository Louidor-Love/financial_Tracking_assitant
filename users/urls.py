from django.urls import path
from . import views

urlpatterns = [
    path('', views.FinanceJWTAuthenticationPrueba.as_view(), name='FinanceJWTAuthenticationPrueba'),
#    path('login_auth', views.login_auth, name='login_auth'),
#    path('signup/', views.signup, name='signup'),
#    path('logout/', views.logout, name='logout'),
]
