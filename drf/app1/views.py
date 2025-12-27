from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Songs 
from .serializers import SongsSerializer,UsersSerializer


# Create your views here.

# def sample(request):
#     info={"name":"harish","city":"hyd"}
    # return JsonResponse(info)

class sample(APIView):
    def get(self,request):       
         info={"name":"harish","city":"hyd"}
        #  info="hello world"
         return Response(info)
    def post(self,request):
        pass

class Song(APIView):
    def get(self,request):
         data=Songs.objects.values()
         serializedData=SongsSerializer(data,many=True)
         final_data=serializedData.data
         return Response({"status":"success","data":final_data})
    def post(self,request):
        data=SongsSerializer(data=request.data)             
        if data.is_valid():
            data.save()
        print(data.data,"hellooooo")
        return Response({"status":"success","data":data.data})

class getSongBySinger(APIView):
    def get(self,request,singer):
        data=Songs.objects.filter(singer=singer).values()
        print(data)
        serializedData=SongsSerializer(data,many=True)
        final_data=serializedData.data  
        return Response({"status":"success","data":final_data})

        
class Users(APIView):
    def get(self,request):
        pass
    def post(self,request):
        userSrlz=UsersSerializer(data=request.data)
        if userSrlz.is_valid():
            userSrlz.save()
        return Response({"status":"success","data":userSrlz.data})