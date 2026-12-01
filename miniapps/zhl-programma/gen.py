# -*- coding: utf-8 -*-
import html
PH = lambda s: '<span class="ph">%s</span>' % html.escape(s)
CTA = '<a class="btn" href="../zhl/">Хочу в программу</a>'

recog = ["Вы справляетесь со всем на свете, а себя в списке дел так и не нашли.",
"В работе и в «мужском мире» приходится выбирать, быть жёсткой или удобной, и женщина внутри от этого устала.",
"В отношениях повторяется один и тот же сценарий, только люди каждый раз новые.",
"Критика или давление выбивают вас на несколько дней.",
"Рядом с некоторыми женщинами вы теряете силы и не понимаете, куда они уходят.",
"Вы знаете, что способны на большее, но откладываете и сами себе мешаете."]
change = ["Решения принимаются из внутренней силы, и страх больше ими не руководит.",
"Интуиция отделяется от тревоги, и на неё можно опираться.",
"Роль жертвы или спасательницы остаётся в прошлом, чужие сценарии больше не отыгрываются.",
"В паре получается оставаться собой и говорить без взаимных обвинений.",
"Удовольствие, расслабление и свобода в теле возвращаются без чувства вины.",
"Личные границы выстроены, критика и давление переживаются спокойно.",
"С другими женщинами складывается поддержка вместо конкуренции.",
"Появляется свой план, как вести жизнь и распоряжаться ресурсами."]
blocks = [
("Скрытые сценарии женской психики","Почему я делаю то, что сама же потом не одобряю?",[
"амбивалентность, когда хочется противоположного и теряется контакт с собой",
"материнский комплекс и то, как детские сценарии выбирают вам партнёров и определяют, чувствуете ли вы себя защищённой",
"роли вечной жертвы и спасательницы, откуда они берутся и как из них выйти",
"манипуляции и игры в отношениях, в том числе те, в которых вы участвуете сами",
"негативные женские и мужские типажи и как не отдавать им свою энергию",
"как отличить здоровую интуицию от навязчивых страхов и тревоги"]),
("Вы и мужчина рядом","Как остаться собой в паре и не раствориться?",[
"почему пары выбирают друг друга, чтобы прожить старые раны, и как выбирать иначе",
"как говорить с партнёром честно и без взаимных обвинений",
"личные границы внутри отношений",
"распределение ролей и ответственности в семье и за детей",
"что происходит с классической семьёй и какие форматы зрелого союза двух независимых людей возможны"]),
("Тело, близость и удовольствие","Почему я не могу расслабиться и позволить себе радость?",[
"чем по-разному воспринимают близость мужчина и женщина",
"как стресс, обиды и комплексы гасят желание и энергию",
"чем отличаются влечение, привязанность и глубокая близость",
"четыре типа отношений в паре, от разрушающих до гармоничных",
"удовольствие как навык, который можно развить без чувства вины",
"женская энергия и эротизм"]),
("Опора, лидерство и личная власть","Как вести свою жизнь и не терять женственность?",[
"девичья и зрелая женственность в реалиях сегодняшнего дня",
"как выдерживать стресс, критику и внешнее давление",
"личное пространство, границы, здоровый нарциссизм и эстетика самовыражения",
"как одежда, стиль и ароматы влияют на уверенность",
"стратегическое мышление, планирование ресурсов и защита своих интересов",
"двадцать принципов экологичной власти, где экономическая независимость, внутренняя свобода и окружение работают на вас",
"отношения с другими женщинами без конкуренции, зависти и токсичных сравнений"]),
("Ресурс и состояние потока","Как жить из наполненности, а не из выживания?",[
"самотворчество, то есть как стать автором своей жизни",
"переход от постоянной борьбы к глубокому внутреннему спокойствию",
"забота о теле, эмоциональная гигиена и развитие ума как основа уверенности",
"внутренний компас, который помогает слышать себя и решать из внутренней силы"])]

def ul(items): return '<ul class="list">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'
bl = ''
for n,(t,q,items) in enumerate(blocks,1):
    bl += '<article class="card theme"><span class="tn">Блок %d</span><h3>%s</h3><p class="qq">%s</p>%s</article>' % (n,t,q,ul(items))

how = [PH("Длительность три месяца, старт [ДАТА]") ]
how_items = ['Длительность три месяца, старт 22 января.',
 '%s встреч с Виолой, каждая %s.' % (PH('[ЧИСЛО]'), PH('[ДЛИТЕЛЬНОСТЬ]')),
 PH('[ПРАКТИКИ И ЗАДАНИЯ, ЧИСЛО И ФОРМАТ]')+'.',
 PH('[ЧАТ УЧАСТНИЦ, ЕСЛИ ЕСТЬ]')+'.',
 PH('[ЗАПИСИ И СРОК ДОСТУПА]')+'.',
 PH('[КАК ЗАДАЮТСЯ ВОПРОСЫ ВИОЛЕ]')+'.']
how_html = '<ol class="nlist">' + ''.join('<li><span class="n">%d</span><p>%s</p></li>' % (i,t) for i,t in enumerate(how_items,1)) + '</ol>'

faq = [("Нужно ли быть на встречах в определённое время?", PH('[ОТВЕТ ПОСЛЕ ПОДТВЕРЖДЕНИЯ ФОРМАТА]')),
("Успею ли я, если у меня работа и семья?", PH('[ОТВЕТ ПОСЛЕ ПОДТВЕРЖДЕНИЯ НАГРУЗКИ В НЕДЕЛЮ]')),
("А если во время работы станет тяжело?","Так бывает, когда разбираешь то, что годами лежало нетронутым. Темп здесь ваш, никто не подгоняет."),
("Как оплатить, если я не плачу картой онлайн?", PH('[ОТВЕТ ПО ОПЛАТЕ]'))]
faq_html = ''.join('<details class="q"><summary>%s</summary><p>%s</p></details>' % f for f in faq)

PAGE = '''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#070d1f">
<title>Женщина-лидер. Программа Виолы Маро</title>
<meta name="description" content="Трёхмесячная программа Виолы Маро. Поставьте себя на первое место в своей жизни и оставайтесь при этом женщиной.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Golos+Text:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--night:#070d1f;--deep:#0b1533;--panel:#101d42;--line:#26376b;--line2:#3a4f8f;--text:#eef1fa;--muted:#a3afd0;--gold:#d9b877;--gold2:#ecd09a;--ivory:#f5f0e6;--ink:#101a3a;--ink2:#47507a}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--deep);color:var(--text);font:400 18px/1.55 "Golos Text",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
.in{max-width:1120px;margin:0 auto;padding:0 20px}.narrow{max-width:820px}
.sec{padding:64px 0}@media(min-width:760px){.sec{padding:96px 0}}
.s-night{background:var(--night)}.s-deep{background:var(--deep)}
.s-light{background:var(--ivory);color:var(--ink)}
h1,h2,h3{font-family:"Cormorant Garamond",Georgia,"Times New Roman",serif;font-weight:600;margin:0}
h2{font-size:clamp(38px,6vw,68px);line-height:1;letter-spacing:-.01em;margin-bottom:34px;text-wrap:balance}
h2 em,h1 em{font-style:italic;font-weight:500;color:var(--gold2)}
.s-light h2{color:var(--ink)}.s-light h2 em{color:#9a7424}
.eyebrow{display:inline-block;font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);border:1px solid rgba(217,184,119,.45);border-radius:999px;padding:7px 14px}
.lead{color:var(--muted);font-size:19px;margin:-14px 0 32px;max-width:36em}
.btn{display:flex;align-items:center;justify-content:center;width:100%;max-width:420px;min-height:62px;margin:34px 0 0;padding:14px 24px;font:600 19px/1.2 "Golos Text",sans-serif;text-align:center;text-decoration:none;color:#1a1407;background:linear-gradient(180deg,var(--gold2),var(--gold));border-radius:16px;transition:transform .15s,filter .15s}
.btn:hover{filter:brightness(1.07);transform:translateY(-1px)}.btn:focus-visible{outline:3px solid #fff;outline-offset:3px}
.center{text-align:center}.center .btn{margin-left:auto;margin-right:auto}
.ph{background:rgba(217,184,119,.18);border:1px dashed var(--gold);color:var(--gold2);border-radius:6px;padding:0 6px;font-weight:500}
.s-light .ph{background:#fbf0d3;color:#7a5a12;border-color:#c79a3c}
/* hero */
.hero{position:relative;overflow:hidden;padding:44px 0 64px;background:radial-gradient(900px 600px at 85% -10%,rgba(64,96,200,.38),transparent 60%),radial-gradient(700px 520px at -10% 105%,rgba(34,58,140,.45),transparent 62%),linear-gradient(180deg,var(--night),var(--deep))}
.hero-g{display:grid;gap:34px;align-items:center}
.facts{display:grid;grid-template-columns:1fr 1fr;gap:2px;position:relative;width:100%;max-width:440px;margin:0 auto}
.fact{background:rgba(255,255,255,.07);padding:22px 12px;text-align:center;font-size:18px;line-height:1.35;color:var(--text);display:flex;flex-direction:column;justify-content:center;min-height:92px}
.fact b{display:block;font-weight:700;font-size:19px}
.fact:first-child{border-radius:22px 10px 10px 22px}.fact:last-child{border-radius:10px 22px 22px 10px}
.dot{position:absolute;left:50%;top:50%;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:var(--gold2);box-shadow:0 0 16px rgba(236,208,154,.8)}
@media(max-width:420px){.fact{font-size:16px;padding:18px 8px}.fact b{font-size:17px}}
h1{font-size:clamp(58px,15vw,118px);line-height:.92;letter-spacing:-.015em;margin:26px 0 0}
.sub{margin:24px 0 0;font:500 clamp(24px,4.4vw,34px)/1.2 "Cormorant Garamond",Georgia,serif;font-style:italic;color:var(--text);max-width:22em}
.hero p.t{margin:20px 0 0;color:var(--muted);font-size:19px;max-width:30em}
.foto{position:relative;width:100%;aspect-ratio:4/5;max-width:460px;border-radius:24px;border:1px dashed var(--gold);background:linear-gradient(160deg,rgba(64,96,200,.22),rgba(16,29,66,.7));display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;color:var(--gold2);text-align:center;padding:20px;overflow:hidden}
.foto b{font:600 22px/1.1 "Cormorant Garamond",serif;letter-spacing:.04em;text-transform:uppercase}.foto span{font-size:14px;color:var(--muted)}
.foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
@media(min-width:900px){.hero{padding:72px 0 96px}.hero-g{grid-template-columns:7fr 5fr;gap:56px}.foto{justify-self:end}}
/* cards */
.grid{display:grid;gap:16px}@media(min-width:760px){.g2{grid-template-columns:1fr 1fr;gap:20px}}
.card{background:var(--panel);border:1px solid var(--line);border-radius:24px;padding:26px 24px}
.s-light .card{background:#fff;border-color:#e6dfcf;color:var(--ink)}
.card p{margin:0;font-size:17.5px;line-height:1.6}
.num{display:block;margin-bottom:14px;font:600 40px/1 "Cormorant Garamond",serif;color:var(--gold)}
.s-light .num{color:#9a7424}
.card.me{border-color:rgba(217,184,119,.4)}
.pod{margin:32px 0 0;padding:24px;border-radius:24px;background:linear-gradient(180deg,rgba(217,184,119,.14),rgba(217,184,119,.05));border:1px solid rgba(217,184,119,.4);font-size:19px;line-height:1.6}
.pod b{color:var(--gold2);font-weight:600}
/* итог */
.itog{display:grid;gap:10px;margin-top:32px;padding:30px 26px;border-radius:24px;background:var(--panel);border:1px solid var(--line2)}
.itog .eyebrow{justify-self:start}.itog p{margin:0;font:500 clamp(24px,3.6vw,32px)/1.25 "Cormorant Garamond",serif}
/* темы */
.stack{display:grid;gap:16px}
.theme h3{font-size:30px;line-height:1.1;margin:0 0 6px}
.tn{display:block;margin:0 0 10px;font:700 13px/1 "Golos Text",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
.theme .qq{margin:0 0 4px;color:var(--gold2);font:italic 500 22px/1.3 "Cormorant Garamond",serif}
.list{margin:14px 0 0;padding:0;list-style:none}
.list li{position:relative;padding-left:22px;margin-top:11px;font-size:17px;line-height:1.5}
.list li::before{content:"";position:absolute;left:0;top:.6em;width:7px;height:7px;border-radius:50%;background:var(--gold)}
.s-light .list li::before{background:#b08a3a}
/* нумерованный список */
.nlist{list-style:none;margin:0 auto;padding:0;max-width:820px}
.nlist li{display:flex;gap:20px;align-items:flex-start;padding:24px 0;border-top:1px solid var(--line)}
.nlist li:first-child{border-top:0;padding-top:0}
.n{flex:none;width:56px;font:600 56px/1 "Cormorant Garamond",serif;color:var(--gold)}
.nlist p{margin:0;font-size:19px;line-height:1.5;padding-top:8px}
/* о ведущей */
.about{display:grid;gap:28px;align-items:start}
.about p{margin:0 0 16px;font-size:18.5px;line-height:1.6}
.about .name{font:600 34px/1.1 "Cormorant Garamond",serif;color:var(--gold2);margin:0 0 16px}
@media(min-width:800px){.about{grid-template-columns:420px 1fr;gap:56px}}
/* отзывы / тарифы */
.slot{display:grid;place-items:center;min-height:170px;border:1px dashed var(--line2);border-radius:24px;padding:24px;text-align:center}
/* FAQ */
.faq{background:var(--panel);border:1px solid var(--line);border-radius:24px;padding:4px 24px}
.q{border-top:1px solid var(--line);padding:20px 0}.q:first-child{border-top:0}
.q summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px;font-weight:600;font-size:18px;line-height:1.4}
.q summary::-webkit-details-marker{display:none}
.q summary::after{content:"+";flex:none;font:400 30px/1 "Golos Text",sans-serif;color:var(--gold)}
.q[open] summary::after{content:"−"}
.q summary:focus-visible{outline:3px solid var(--gold);outline-offset:4px;border-radius:6px}
.q p{margin:14px 0 0;padding-right:36px;color:var(--muted);font-size:17px;line-height:1.6}
/* финал */
.final{text-align:center}.final h2{margin-bottom:18px}
.final .when{font:500 clamp(24px,4vw,32px)/1.3 "Cormorant Garamond",serif;color:var(--gold2)}
footer{background:var(--night);border-top:1px solid var(--line);padding:30px 0 40px;color:#6f7ca6;font-size:14px}
footer a{color:inherit}
</style>
</head>
<body>
<main>

<section class="hero" id="top"><div class="in hero-g">
  <div>
    <div class="facts"><div class="fact">Старт:<b>22 января</b></div><i class="dot"></i><div class="fact">Длительность:<b>3 месяца</b></div></div>
    <h1>Женщина<br><em>лидер</em></h1>
    <p class="sub">Поставьте себя на первое место в своей жизни и оставайтесь при этом женщиной</p>
    <p class="t">Вы можете перестать сражаться, прятаться и бояться и просто стать собой. Выстроить внутренние опоры и вернуть источник энергии, который у женщины свой, а не заёмный мужской.</p>
    __CTA__
  </div>
  <div class="foto" id="foto-hero" role="img" aria-label="Место под фото Виолы Маро"><b>Фото Виолы</b><span>место под фото (формат 4:5)</span></div>
</div></section>

<section class="sec s-light" id="uznaete"><div class="in narrow">
  <h2>Узнаёте <em>себя?</em></h2>
  <div class="grid">__RECOG__</div>
  <p class="pod" style="background:#fff;border-color:#e0cfa5;color:var(--ink)"><b style="color:#7a5a12">Всё это решается</b>, потому что за каждым пунктом стоит конкретный механизм психики, и его можно разобрать.</p>
</div></section>

<section class="sec s-night" id="izmenitsya"><div class="in">
  <h2>Что изменится<br>за <em>три месяца?</em></h2>
  <div class="grid g2">__CHANGE__</div>
  <div class="itog"><span class="eyebrow">Итог</span><p>Женщина, которая ведёт свою жизнь сама, опирается на себя и остаётся женщиной в работе, в семье и в отношениях.</p></div>
  <div class="center">__CTA__</div>
</div></section>

<section class="sec s-deep" id="programma"><div class="in narrow">
  <h2>Программа</h2>
  <p class="lead">Пять блоков. Виола ведёт вас от причин к опоре, а от опоры к состоянию, в котором силы не заканчиваются.</p>
  <div class="stack">__BLOCKS__</div>
</div></section>

<section class="sec s-night" id="kak"><div class="in narrow">
  <h2>Как проходит <em>программа?</em></h2>
  __HOW__
</div></section>

<section class="sec s-light" id="dlya-kogo"><div class="in narrow">
  <h2>Для кого эта <em>программа?</em></h2>
  <div class="card me"><p>Программа для вас, если вы давно заботитесь о других и хотите наконец заняться собой, если вам тесно в привычных ролях или если вы уже справляетесь и хотите расти.</p></div>
  <div class="card" style="margin-top:16px"><p>Если вы ищете быстрый способ заработать или переделать другого человека, программа вам не подойдёт, здесь работа идёт с вами.</p></div>
</div></section>

<section class="sec s-deep" id="vedet"><div class="in about">
  <div class="foto" id="foto-viola" role="img" aria-label="Место под фото Виолы Маро"><b>Фото Виолы</b><span>место под фото</span></div>
  <div>
    <h2>Кто <em>ведёт?</em></h2>
    <p class="name">Виола Маро</p>
    <p>Дипломированный психолог (СПбГУ), психотерапевт по образованию и по призванию. 25 лет профессиональной практики. Живёт в Италии.</p>
    <p>Идеолог и популяризатор концепции практической эмпатии, на которой построена вся её авторская линейка образовательных продуктов. Автор обучающих программ по психологии отношений и самореализации.</p>
    <p>Виола совмещает глубокую эмпатию с чёткой системной методологией, то есть остаётся гуманистом и при этом «технарём» в психологии.</p>
  </div>
</div></section>

<section class="sec s-night" id="otzyvy"><div class="in">
  <h2>Что говорят участницы <em>прошлых программ</em></h2>
  <div class="slot"><span class="ph">[МЕСТО ПОД ОТЗЫВЫ, ВСТАВИМ СКРИНЫ]</span></div>
</div></section>

<section class="sec s-deep" id="tarify"><div class="in narrow">
  <h2>Стоимость <em>и оплата</em></h2>
  <div class="slot"><span class="ph">[БЛОК ТАРИФОВ, ЗАПОЛНИМ ПОСЛЕ РАЗГОВОРА С ВИОЛОЙ]</span></div>
</div></section>

<section class="sec s-night" id="voprosy"><div class="in narrow">
  <h2>Вопросы <em>и ответы</em></h2>
  <div class="faq">__FAQ__</div>
</div></section>

<section class="sec s-deep final" id="zapis"><div class="in narrow">
  <h2>Как попасть <em>в программу?</em></h2>
  <p class="when">Старт __DATE__, мест __SEATS__.</p>
  __CTA__
</div></section>

</main>
<footer><div class="in">Виола Маро · Женщина-лидер. Страница в работе: жёлтые пометки в квадратных скобках заполним после разговора с Виолой.</div></footer>
</body>
</html>'''

recog_h = ''.join('<div class="card"><p>%s</p></div>' % t for t in recog)
change_h = ''.join('<div class="card"><span class="num">%d</span><p>%s</p></div>' % (i,t) for i,t in enumerate(change,1))
out = (PAGE.replace('__CTA__',CTA).replace('__DATE__','22 января').replace('__SEATS__',PH('[ЧИСЛО]'))
 .replace('__RECOG__',recog_h).replace('__CHANGE__',change_h).replace('__BLOCKS__',bl)
 .replace('__HOW__',how_html).replace('__FAQ__',faq_html))
open('index.html','w',encoding='utf-8').write(out)
print(len(out))
