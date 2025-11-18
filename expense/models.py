from django.db import models

# Create your models here.

class Expense(models.Model):
    CATEGORY_CHOICES =[
        ('FOOD','FOOD'),
        ('TRAVEL','TRAVEL'),
        ('SHOPPING','SHOPPING'),
        ('BILLS','BILLS'),
        ('ENTERTAINMENT','ENTERTAINMENT'),
        ('OTHER','OTHER'),
    ]

    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=30, choices = CATEGORY_CHOICES, default='OTHER')
    date= models.DateField()
    # note= models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True,blank=True)

    def __str__(self):
        return f"{self.title} - {self.amount} - {self.category} - {self.date}"
    

    
    
