
from django.urls import path,include
from . import views

from django.contrib.auth import views as auth_views
urlpatterns = [
    path("",views.register,name="register"),
    path('about/', views.about, name='about'),

    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="password_reset.html",
            email_template_name="password_reset_email.html",
            
        ),
        name="password_reset"
    ),

    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="password_reset_done.html"
        ),
        name="password_reset_done"
    ),

    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="password_reset_confirm.html"
        ),
        name="password_reset_confirm"
    ),

    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="password_reset_complete.html"
        ),
        name="password_reset_complete"
    ),


    path("home/",views.home,name="home"),

    path("login/",auth_views.LoginView.as_view(
        template_name="login.html"
    ),name="login"),


    path("logout/",auth_views.LogoutView.as_view(),name="logout"),

    path("profile/",views.profile,name="profile"),

    path("password-change/",
        auth_views.PasswordChangeView.as_view(
            template_name="password_change.html",
            success_url="/password-change-done/"
        ),
        name="password_change"),

    path("password-change-done/",
        auth_views.PasswordChangeDoneView.as_view(
            template_name="password_change_done.html"
        ),
        name="password_change_done"),

    path(
    "edit-profile/",
    views.edit_profile,
    name="edit_profile"
    ),

    path(
    "delete-account/",
    views.delete_account,
    name="delete_account"
    ),
]
