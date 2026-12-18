from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm

class SignUpView(CreateView):
    model = UserCreationForm
    form_class = UserCreationForm
    template_name = "contas/signup.html"
    success_url = "/"

    def form_valid(self, form):
        return super().form_valid(form)