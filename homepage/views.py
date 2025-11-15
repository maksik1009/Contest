from django.shortcuts import render
from django.views.generic import TemplateView

from contest.models import Contest


# def index(request):
#     template_name = 'homepage/index.html'
#     ice_cream_list = IceCream.objects.values('id', 'title', 'category__title')
#     context = {'ice_cream_list': ice_cream_list}
#     return render(request, template_name, context)

class Homepage(TemplateView):
    template_name = 'homepage/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_applies'] = Contest.objects.order_by('id')
        return context
