from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views
#from .views import password_reset_view
from django.urls import reverse_lazy

urlpatterns = [
    path("signup/", views.signup, name="signup"),
    path("login/", views.CustomLoginView.as_view(), name="login"),
    path(
        "logout/",
        LogoutView.as_view(next_page=reverse_lazy("logged_out")),
        name="logout",
    ),
    path("logged_out/", views.logged_out, name="logged_out"),
    path("profile/", views.profile_view, name="profile"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path('password-reset/', views.password_reset_view, name='password_reset'),
]
