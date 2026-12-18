from django.views.generic import CreateView, UpdateView, DeleteView, DetailView, ListView

from .forms import ProjetoForm, IntegranteFormSet

from .models import Projeto

from django.contrib.auth.mixins import LoginRequiredMixin


class ProjetoListView(ListView):
    model = Projeto
    template_name = "projetos/index.html"

class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = "projetos/projeto_detail.html"

class ProjetoCreateView(LoginRequiredMixin, CreateView):
    template_name = "projetos/projeto_form.html"
    form_class = ProjetoForm
    success_url = "/"

    def form_valid(self, form):
        return super().form_valid(form)


class ProjetoUpdateView(LoginRequiredMixin, UpdateView):
    template_name = "projetos/projeto_form.html"
    form_class = ProjetoForm
    success_url = "/"
    queryset = IntegranteFormSet


    def form_valid(self, form):
            return super().form_valid(form)

class ProjetoDeleteView(LoginRequiredMixin, DeleteView):
    model = Projeto
    template_name = "projetos/projeto_confirm_delete.html"
    success_url = "/"