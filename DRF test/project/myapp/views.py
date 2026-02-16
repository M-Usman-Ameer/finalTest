from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Orgnaization,Practice,Patient,Claim,Payment
from .serializers import OrganizationSerializer,PracticeSerializer,PatientSerializer,ClaimSerializer,PaymentSerializer
from django.db import transaction
from .models import Claim, Procedure


class OrganizationViewSet(viewsets.ModelViewSet):
    queryset = Orgnaization.objects.all()
    serializer_class = OrganizationSerializer
    

class PracticeViewSet(viewsets.ModelViewSet):
    queryset = Practice.objects.all()
    serializer_class = PracticeSerializer

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer

class ClaimViewSet(viewsets.ModelViewSet):
    queryset = Claim.objects.all()
    serializer_class = ClaimSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer


@transaction.atomic
def create_claim_with_procedures(patient, procedures_data):
    claim = Claim.objects.create(
        patient=patient,
        status="submitted"
    )
    total_amount = 0
    for item in procedures_data:
        procedure = Procedure.objects.create(
            claim=claim,
            code=item["code"],
            amount=item["amount"]
        )
        total_amount += item["amount"]
    claim.total_amount = total_amount
    claim.save()

    return claim

