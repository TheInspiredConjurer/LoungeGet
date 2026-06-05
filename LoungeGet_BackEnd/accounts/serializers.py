from rest_framework.serializers import ModelSerializer
from django.contrib.auth import get_user_model


User = get_user_model()


class RegisterSerializer(ModelSerializer):
  class Meta:
    model = User
    fields = ("email", "password")

  def validate(self,data):
    if 'admin_code' in self.context:
      data['admin_code'] = self.context['admin_code']
      return data
    else:
      data['admin_code'] = None
      return data