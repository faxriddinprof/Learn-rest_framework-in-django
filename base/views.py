from django.shortcuts import render, redirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Advocates
from .serializers import AdvocateSerializer
from django.db.models import Q
from django.urls import reverse, reverse_lazy
# Create your views here.

 
@api_view(['GET', 'POST'])
def Advocate_list(request):

    if request.method == 'GET':

        query=request.GET.get('query')
        if query == None:
            query = ''
        advocates= Advocates.objects.filter(Q(username__icontains=query) | Q(bio__icontains=query))
        serializer = AdvocateSerializer(advocates, many=True)
        
        return Response(serializer.data)
    if request.method == 'POST':
        advocate=Advocates.objects.create(
            username=request.data['username'],
            bio=request.data['bio'],
        )
        serializer = AdvocateSerializer(advocate, many=False)
        return Response(serializer.data)

@api_view(['GET'])
def Advocate_detail(request, username):
    advocates= Advocates.objects.get(username=username)
    serializer = AdvocateSerializer(advocates)
    return Response(serializer.data)
    
