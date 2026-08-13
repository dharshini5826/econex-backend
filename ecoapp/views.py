from rest_framework.decorators import api_view,parser_classes
from rest_framework.response import Response
from django.contrib.sessions.models import Session
import uuid
from django.core.cache import cache
from rest_framework import status
from .models import Usermodel
from rest_framework.parsers import MultiPartParser, FormParser
import os
from django.conf import settings

@api_view(["POST"])
def signup(request):
    data = request.data
    if Usermodel.objects.filter(username=data["username"]).exists():
        return Response({"error": "Username already exists"}, status=400)

    user = Usermodel.objects.create(
        username=data["username"],
        email=data["email"],
        password=data["password"],
    )

    token = str(uuid.uuid4())
    request.session.flush()

    request.session['username']=user.username

    return Response({
                'success': True,
                'token': token,
                'username': user.username,
                'message': 'Signup successful!',
            })


@api_view(['POST'])
def user(request):
    username = request.data.get('username') 
    password = request.data.get('password')
 
    try:
        # Validate the user
        user = Usermodel.objects.get(username=username, password=password)
        token = str(uuid.uuid4())
        request.session.flush()

        request.session['user_token'] = token
        request.session['username']=user.username

        return Response({
            'success': True,
            'token': token,
            'username':user.username,
            'count':user.count,
            'message': 'Login successful!',
        })
    
    except Usermodel.DoesNotExist:
        return Response({
            'success': False,
            'message': 'Invalid username or password',
        }, status=401)
 

@api_view(["POST"])
@parser_classes([MultiPartParser, FormParser])
def upload_image(request):
    username = request.data.get("username")
    folder = request.data.get("folder")
    image = request.FILES.get("image")

    if not username or not folder or not image:
        return Response({"error": "username, folder, and image are required"}, status=400)

    try:
        user = Usermodel.objects.get(username=username)

         
        user.folder = folder

        
        user.image.save(image.name, image, save=False)

        user.count = (user.count or 0) + 1
        user.save()

        return Response({
            "success": True,
            "username": user.username,
            "folder": user.folder,
            "image_url": user.image.url if user.image else None,
            "count": user.count,
            "message": "Image uploaded successfully"
        }, status=201)

    except Usermodel.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    
@api_view(['GET'])
def get_all_users(request):
    
    users = Usermodel.objects.all().values(
         'username', 'email', 'count', 'folder'
    )
    return Response(list(users))


@api_view(['GET'])
def get_user_profile(request):
    
    users = Usermodel.objects.filter(username=request.session.get('username')).values(
         'username', 'email', 'count', 'folder'
    )
    return Response(list(users))


@api_view(['POST'])
def update_waste(request):
   
    waste = request.data.get('waste')

    if not waste: 
        return Response({'error': 'Weight is required'}, status=400)

    try:
        # Store the weight in the cache (expires in 5 minutes)
        cache.set('latest_waste', waste, timeout=300)
        return Response({'message': 'Weight updated successfully!'}, status=200)
    except Exception as e:
        return Response({'error': str(e)}, status=500)


@api_view(['GET'])
def waste_send(request):

 
    try:
       
        latest_waste = cache.get('latest_waste')
         

        if latest_waste is None:
            return Response({'error': 'No weight data available. Please try again later.'}, status=404)
   
       

         
        return Response({
            'message': 'Weight successfully assigned to your dashboard.',
            'waste':latest_waste
             
        }, status=200)
     
    except Exception as e:
        
        return Response({'error': f'An unexpected error occurred: {str(e)}'}, status=500)
