from django.urls import path
from .views import ExpenseDashboardView

app_name ='expense'
urlpatterns =[
    path('', ExpenseDashboardView.as_view(), name='dashboard')
]
