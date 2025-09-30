from django import forms
from .models import Bookings,Contacts




class DateInput(forms.DateInput):
    input_type = 'date'

class BookingForm(forms.ModelForm):
    class Meta:
        model = Bookings
        fields = '__all__'

        widgets = {
            'booking_date':DateInput(),
        }

        labels={
            'p_name':"Patient Name: ",
            'p_phone':"Patient Phone: ",
            'p_email':"Patient Email: ",
            'doc_name':"Doctor Name: ",
            'booking_date':"Booking Date: "
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contacts
        fields ='__all__'

        labels={
            'c_name':"Name: ",
            'c_email':"Email: ",
            'c_message':"Message: ",
            'c_subject':"Subject: "
        }
    
    




