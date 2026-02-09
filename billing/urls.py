from django.urls import path
from .views import Billing_add, Billing_view, Bill_result

urlpatterns = [

    path('', Billing_add.as_view(), name='billing_add'),
    path('view/', Billing_view.as_view(), name='view'),
    path('bill-result/<int:id>/', Bill_result.as_view(), name='bill_result'),

]
