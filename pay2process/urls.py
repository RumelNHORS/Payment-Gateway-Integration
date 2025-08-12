from django.urls import path
from pay2process import views as pay2process_view
from .views import RegisterView, LoginView


urlpatterns = [
    path('api/register/', pay2process_view.RegisterView.as_view(), name='register'),
    path('api/login/', pay2process_view.LoginView.as_view(), name='login'),


    # template pages
  path("register-page/", pay2process_view.register_page, name="register_page"),
  path("login-page/", pay2process_view.login_page, name="login_page"),
  path("dashboard/", pay2process_view.dashboard_page, name="dashboard_page"),

]
