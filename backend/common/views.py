from django.shortcuts import render
from django.views.generic import TemplateView
# UD5.3 - Protección de vistas mediante login_required.
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator


# Create your views here.
class HomeView(TemplateView):
    template_name = 'common/home.html'

# UD5.3 - Protección del panel privado
class PanelView(TemplateView):
    # UD5.3 - Protección de la vista
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)
    
    template_name = 'common/panel.html'