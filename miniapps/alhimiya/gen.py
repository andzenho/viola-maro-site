# -*- coding: utf-8 -*-
# Лендинг «Алхимия». Собирает index.html. Тексты дословно из ТЗ (Страницы-к-публикации нет, ТЗ у владельца).
import re
PAY = '#oplata'          # ссылка оплаты — будет передана
OFFER = '#oferta'        # оферта — будет передана
PRIVACY = '#privacy'     # политика — будет передана

def svg(p, cls='ic'):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, p)
I = {
 'msg': '<path d="M21 4L3 11l6 2 2 6 3-4 5 4z"/>',
 'coin': '<circle cx="12" cy="12" r="9"/><path d="M9 9h4.5a2 2 0 0 1 0 4H9V8v9M8 15h5"/>',
 'audio': '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
 'spark': '<path d="M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2z"/>',
 'chat':  '<path d="M4 5h16v11H9l-5 4z"/>',
 'cal':   '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'sun':   '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 'feather':'<path d="M20 4c-8 0-14 6-14 14v2"/><path d="M6 14h8"/><path d="M9 9h8"/>',
 'pin':   '<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 'heart': '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
}

def chips():
    return ('<ul class="mini">'
      '<li>%s<span>Аудио Виолы</span></li><li>%s<span>Практики дня</span></li><li>%s<span>Общий чат</span></li></ul>'
      % (svg(I['audio']), svg(I['spark']), svg(I['chat'])))

DAYS = [
 ('lead','25 декабря','Свинец','Освобождаем место','Новый год любит свободное место. Поэтому начинаем с большой весёлой расчистки!',
  ['Снимаем тяжёлое пальто уходящего года и выходим на воздух','Оставляем в старом году всё, что тянуло вниз','Отпускаем мысли, которые ходят по кругу, и старые «надо»','Выдыхаем вместе и чувствуем, как становится легко']),
 ('fire','26 декабря','Огонь','Зажигаем желания','Свинец позади, самое время зажечь огонь!',
  ['Разрешаем себе хотеть, и по-большому, и по-маленькому, и самое смелое тоже','Видим свой новый год ярким, как огни на ёлке','Огонь переплавляет «хочу» в понятные шаги','Делимся огоньками и зажигаем друг друга']),
 ('gold','27 декабря','Золото','Берём лучшее и поднимаем тост','Финал и праздник!',
  ['Находим золото года в победах, радостях и тёплых моментах','Берём с собой лучшее и уходим в новый год с планом','Поднимаем тост за уходящий год и за новый, так, как положено заканчивать праздник','Слушаем тёплые слова Виолы на прощание']),
]
days_h = ''
for k,d,n,sub,lead,items in DAYS:
    days_h += ('<article class="mc %s reveal">'
      '<p class="mcd">%s</p><h3 class="mcn">%s</h3><h4 class="mcs">%s</h4><p class="mcl">%s</p>'
      '<ul class="mcli">%s</ul>%s</article>'
      % (k, d, n, sub, lead, ''.join('<li>%s</li>' % i for i in items), chips()))

HOW = [
 ('cal','Даты','25, 26 и 27 декабря: три дня подряд, прямо перед Новым годом.',''),
 ('audio','Каждый день','Аудио от Виолы Маро и авторские специально разработанные практики для новогодней программы «Алхимия».',''),
 ('feather','Совсем легко','15–25 минут в день. Никаких уроков и домашних заданий: слушай и делай в своём темпе, когда удобно.',''),
 ('pin','Где','Всё проходит в закрытом канале в Telegram или Max. Выбери, где тебе удобнее: содержимое одинаковое.',
  '<div class="msg"><div class="mi"><span class="mlogo" id="icon-telegram">TG</span><b>Telegram</b></div><div class="mi"><span class="mlogo" id="icon-max">MAX</span><b>Max</b></div></div>'),
 ('heart','Вместе','Общий чат участниц: делись тем, что получилось, и поддерживай других.',''),
]
how_h = ''.join('<div class="row reveal"><span class="ri">%s</span><div><h3>%s</h3><p>%s</p>%s</div></div>' % (svg(I[i]),t,x,extra) for i,t,x,extra in HOW)

PRICE = ['Три праздничных дня','Аудио Виолы Маро','Авторские практики на каждый день','Закрытый канал и общий чат','Старт 25 декабря']
price_h = ''.join('<li>%s<span>%s</span></li>' % (svg(I['check'],'ck'),t) for t in PRICE)

WAVE = '<div class="wave" aria-hidden="true"><svg viewBox="0 0 1200 40" preserveAspectRatio="none"><path d="M0 20 C 100 2, 200 38, 300 20 S 500 2, 600 20 S 800 38, 900 20 S 1100 2, 1200 20" /></svg></div>'
GARLAND = '<div class="garland" aria-hidden="true"><div class="gph"><span>место под гирлянду: еловые ветки со снегом сверху, тёплые огоньки, шары на нитях снизу. Широкая бесшовная PNG-картинка на прозрачном фоне.</span></div></div>'

FEAT = [('spark','Авторские практики','Виолы Маро'),('msg','Закрытый канал','в Telegram и Max'),('coin','Всего 990 ₽','12 $ · 11 €')]
feat_h = ''.join('<div class="feat">%s<div><b>%s</b><span>%s</span></div></div>' % (svg(I[i],'fi'),a,b) for i,a,b in FEAT)
PAGE = open('page.tpl', encoding='utf-8').read()
out = (PAGE.replace('__FEAT__', feat_h).replace('__DAYS__', days_h).replace('__HOW__', how_h).replace('__PRICE__', price_h)
       .replace('__GARLAND__', GARLAND).replace('__WAVE__', WAVE).replace('__PAY__', PAY).replace('__OFFER__', OFFER).replace('__PRIVACY__', PRIVACY))

# Без висячих предлогов, союзов и частиц
SHORT = 'в|во|и|а|но|да|с|со|к|ко|у|о|об|от|до|на|за|по|из|не|ни|для|при|без|над|под|про|что|как|или|то|их|её|вы|я|мы|ты|он|она|это|так|уже|если|чем|чтобы|где|когда|все|всё|свой|свои|тебя|тебе'
_a = re.compile(r'(?<![\w\-])(' + SHORT + r')\s+(?=[\w«(])', re.I)
_b = re.compile(r'\s+(же|ли|бы)(?![\w\-])', re.I)
def nb(t):
    for _ in range(2): t = _a.sub(lambda m: m.group(1) + ' ', t)
    t = _b.sub(lambda m: ' ' + m.group(1), t)
    return re.sub(r'\s+([—–])\s', ' \\1 ', t)
parts = re.split(r'(<style.*?</style>|<script.*?</script>|<[^>]+>)', out, flags=re.S)
out = ''.join(p if p.startswith('<') else nb(p) for p in parts)
open('index.html', 'w', encoding='utf-8').write(out)
print(len(out))
