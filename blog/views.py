from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render

from .forms import GuestbookEntryForm
from .models import GuestbookEntry

POSTS = [
    {
        'id': 1,
        'title': 'Утренний свет на кухне',
        'date': '2 марта 2026',
        'image': 'blog/img/post-kitchen.jpg',
        'excerpt': 'Пока чайник шумит, кухня успевает стать самой честной комнатой в доме.',
        'paragraphs': [
            'Я встаю раньше будильника, если ночью шёл дождь. На подоконнике остаётся узкая полоса света, и в ней видно пыль, крошки и край чашки, которую вчера забыла убрать.',
            'В этой полосе нет ничего важного. Именно поэтому я её и записываю: блог для меня — не лента событий, а место, куда можно положить обычное утро, чтобы оно не растворилось к обеду.',
            'Чай сегодня слишком крепкий. Это тоже стоит оставить.',
        ],
    },
    {
        'id': 2,
        'title': 'Три полки, которые держат дом',
        'date': '18 марта 2026',
        'image': 'blog/img/post-shelves.jpg',
        'excerpt': 'Книги стоят не по цвету и не по росту. Они стоят по тому, к кому хочется вернуться.',
        'paragraphs': [
            'На первой полке — то, что можно открыть на любой странице: письма, короткие рассказы, поваренная книга с пятном от варенья на главе про тесто.',
            'Вторая полка тяжелее. Там книги, которые я дочитываю медленно и иногда бросаю на середине, чтобы пожить с ними рядом, а не проглотить за выходные.',
            'Третья почти пустая. Я оставляю её для книг, которых ещё нет дома. Пустое место тоже часть библиотеки: оно напоминает, что чтение не заканчивается последней обложкой.',
        ],
    },
    {
        'id': 3,
        'title': 'Город после дождя',
        'date': '4 апреля 2026',
        'image': 'blog/img/post-rain.jpg',
        'excerpt': 'Асфальт темнеет, вывески становятся ярче, и привычная улица на полчаса делается чужой.',
        'paragraphs': [
            'После дождя я иду длинной дорогой, хотя короткая никуда не делась. В лужах отражается не всё небо, а только кусок провода и край крыши.',
            'Город в такую погоду говорит тише. Слышно, как из булочной выходит человек и как где-то далеко троллейбус снимает искру с провода.',
            'Домой я возвращаюсь с мокрыми манжетами и одной фразой, которую хочется записать, пока она не высохла вместе с улицей.',
        ],
    },
]


def get_post(post_id):
    for post in POSTS:
        if post['id'] == post_id:
            return post
    raise Http404('Запись не найдена')


def home(request):
    return render(request, 'blog/home.html', {'posts': POSTS})


def about(request):
    return render(request, 'blog/about.html')


def post(request, post_id):
    return render(request, 'blog/post.html', {'post': get_post(post_id)})


def guestbook(request):
    if request.method == 'POST':
        form = GuestbookEntryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Спасибо! Отзыв появится на странице после того, как администратор его проверит.',
            )
            return redirect('guestbook')
    else:
        form = GuestbookEntryForm()

    entries = GuestbookEntry.objects.filter(is_checked=True)
    return render(request, 'blog/guestbook.html', {
        'form': form,
        'entries': entries,
    })
