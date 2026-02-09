from django.db import models

from django.contrib.auth.models import User

class Event_Db(models.Model):

    event_name = models.CharField(max_length=200)

    EVENT_TYPE_CHOICE = (
        ('conference', 'Conference'),
        ('workshop', 'Workshop'),
        ('seminar', 'Seminar'),
        ('webinar', 'Webinar'),
        ('meetup', 'Meetup')
    )

    event_type = models.CharField(max_length=200, choices=EVENT_TYPE_CHOICE, default="meetup")

    STATUS_CHOICE = (
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    )

    location = models.CharField(max_length=200)

    event_date = models.DateField()

    event_time = models.TimeField()

    status = models.CharField(max_length= 100, choices=STATUS_CHOICE, default="ongoing")

    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.event_name
    
