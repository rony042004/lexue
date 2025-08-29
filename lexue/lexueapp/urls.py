from django.urls import path
from django.conf.urls.static import static
from.import views

urlpatterns=[
    
     path('',views.message,name='hi'),
     path('signup/',views.sign ,name='sign'),
     path('login/',views.log ,name='log'),
     path('payment/',views.pay),
     path('home1/',views.home, name='home'),
     path('submit/', views.submit_payment, name='submit'),
     path('profile/', views.profile_view, name='profile'),
     path('logout/', views.logout_view, name='logout'),  # Add logout URL

]
