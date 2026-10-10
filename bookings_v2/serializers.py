from rest_framework import serializers

from django.contrib.auth.models import User

from bookings.models import Appointment,Doctor

from datetime import datetime

class SignUpSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ['username','email','password']


class  AppointmentSerializer(serializers.ModelSerializer):

    doctor = serializers.PrimaryKeyRelatedField(
    queryset=Doctor.objects.all()
)  #dr name specify
    

    class Meta:

        model = Appointment

        fields = "__all__"

        read_only_fields = ["id","token_number","appointment_time","created_at"]

    def validate(self,validated_data): #previous date

        appointment_date = validated_data.get("appointment_date")

        doctor = validated_data.get("doctor")

        if appointment_date < datetime.today().date():

            raise serializers.ValidationError("invaild date,date should be previouse date")   

        last_appointment_object =  Appointment.objects.filter(doctor =doctor,appointment_date = appointment_date).last()

        if last_appointment_object:

            if last_appointment_object.token_number ==25:

                raise serializers.ValidationError("slot full")

        return validated_data
