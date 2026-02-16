from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Payment

@receiver(post_save, sender=Payment)
def update_claim_status(sender, instance, created, **kwargs):
    if created:
        claim = instance.claim
        total_paid = sum(p.amount_paid for p in claim.payments.all())
        
        if total_paid >= claim.total_amount:
            claim.status = "PAID"
        else:
            claim.status = "APPROVED"
        claim.save()
