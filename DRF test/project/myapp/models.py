from django.db import models

class Orgnaization(models.Model):
    name = models.CharField(max_length=255)
    def __str__(self):
        return self.name

class Practice(models.Model):
    organization = models.ForeignKey(Orgnaization,on_delete=models.CASCADE,related_name="practices")
    name = models.CharField(max_length=255)
    address = models.TextField()

    def __str__(self):
        return self.name
    
class Patient(models.Model):
    practice = models.ForeignKey(Practice,on_delete=models.CASCADE,related_name="patients")
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.first_name
    
class Claim(models.Model):

    STATUS_CHOICES = (
        ("SUBMITTED", "Submitted"),
        ("APPROVED", "Approved"),
        ("PAID", "Paid"),
        ("REJECTED", "Rejected"),
    )

    patient = models.ForeignKey(Patient,on_delete=models.CASCADE,related_name="claims")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="SUBMITTED")
    
    def __str__(self):
        return f"{self.id}"
    
class Procedure(models.Model):
    claim = models.ForeignKey(Claim,on_delete=models.CASCADE,related_name="procedures")
    code = models.CharField(max_length=50)
    description = models.TextField()


class Payment(models.Model):
    claim = models.ForeignKey(Claim,on_delete=models.CASCADE,related_name="payments")
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    paid_at = models.DateTimeField(auto_now_add=True)





