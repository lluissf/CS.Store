from django.db import models



# Create your models here.
# Rifles, Pistolas, Snipers, Shotguns, SMGs.
class Category(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name
# Rifles de Assalto, Submetralhadoras, Pistolas, Snipers, Escopetas.
class SubCategory(models.Model):
    name = models.CharField(max_length=50)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)  # Adicione esta linha
    def __str__(self):
        return self.name

# AK-47, M4A4, AWP, Desert Eagle.
class Weapon(models.Model):
    name = models.CharField(max_length=100)
    damage = models.IntegerField(null=True, blank=True)
    fire_rate = models.IntegerField(null=True, blank=True)
    magazine_size = models.IntegerField(null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    
    def __str__(self):
        return self.name

# Asiimov, Redline
class Skin(models.Model):
    name = models.CharField(max_length=100)  
    rarity = models.CharField(max_length=50)  
    collection = models.CharField(max_length=100, null=True, blank=True)   
    
    def __str__(self):
        return self.name

class Product(models.Model):
    WEAR_CHOICES = [
        ('FN', 'Factory New'),
        ('MW', 'Minimal Wear'),
        ('FT', 'Field-Tested'),
        ('WW', 'Well-Worn'),
        ('BS', 'Battle-Scarred'),
    ]
    weapon = models.ForeignKey(Weapon, on_delete=models.CASCADE)
    skin = models.ForeignKey(Skin, on_delete=models.CASCADE)
    wear = models.CharField(max_length=2, choices=WEAR_CHOICES)
    float_value = models.DecimalField(max_digits=10, decimal_places=8, null=True, blank=True)
    stattrak = models.BooleanField(default=False)

    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=1)
    image = models.ImageField(upload_to='products/', null=True, blank=True)

    description = models.TextField(null=True, blank=True)
    class Meta:
        unique_together = ['weapon', 'skin', 'wear', 'stattrak']  # Evita duplicatas
    def __str__(self):
        stattrak_prefix = "StatTrak™ " if self.stattrak else ""
        return f"{stattrak_prefix}{self.weapon.name} | {self.skin.name} ({self.get_wear_display()})"




