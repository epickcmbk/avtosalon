# models.py

from django.db import models
from django.utils.text import slugify
# Create your models here.


class AutoSalon(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='avtosalon')
    addres = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


RANGLAR = (
    ('oq', "OQ rang"),
    ('qora', "QORA rang"),
    ('yashil', "YASHIL rang"),
    ('qizil', "QIZIL rang"),
    ('ko\'k', "KO'K rang"),
    ('sariq', "SARIQ rang"),
    ('kulrang', "KULRANG rang"),
    ('binafsha', "BINAFSHA rang")
)

MOTOR_TURLARI = (
    ('benzin', "BENZIN"),
    ('dizel', "DIZEL"),
    ('gaz', "GAZ"),
    ('elektr', "ELEKTR"),
    ('gibrid', "GIBRID")
)

class Car(models.Model):
    name = models.CharField(max_length=100) 
    autosalon_id = models.ForeignKey(AutoSalon, on_delete=models.CASCADE)
    price = models.IntegerField()
    image = models.ImageField(upload_to='mashinalar/')
    colour = models.CharField(choices=RANGLAR)
    motor_turi = models.CharField(choices=MOTOR_TURLARI)
    horse_power = models.IntegerField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self) -> str:
        return f"NOMI: {self.name} - AUTOSALON: {self.autosalon_id.title}"
    