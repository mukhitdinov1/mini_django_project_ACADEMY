from django.db import models

# Create your models here.
class Teacher(models.Model):
    name = models.CharField()
    description = models.TextField(null=True,blank=True)
    avatar = models.ImageField(upload_to='teacher_avatar',null=True,blank=True)
    
    class Meta:
        verbose_name = 'Oqituvchi'
        verbose_name_plural = 'Oqituvchilar'
    
    def __str__(self):
        return f'{self.name}'    

class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price =  models.IntegerField()
    teacher = models.ForeignKey(Teacher,on_delete=models.CASCADE)
    
    class Meta:
        verbose_name = 'Kurs'
        verbose_name_plural = 'Kurslar'
    
    def __str__(self):
        return f'{self.name}'
    
class Application(models.Model):
    client_name = models.CharField(max_length=100)
    phone_number = models.IntegerField(default=0,help_text='998900082012')
    course =  models.ForeignKey(Course,on_delete=models.SET_NULL,null=True)
    comment =models.TextField()
    time = models.DateTimeField(auto_now_add=True,null=True)
    
    
    def __str__(self):
        return f'{self.client_name} - {self.phone_number}'    