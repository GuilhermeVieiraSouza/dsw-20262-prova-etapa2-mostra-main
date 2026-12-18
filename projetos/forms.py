from django import forms
from django.forms import BaseModelFormSet


from .models import Integrante, Projeto

class ProjetoForm(forms.ModelForm):
     class Meta:
        model = Projeto
        fields = ["titulo", "resumo", "area", "orientador", "coorientador", "banner"]


class IntegranteFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.data = kwargs.get('data', None)
        self.files = kwargs.get('files', None)
        self.queryset = Integrante.objects.all()