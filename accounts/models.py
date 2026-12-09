from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    phone = models.CharField(max_length=15)

    ROLE_CHOICE = (
        ("tutor","tutor"),
        ("student","student")
    )

    role = models.CharField(max_length=200,choices=ROLE_CHOICE,default="student")



class TutorProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="trainer_profile",
    )
    bio = models.TextField(blank=True,null=True)
    department = models.CharField(max_length=200,blank=True)
    designation = models.CharField(max_length=200,blank=True)
    qualification = models.CharField(max_length=200,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"TrainerProfile: {self.user.username}"


class StudentProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="student_profile",
    )
    bio = models.TextField(blank=True,null=True)
    department = models.CharField(max_length=200,blank=True)
    course = models.CharField(max_length=200,blank=True)
    enrollment_number = models.CharField(
        max_length=200,
        blank=True,
        null=True,
        unique=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"StudentProfile: {self.user.username}"

from django.db.models.signals import post_save

def create_tutor_profile(sender,instance,created,**kwargs):

    if created and instance.role == "tutor":

        TutorProfile.objects.create(user=instance)

post_save.connect(create_tutor_profile,sender=User)


def create_student_profile(sender,instance,created,**kwargs):

    if created and instance.role == "student":

        StudentProfile.objects.create(user=instance)

post_save.connect(create_student_profile,sender=User)


from django.core.mail import send_mail

def send_invitation_mail(sender,instance,created,**kwargs):

    if created and instance.role == "student":

        #send email logic

        send_mail(
            "exam pilot created invitation",
            "you have been successfully created account",
            "abinandhanandhu@gmail.com",
            ["abhishektm444@gmail.com"],
        )


post_save.connect(send_invitation_mail,sender=User)