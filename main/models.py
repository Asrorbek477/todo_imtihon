from django.db import models


class Student(models.Model):
    ism = models.CharField(max_length=50)
    yosh = models.IntegerField()
    kurs = models.IntegerField()

    def __str__(self):
        return self.ism

    class Meta:
     verbose_name_plural = 'Studentlar'

class Reja(models.Model):
    sarlavha = models.CharField(max_length=100)
    batafsil = models.TextField(blank=True, null=True)
    sana = models.DateField()
    bajarildi = models.BooleanField(default=False)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='rejalar')

    def __str__(self):
        return self.sarlavha

    class Meta:
     verbose_name_plural = 'Rejalar'