from django.urls import path

# from config.urls import urlpatterns
from .views import HomePageView
app_name = 'testapp'
urlpatterns =[
    path('', HomePageView.as_view(), name='home'),
]