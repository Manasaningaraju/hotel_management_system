from django.db import models

class Booking(models.Model):
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    check_in = models.DateField()
    check_out = models.DateField()
    room_number = models.IntegerField()

    def __str__(self):
        return f"Room {self.room_number} booked by {self.customer_name}"
