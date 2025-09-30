from django.db import models

# Create your models here.

class Departments(models.Model):
    dep_name=models.CharField(max_length=100)
    dep_description=models.CharField()

    def __str__(self):
         return self.dep_name


class Doctors(models.Model):
     doc_name=models.CharField(max_length=100)
     doc_spec=models.CharField()
     dep_name=models.ForeignKey(Departments,on_delete=models.CASCADE)
     doc_image=models.ImageField(upload_to='doctors')
     def __str__(self):
          return 'Dr' +  self.doc_name + ' - (' + self.doc_spec + ')'
     



class Bookings(models.Model):
     p_name=models.CharField(max_length=100)
     p_phone=models.CharField(max_length=10)
     p_email=models.EmailField()
     doc_name=models.ForeignKey(Doctors, on_delete=models.CASCADE)
     booking_date=models.DateField()
     booked_on=models.DateField(auto_now=True)

class Contacts(models.Model):
     c_name=models.CharField(max_length=100)
     c_email=models.EmailField()
     c_message=models.CharField()
     c_subject=models.CharField()
     created_on=models.DateField(auto_now=True)


      
     