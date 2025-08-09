from django.urls import path
from pay2process import views as pay2process_view


urlpatterns = [
    path('register/', pay2process_view.RegisterView.as_view(), name='register'),
    path('login/', pay2process_view.LoginView.as_view(), name='login'),
]
