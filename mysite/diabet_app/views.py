from django.shortcuts import render
from rest_framework import views, status
from rest_framework.response import Response
from .serializers import DiabetSerializers
import joblib
import os
from django.conf import settings

scaler_path = os.path.join(settings.BASE_DIR, 'scalern (1).pkl')
model_path = os.path.join(settings.BASE_DIR, 'modeln (1).pkl')

scaler = joblib.load(scaler_path)
model = joblib.load(model_path)

class DiabetPredict(views.APIView):
    def post(self, request):
        serializer = DiabetSerializers(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data

            features = [data['Pregnancies'], data['Glucose'], data['BloodPressure'], data['SkinThickness'],
                        data['Insulin'], data['BMI'], data['DiabetesPedigreeFunction'], data['Age']]
            scaled_data = scaler.transform([features])
            proba = model.predict_proba(scaled_data)[0]
            probability = float(proba[1])
            if probability > 0.5:
                diabet_label = 'Yes'
            else:
                diabet_label = 'No'
            return Response({'Diabetes': diabet_label, 'Probability': round(probability, 2)}, status.HTTP_200_OK)
        return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)