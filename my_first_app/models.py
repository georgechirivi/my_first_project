"""
¿Cómo se definen los modelos en Django?
Los modelos en Django se utilizan para guardar datos. 
Crearemos una clase llamada Carro, que hereda de models.Model. 
Esta clase tendrá un campo title de tipo models.TextField, 
con un max_length definido para limitar la cantidad de texto que puede aceptar.
"""

from django.db import models

class Carro(models.Model):
    title = models.TextField(max_length=255)

from django.db import models

# Create your models here.
class Car (models.Model):
    title = models.TextField(max_length=250)
