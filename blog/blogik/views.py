from django.core.mail import send_mail
from django.shortcuts import render, get_object_or_404
from .models import Post
from django.http import Http404
from django.core.paginator import Paginator
from django.views.generic import ListView
from .forms import EmailPostForm


def post_list(request):
    posts_list = Post.published.all()
    # Постраничная разбивка с 3 постами на страницу
    paginator = Paginator(posts_list,3)
    page_num = request.GET.get('page',1)
    posts = paginator.get_page(page_num)
    return render(request,
                  'blogik/post/list.html',
                  {'posts': posts})

class PostListView(ListView):
    """Альтернативное представление списка постов"""

    queryset = Post.published.all()
    #model = Post заменяет выше написанное на типовое Post.objects.all()
    context_object_name = 'posts'
    paginate_by = 3
    template_name = 'blogik/post/list.html'

    def get_context_data(self, **kwargs):

        """метод обработки ошибок"""
        context = super().get_context_data(**kwargs)
        # получаем номер страницы
        page_num = self.request.GET.get('page',1)
        # создаем Paginator
        paginator = context['paginator']
        # get_page() безопасно обрабатывает ошибки
        page = paginator.get_page(page_num)
        self.object_list = self.get_queryset()

        # передаем в контекст

        # context['page_obj'] = page
        # context['posts'] = page
        return context


def post_detail(request, year, month, day, post_slug):
    post_obj = get_object_or_404(Post.published,
                          slug = post_slug,
                          publish__year=year,# publish поле из модели, которое содержит полную дату
                          publish__month=month,
                          publish__day=day,
                          ) #ORM запросы в SQL поэтом двойное __ (лукап)

    return render(request,
                  'blogik/post/detail.html',
                  {'post': post_obj})


def who_post(request):
    who = Post.ooo.all()

    return render(request,
                  'blogik/post/list.html',
                  {'posts':who})

def post_share(request, post_id):# извлечь пост по идентификатору id
    """ «Поделиться постом по email» """
    post = get_object_or_404(Post,
                         id=post_id,
                         status=Post.Status.PUBLISHED
                         )
    sent = False

    if request.method == 'POST':
        """ Форма была передана на обработку"""
        form = EmailPostForm(request.POST)
        if form.is_valid():
            """ Поля формы успешно прошли валидацию"""
            cd = form.cleaned_data # создаем словарь с очищенными данными
            post_url = request.build_absolute_uri(post.get_absolute_url())# чтобы в письме была кликабельная ссылка.
            subject = f"{cd['name']} рекомендует вам прочитать {post.title}"
            message = f"Прочитай {post.title} из {post_url}\n\n{cd['name']}\
             оставил комментарий {cd['comments']}" # сообщение в письме
            send_mail(subject, message, 'o1egov77@yandex.ru',[cd['to']])
            """ ...отправить электронное письмо"""
            sent = True
    else:
        form = EmailPostForm()
    return render(request, 'blogik/post/share.html',
                      {'post': post, 'form': form, 'sent': sent})