from rest_framework.decorator import api_view
from rest_framework.response import Response
from .models import FlashCard
from .serializers import FlashCardSerializer

@api_view(['GET','POST'])
def handleCards(request):
    if request.method == 'GET':
        cards = FlashCard.objects.all()
        serialized = FlashCardSerializer(cards, many=True)
        return Response(serialized.data)
    if request.method == 'POST':
        serializer = FlashCardSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
    return Response({"message":"Something went wrong!"}, status=400)