from django.db.models.functions import Random
from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponseNotFound, HttpResponse, JsonResponse
import uuid
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, FormView, CreateView, UpdateView, DeleteView
from django.views import View
from store.forms import AddCarForm, CommentForm, UploadFileForm
from store.models import Car, Category, Comment, Feedback, Like, Tag
from store.utils import DataMixin
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from .utils import menu
from django.contrib import messages


def handle_uploaded_file(f):
    name = f.name
    ext = ''
    if '.' in name:
        ext = name[name.rindex('.'):]
        name = name[:name.rindex('.')]
    suffix = str(uuid.uuid4())
    with open(f"uploads/{name}_{suffix}{ext}", "wb+") as destination:
        for chunk in f.chunks():
            destination.write(chunk)


@login_required
def download(request):

    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            handle_uploaded_file(form.cleaned_data['file'])
    else:
        form = UploadFileForm()

    contact_list = Car.objects.all()
    paginator = Paginator(contact_list, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'menu': menu,
        'title': 'Загрузка файла',
        'form': form,
        'page_obj': page_obj
    }
    return render(request, 'store/test.html', context)


class AddCar(LoginRequiredMixin, PermissionRequiredMixin, DataMixin, CreateView):
    permission_required = 'store.add_car'
    model = Car
    template_name = 'store/add_car.html'
    success_url = reverse_lazy('cars')
    fields = '__all__'
    title_page = 'Добавление автомобиля'


class CarUpdateView(LoginRequiredMixin, PermissionRequiredMixin, DataMixin, UpdateView):
    permission_required = 'store.edit_car'
    model = Car
    template_name = "store/add_car.html"
    fields = '__all__'
    success_url = reverse_lazy('cars')
    title_page = 'Редактирование автомобиля'


class CarDeleteView(DataMixin, DeleteView):
    model = Car
    template_name = "store/delete_car.html"
    success_url = reverse_lazy('cars')
    title_page = 'Удаление автомобиля'


def index(request):
    random_car = Car.objects.order_by(Random()).first()
    context = {
        'random_car': random_car,
        'menu': menu,
    }
    return render(request, 'store/index.html', context)


class CarDetailView(DataMixin, DetailView):
    model = Car
    template_name = "store/detail.html"
    slug_url_kwarg = 'car_slug'
    context_object_name = 'car'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = context['car']
        context['menu'] = menu
        # Provide comments list and empty comment form for the template
        context['comments'] = (
            Comment.objects
            .filter(car=context['car'])
            .select_related('user')
        )
        context['comment_form'] = CommentForm()

        # Add likes information
        car = context['car']
        context['likes_count'] = car.likes.count()

        # Check if current user has liked this car
        if self.request.user.is_authenticated:
            context['user_liked'] = car.likes.filter(
                user=self.request.user
            ).exists()
        else:
            context['user_liked'] = False

        return context

    def get_object(self, queryset=None):
        return get_object_or_404(Car.stock, slug=self.kwargs[self.slug_url_kwarg])


class CarsView(DataMixin, ListView):
    model = Car
    template_name = "store/cars.html"
    context_object_name = 'cars'

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Автомобили'
        context['menu'] = menu
        return context

    def get_queryset(self):
        return Car.stock.all()


class CategoryViem(DataMixin, ListView):
    template_name = 'store/cars.html'
    context_object_name = 'cars'
    allow_empty = False

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        category = context['cars'][0].category
        context['title'] = f'Категория: {category.name}'
        context['menu'] = menu
        context['cat_selected'] = category.id
        return context

    def get_queryset(self):
        return Car.stock.filter(category__slug=self.kwargs['category_slug']).select_related('category')


class TagViem(DataMixin, ListView):
    template_name = 'store/cars.html'
    context_object_name = 'cars'
    allow_empty = False

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        tag = get_object_or_404(Tag, slug=self.kwargs['tag_slug'])
        context['title'] = f'Тег: {tag.name}'
        context['menu'] = menu
        context['cat_selected'] = None
        return context

    def get_queryset(self):
        return Car.stock.filter(tags__slug=self.kwargs['tag_slug']).select_related('category')


def page_not_found(request, exception):
    return HttpResponseNotFound('<h1>Страница не найдена :(</h1>')


@login_required
def like_car(request, car_slug):
    car = get_object_or_404(Car.stock, slug=car_slug)
    like, created = Like.objects.get_or_create(user=request.user, car=car)

    if not created:
        like.delete()

    return redirect('cars_detail', car_slug=car_slug)


class FeedbackView(DataMixin, View):
    template_name = 'store/feedback.html'

    def get(self, request):
        feedbacks = Feedback.objects.all().select_related('user')
        context = self.get_mixin_context({
            'title': 'Отзывы',
            'feedbacks': feedbacks,
        })
        return render(request, self.template_name, context)

    def post(self, request):
        if not request.user.is_authenticated:
            return redirect('login')

        text = request.POST.get('feedback_text')
        rating = request.POST.get('rating')

        if text and rating:
            Feedback.objects.create(
                user=request.user,
                text=text,
                rating=int(rating)
            )
            messages.success(request, 'Спасибо за ваш отзыв!')
        else:
            messages.error(request, 'Пожалуйста, заполните все поля.')

        return redirect('feedback')


class DeleteFeedback(LoginRequiredMixin, View):
    def post(self, request, feedback_id):
        feedback = get_object_or_404(Feedback, id=feedback_id)
        # Check if the user is the author of the feedback
        if feedback.user == request.user:
            feedback.delete()
            return redirect('feedback')
        return HttpResponseNotFound()


class EditFeedback(LoginRequiredMixin, View):
    def post(self, request, feedback_id):
        feedback = get_object_or_404(Feedback, id=feedback_id)
        # Check if the user is the author of the feedback
        if feedback.user == request.user:
            text = request.POST.get('text')
            rating = request.POST.get('rating')
            if text and rating:
                feedback.text = text
                feedback.rating = rating
                feedback.save()
                return JsonResponse({
                    'status': 'success',
                    'text': feedback.text,
                    'rating': feedback.rating
                })
        return JsonResponse({'status': 'error'}, status=400)


class DeleteComment(LoginRequiredMixin, View):
    def post(self, request, comment_id):
        comment = get_object_or_404(Comment, id=comment_id)
        if comment.user == request.user:
            car_slug = comment.car.slug
            comment.delete()
            return redirect('cars_detail', car_slug=car_slug)
        return HttpResponseNotFound()


class EditComment(LoginRequiredMixin, View):
    def post(self, request, comment_id):
        comment = get_object_or_404(Comment, id=comment_id)
        if comment.user == request.user:
            text = request.POST.get('text')
            if text:
                comment.text = text
                comment.save()
                return JsonResponse({'status': 'success', 'text': comment.text})
        return JsonResponse({'status': 'error'}, status=400)


class AddComment(LoginRequiredMixin, View):
    def post(self, request, car_slug):
        car = get_object_or_404(Car.stock, slug=car_slug)
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.car = car
            comment.user = request.user
            comment.save()
        return redirect('cars_detail', car_slug=car_slug)
