from django.urls import path
from bookings_v2.views import SignUpView
from bookings_v2.views import AppoinmentListCreateView
from bookings_v2.views import AppointmentRetrieveUpdateDeleteView
urlpatterns=[


   path('signup/',SignUpView.as_view()),

   path('appointment/',AppoinmentListCreateView.as_view()),

    path(
        'appointment/<int:pk>/',
        AppointmentRetrieveUpdateDeleteView.as_view()
    ),


]