from django.shortcuts import render

# Create your views here.
from rest_framework.viewsets import ViewSet,ModelViewSet
from rest_framework.response import Response
from app.serializers import *

class StudentCrudByVs(ViewSet):
    def list(self,request): 
        QLSTO=Student.objects.all()
        SJO=StudentMS(QLSTO,many=True)
        return Response(SJO.data)

    def retrieve(self,request,pk):
        SO=Student.objects.get(pk=pk)
        JO=StudentMS(SO)
        return Response(JO.data)
    
    def create(self,request):
        JD=request.data
        SORMO=StudentMS(data=JD)
        if SORMO.is_valid():
            SORMO.save()
            return Response({'success':'Data is created'})
        return Response({'invalid':'data is invalid'})

    def update(self,request,pk):
        JD=request.data
        SO=Student.objects.get(pk=pk)
        SORMO=StudentMS(SO,data=JD)
        if SORMO.is_valid():
            SORMO.save()
            return Response({'success':'Data is updated'})
        return Response({'invalid':'data is invalid'})
    
    def partial_update(self,request,pk):
        JD=request.data
        SO=Student.objects.get(pk=pk)
        SORMO=StudentMS(SO,data=JD,partial=True),
        if SORMO.is_valid():
            SORMO.save()
            return Response({'success':'Data is updated'})
        return Response({'invalid':'data is invalid'})
    
    def destroy(self,request,pk):
        SO=Student.objects.get(pk=pk)
        SO.delete()
        return Response({'deleted':'data is deleted'})

# class StudByMV(ModelViewSet):
#     serializer_class=StudentMS
#     queryset=Student.objects.all()