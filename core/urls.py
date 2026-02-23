from django.urls import path
from . import views
from .views import contact_view
from core.views import dashboard_view,login_view
from .views import blog


urlpatterns = [
    path('', views.home, name='home'),
    path('', views.index, name='index'),
    path('home/',views.dashboard_view, name='home'),
    path('about/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact_view, name='contact'),
    path('services/', views.services, name='services'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('add/', views.add_post, name='add_post'),
    path('edit/<int:id>/', views.edit_post, name='edit_post'),
    path('delete/<int:id>/', views.delete_post, name='delete_post'),
    path('update-profile/<int:user_id>/', views.update_profile, name='update_profile'),
   
]