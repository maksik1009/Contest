from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy, reverse
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required

from .forms import ContestForm, CongratulationForm

from .models import Contest, Congratulation


# @login_required
# def add_comment(request, pk):
#     contest = get_object_or_404(Contest, pk=pk)
#     form = CongratulationForm(request.POST)
#     if form.is_valid():
#         congratulation = form.save(commit=False)
#         congratulation.author = request.user
#         congratulation.contest = contest
#         congratulation.save()
#     return redirect('contest:detail', pk=pk)


class CongratulationCreateView(LoginRequiredMixin, CreateView):
    contest = None
    model = Congratulation
    form_class = CongratulationForm

    def dispatch(self, request, *args, **kwargs):
        self.contest = get_object_or_404(Contest, pk=kwargs['pk'])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.contest = self.contest
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('contest:detail', kwargs={'pk': self.contest.pk})


class OnlyAuthorMixin(UserPassesTestMixin):
    model = Contest
    form_class = ContestForm

    def test_func(self):
        object = self.get_object()
        return object.author == self.request.user


class ContestCreateView(LoginRequiredMixin, CreateView):
    model = Contest
    form_class = ContestForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class ContestUpdateView(OnlyAuthorMixin, UpdateView):
    model = Contest
    form_class = ContestForm


class ContestDeleteView(OnlyAuthorMixin, DeleteView):
    model = Contest
    success_url = reverse_lazy('contest:list')


class ContestDetailView(DetailView):
    model = Contest

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = CongratulationForm()
        context['congratulations'] = (
            self.object.congratulations.select_related('author')
        )
        return context


class ContestListView(ListView):
    model = Contest
    queryset = Contest.objects.prefetch_related('tags').select_related('author')
    ordering = 'id'
    paginate_by = 5
    template_name = 'contest/contest_list.html'


# def proposal(request, pk=None):
#     if pk is not None:
#         instance = get_object_or_404(Contest, pk=pk)
#     else:
#         instance = None
#     form = ContestForm(
#         request.POST or None,
#         files=request.FILES or None,
#         instance=instance
#     )
#     context = {'form': form}
#     if form.is_valid():
#         form.save()
#     return render(request, 'contest/form.html', context)

# def proposal_list(request):
#     forms = Contest.objects.order_by('id')
#     paginator = Paginator(forms, 5)
#     page_number = request.GET.get('page')
#     page_obj = paginator.get_page(page_number)
#     context = {'page_obj': page_obj}
#     return render(request, 'contest/contest_list.html', context)

# def delete_contest(request, pk):
#     instance = get_object_or_404(Contest, pk=pk)
#     form = ContestForm(instance=instance)
#     context = {'form': form}
#     if request.method == 'POST':
#         instance.delete()
#         return redirect('contest:list')
#     return render(request, 'contest/form.html', context)
