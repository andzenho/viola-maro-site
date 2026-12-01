# -*- coding: utf-8 -*-
# Вариант 2 страницы «Женщина-лидер»: светлый, сине-стальной (референс с Behance). Собирает v2/index.html.
import html
PH = lambda s: '<span class="ph">%s</span>' % html.escape(s)
CTA = '<a class="btn" href="../../zhl/">Хочу в программу</a>'

recog = ["Вы справляетесь <b>со всем на свете</b>, а <b>себя в списке дел</b> так и не нашли.",
"В работе и в «мужском мире» приходится выбирать, <b>быть жёсткой или удобной</b>, и женщина внутри от этого устала.",
"В отношениях повторяется <b>один и тот же сценарий</b>, только люди каждый раз новые.",
"<b>Критика или давление</b> выбивают вас на несколько дней.",
"Рядом с некоторыми женщинами вы <b>теряете силы</b> и не понимаете, куда они уходят.",
"Вы знаете, что способны на большее, но <b>откладываете и сами себе мешаете</b>."]

I = {
'spark':'<path d="M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2z"/>',
'eye':'<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
'unlock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 7.6-1.7"/>',
'rings':'<circle cx="9" cy="12" r="5"/><circle cx="15" cy="12" r="5"/>',
'leaf':'<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19l7-7"/>',
'shield':'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>',
'heart':'<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
'chart':'<path d="M4 20h16"/><path d="M7 16l4-4 3 3 5-6"/><path d="M15 9h4v4"/>'}
def icon(k): return '<span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span>' % I[k]

change = [('spark',"<b>Решения</b> принимаются из внутренней силы, и страх больше ими не руководит."),
('eye',"<b>Интуиция</b> отделяется от тревоги, и на неё можно опираться."),
('unlock',"<b>Роль жертвы или спасательницы</b> остаётся в прошлом, чужие сценарии больше не отыгрываются."),
('rings',"<b>В паре</b> получается оставаться собой и говорить без взаимных обвинений."),
('leaf',"<b>Удовольствие, расслабление и свобода</b> в теле возвращаются без чувства вины."),
('shield',"<b>Личные границы</b> выстроены, критика и давление переживаются спокойно."),
('heart',"<b>С другими женщинами</b> складывается поддержка вместо конкуренции."),
('chart',"Появляется <b>свой план</b>, как вести жизнь и распоряжаться ресурсами.")]

blocks = [
("Скрытые сценарии женской психики","Почему я делаю то, что сама же потом не одобряю?",[
"<b>амбивалентность</b>, когда хочется противоположного и теряется контакт с собой",
"<b>материнский комплекс</b> и то, как детские сценарии выбирают вам партнёров и определяют, чувствуете ли вы себя защищённой",
"<b>роли вечной жертвы и спасательницы</b>, откуда они берутся и как из них выйти",
"<b>манипуляции и игры</b> в отношениях, в том числе те, в которых вы участвуете сами",
"<b>негативные женские и мужские типажи</b> и как не отдавать им свою энергию",
"как отличить <b>здоровую интуицию</b> от навязчивых страхов и тревоги"]),
("Вы и мужчина рядом","Как остаться собой в паре и не раствориться?",[
"почему пары выбирают друг друга, чтобы <b>прожить старые раны</b>, и как выбирать иначе",
"как говорить с партнёром <b>честно и без взаимных обвинений</b>",
"<b>личные границы</b> внутри отношений",
"<b>распределение ролей</b> и ответственности в семье и за детей",
"что происходит с классической семьёй и какие форматы <b>зрелого союза</b> двух независимых людей возможны"]),
("Тело, близость и удовольствие","Почему я не могу расслабиться и позволить себе радость?",[
"чем по-разному <b>воспринимают близость</b> мужчина и женщина",
"как <b>стресс, обиды и комплексы</b> гасят желание и энергию",
"чем отличаются <b>влечение, привязанность и глубокая близость</b>",
"<b>четыре типа отношений</b> в паре, от разрушающих до гармоничных",
"<b>удовольствие как навык</b>, который можно развить без чувства вины",
"<b>женская энергия</b> и эротизм"]),
("Опора, лидерство и личная власть","Как вести свою жизнь и не терять женственность?",[
"<b>девичья и зрелая женственность</b> в реалиях сегодняшнего дня",
"как выдерживать <b>стресс, критику</b> и внешнее давление",
"<b>личное пространство</b>, границы, здоровый нарциссизм и эстетика самовыражения",
"как <b>одежда, стиль и ароматы</b> влияют на уверенность",
"<b>стратегическое мышление</b>, планирование ресурсов и защита своих интересов",
"<b>двадцать принципов экологичной власти</b>, где экономическая независимость, внутренняя свобода и окружение работают на вас",
"<b>отношения с другими женщинами</b> без конкуренции, зависти и токсичных сравнений"]),
("Ресурс и состояние потока","Как жить из наполненности, а не из выживания?",[
"<b>самотворчество</b>, то есть как стать автором своей жизни",
"переход от постоянной борьбы к <b>глубокому внутреннему спокойствию</b>",
"<b>забота о теле</b>, эмоциональная гигиена и развитие ума как основа уверенности",
"<b>внутренний компас</b>, который помогает слышать себя и решать из внутренней силы"])]

how_items = ['<b>Длительность</b> три месяца, старт 17 января.',
 '%s <b>встреч с Виолой</b>, каждая %s.' % (PH('[ЧИСЛО]'), PH('[ДЛИТЕЛЬНОСТЬ]')),
 PH('[ПРАКТИКИ И ЗАДАНИЯ, ЧИСЛО И ФОРМАТ]')+'.',
 PH('[ЧАТ УЧАСТНИЦ, ЕСЛИ ЕСТЬ]')+'.',
 PH('[ЗАПИСИ И СРОК ДОСТУПА]')+'.',
 PH('[КАК ЗАДАЮТСЯ ВОПРОСЫ ВИОЛЕ]')+'.']

faq = [("Нужно ли быть на встречах в определённое время?", PH('[ОТВЕТ ПОСЛЕ ПОДТВЕРЖДЕНИЯ ФОРМАТА]')),
("Успею ли я, если у меня работа и семья?", PH('[ОТВЕТ ПОСЛЕ ПОДТВЕРЖДЕНИЯ НАГРУЗКИ В НЕДЕЛЮ]')),
("А если во время работы станет тяжело?","Так бывает, когда разбираешь то, что годами лежало нетронутым. Темп здесь ваш, никто не подгоняет."),
("Как оплатить, если я не плачу картой онлайн?", PH('[ОТВЕТ ПО ОПЛАТЕ]'))]

recog_h = ''.join('<div class="was"><p>%s</p></div>' % t for t in recog)
change_h = ''.join('<div class="card ic">%s<p>%s</p></div>' % (icon(k), t) for k,t in change)
blocks_h = ''.join('<article class="card day"><div class="chip">Блок %d</div><h3>%s</h3><p class="qq">%s</p><ul class="chev">%s</ul></article>'
   % (n,t,q,''.join('<li>%s</li>' % i for i in it)) for n,(t,q,it) in enumerate(blocks,1))
how_h = '<ul class="arr">' + ''.join('<li>%s</li>' % t for t in how_items) + '</ul>'
faq_h = ''.join('<details class="q"><summary>%s</summary><p>%s</p></details>' % f for f in faq)

PAGE = r'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#f6f2ea">
<title>Женщина-лидер. Программа Виолы Маро</title>
<meta name="description" content="Программа Виолы Маро. Поставьте себя на первое место в своей жизни и оставайтесь при этом женщиной.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poiret+One&family=Golos+Text:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#f6f2ea;--card:#fff;--soft:#f3ead7;--soft2:#ece0c6;--steel:#14234f;--steel2:#c29a4e;--gold:#d9b877;--gold2:#ecd09a;--ink:#101a3a;--ink2:#4a5372;--mute:#8a8fa3;--coral:#c29a4e;--shadow:0 24px 60px -24px rgba(16,26,58,.22),0 2px 8px rgba(16,26,58,.05)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 18px/1.55 "Golos Text",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;overflow-x:clip;position:relative}
body::before{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;background:
 radial-gradient(420px 320px at 92% 8%,rgba(217,184,119,.28),transparent 70%),
 radial-gradient(520px 420px at 4% 40%,rgba(64,96,200,.12),transparent 70%),
 radial-gradient(460px 380px at 96% 78%,rgba(217,184,119,.22),transparent 70%),var(--bg)}
b{font-weight:700;color:var(--ink)}
.in{max-width:1180px;margin:0 auto;padding:0 16px}
.sec{padding:28px 0}
.panel{background:var(--card);border-radius:32px;box-shadow:var(--shadow);padding:36px 22px}
@media(min-width:760px){.sec{padding:40px 0}.panel{padding:64px 60px;border-radius:40px}}
.disp{font-family:"Poiret One","Golos Text",sans-serif;font-weight:400;text-transform:uppercase;color:var(--steel);-webkit-text-stroke:1.6px var(--steel);letter-spacing:.01em;line-height:.98;margin:0;text-wrap:balance}
h2.disp{font-size:clamp(36px,7vw,72px);margin-bottom:30px}
.lead{font-size:clamp(20px,2.4vw,26px);line-height:1.3;color:var(--ink2);margin:0 0 28px;max-width:30em}
.lead b{font-weight:700}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:62px;padding:16px 38px;font:600 18px/1.2 "Golos Text",sans-serif;text-decoration:none;text-transform:uppercase;letter-spacing:.06em;color:#1a1407;background:linear-gradient(180deg,var(--gold2),var(--gold));border-radius:999px;box-shadow:0 14px 30px -12px rgba(176,138,58,.7);transition:transform .15s,filter .15s}
.btn:hover{filter:brightness(1.08);transform:translateY(-1px)}.btn:focus-visible{outline:3px solid var(--steel);outline-offset:3px}
@media(max-width:520px){.btn{width:100%;padding:16px 20px;font-size:16px}}
.ph{background:#fdecd9;border:1px dashed #d58a4c;color:#8a4a17;border-radius:6px;padding:0 6px;font-weight:500}
.center{text-align:center}
/* hero */
.hero{display:grid;gap:30px;align-items:center}
.facts{display:grid;grid-template-columns:1fr 1fr;gap:2px;position:relative;width:100%;max-width:440px;margin:0 auto 30px}
.fact{background:var(--soft);padding:20px 10px;text-align:center;font-size:17px;line-height:1.35;color:var(--ink2);min-height:88px;display:flex;flex-direction:column;justify-content:center}
.fact b{display:block;font-size:19px}
.fact:first-child{border-radius:22px 10px 10px 22px}.fact:last-child{border-radius:10px 22px 22px 10px}
.dot{position:absolute;left:50%;top:50%;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:var(--gold);box-shadow:0 0 16px rgba(217,184,119,.95)}
h1.disp{font-size:clamp(56px,13vw,124px);-webkit-text-stroke:2.2px var(--steel)}
.sub{margin:22px 0 0;font-size:clamp(20px,2.6vw,26px);line-height:1.3;font-weight:700;color:var(--ink)}
.t{margin:16px 0 30px;color:var(--ink2);font-size:18px;max-width:32em}
.foto{position:relative;width:100%;aspect-ratio:4/5;max-width:460px;margin:0 auto;border-radius:32px;background:linear-gradient(160deg,var(--soft),var(--soft2));border:1.5px dashed var(--steel2);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;text-align:center;color:var(--steel);overflow:hidden}
.foto b{font:400 26px/1 "Poiret One",sans-serif;-webkit-text-stroke:.8px var(--steel);color:var(--steel);text-transform:uppercase}
.foto span{font-size:14px;color:var(--mute)}
.foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
@media(min-width:900px){.hero{grid-template-columns:7fr 5fr;gap:56px}}
/* синяя полоса «было» */
.band{border-radius:32px;padding:40px 18px;background:radial-gradient(700px 420px at 90% -10%,rgba(64,96,200,.45),transparent 60%),radial-gradient(600px 400px at -10% 110%,rgba(34,58,140,.5),transparent 62%),linear-gradient(180deg,#0b1533,#070d1f);box-shadow:var(--shadow);position:relative;overflow:hidden}
.band::after{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(520px 300px at 80% 0%,rgba(217,184,119,.12),transparent 70%)}
.band .disp{color:var(--gold2);-webkit-text-stroke-color:var(--gold2);text-align:center}
@media(min-width:760px){.band{padding:64px 60px;border-radius:40px}}
.wasgrid{display:grid;gap:14px;position:relative;z-index:1}
@media(min-width:760px){.wasgrid{grid-template-columns:1fr 1fr;gap:18px}}
.was{background:#e9ecf4;border-radius:22px;padding:24px 24px}
.was p{margin:0;color:var(--mute);font-size:18px;line-height:1.5}
.was b{color:#5e6c84}
.now{position:relative;z-index:1;margin-top:18px;background:#fff;border-radius:22px;padding:26px 24px;font-size:19px;line-height:1.5}
.now .tag{font-weight:700;color:#9a7424;text-transform:uppercase;letter-spacing:.02em}
/* карточки с иконкой */
.intro{display:grid;gap:22px;margin-bottom:22px}
.grid4{display:grid;gap:16px}
@media(min-width:640px){.grid4{grid-template-columns:1fr 1fr}}
@media(min-width:1000px){.grid4{grid-template-columns:repeat(4,1fr);gap:20px}}
.card{background:var(--card);border-radius:24px;box-shadow:var(--shadow);padding:26px 24px}
.ic{display:flex;flex-direction:column;gap:34px;min-height:220px}
.ic p{margin:auto 0 0;font-size:17.5px;line-height:1.45;color:var(--ink2)}
.ico{display:grid;place-items:center;width:56px;height:56px;border-radius:12px;background:var(--soft)}
.ico svg{width:28px;height:28px;fill:none;stroke:var(--steel2);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.itog{margin-top:22px;display:grid;gap:22px;align-items:center}
.itog p{margin:0;font-size:clamp(22px,3vw,34px);line-height:1.25;color:var(--ink2)}
@media(min-width:900px){.itog{grid-template-columns:1fr auto;gap:40px}}
/* программа */
.days{display:grid;gap:18px}
@media(min-width:760px){.days{grid-template-columns:1fr 1fr}}
@media(min-width:1100px){.days{grid-template-columns:repeat(3,1fr)}}
.day{padding:22px 22px 28px}
.chip{background:linear-gradient(180deg,#f6eedd,#efe3c8);border-radius:16px;padding:20px 12px;text-align:center;font-size:20px;letter-spacing:.06em;text-transform:uppercase;color:var(--steel);box-shadow:0 10px 24px -14px rgba(176,138,58,.55)}
.day h3{margin:24px 0 6px;font-size:22px;line-height:1.25;font-weight:700}
.qq{margin:0 0 6px;color:#9a7424;font-size:17px;font-style:italic}
.chev{list-style:none;margin:10px 0 0;padding:0}
.chev li{position:relative;padding-left:34px;margin-top:14px;font-size:16.5px;line-height:1.45;color:var(--ink2)}
.chev li::before{content:"";position:absolute;left:0;top:2px;width:18px;height:18px;border:1.5px solid #d3b57a;border-radius:50%}
.chev li::after{content:"";position:absolute;left:6px;top:8px;width:5px;height:5px;border-right:1.5px solid #d3b57a;border-top:1.5px solid #d3b57a;transform:rotate(45deg)}
/* стрелки */
.arr{list-style:none;margin:0;padding:0}
.arr li{position:relative;padding-left:44px;margin-top:22px;font-size:clamp(19px,2.2vw,24px);line-height:1.35;color:var(--ink2)}
.arr li:first-child{margin-top:0}
.arr li::before{content:"↘";position:absolute;left:4px;top:0;color:var(--steel2);font-size:1em}
.two{display:grid;gap:30px;align-items:start}
@media(min-width:900px){.two{grid-template-columns:5fr 7fr;gap:60px}}
/* для кого: пара на синем */
.pair{display:grid;gap:14px;position:relative;z-index:1}
@media(min-width:760px){.pair{grid-template-columns:1fr 1fr;gap:0}.pair .was{border-radius:22px 0 0 22px}.pair .now{border-radius:22px;margin:0 0 0 -2px}}
.pair .now{margin-top:0}
/* о ведущей */
.about{display:grid;gap:30px;align-items:center}
.about p{margin:0 0 16px;font-size:18px;line-height:1.6;color:var(--ink2)}
.about .name{font-size:26px;font-weight:700;color:var(--ink);margin:0 0 14px}
@media(min-width:900px){.about{grid-template-columns:5fr 7fr;gap:60px}}
.slot{display:grid;place-items:center;min-height:180px;border:1.5px dashed #d8c39a;border-radius:24px;padding:24px;text-align:center;background:#fbf8f2}
/* FAQ */
.faq{display:grid;gap:12px}
.q{background:#fff;border-radius:22px;box-shadow:var(--shadow);padding:22px 24px}
.q summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px;font-weight:700;font-size:18px;line-height:1.4}
.q summary::-webkit-details-marker{display:none}
.q summary::after{content:"+";flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--soft);color:var(--steel);font:400 24px/1 "Golos Text",sans-serif}
.q[open] summary::after{content:"−"}
.q summary:focus-visible{outline:3px solid var(--steel2);outline-offset:4px;border-radius:8px}
.q p{margin:14px 0 0;color:var(--ink2);font-size:17px;line-height:1.6}
.final .when{font-size:clamp(20px,2.6vw,26px);color:#fff;margin:-10px 0 30px;position:relative;z-index:1}
.final .btn{position:relative;z-index:1}
footer{padding:20px 0 40px;color:var(--mute);font-size:14px;text-align:center}
</style>
</head>
<body>
<main>

<section class="sec"><div class="in"><div class="panel hero">
  <div>
    <div class="facts"><div class="fact">Старт:<b>17 января</b></div><i class="dot"></i><div class="fact">Длительность:<b>3 месяца</b></div></div>
    <h1 class="disp">Женщина-<br>лидер</h1>
    <p class="sub">Поставьте себя на первое место в своей жизни и оставайтесь при этом женщиной</p>
    <p class="t">Вы можете перестать сражаться, прятаться и бояться и просто стать собой. Выстроить внутренние опоры и вернуть источник энергии, который у женщины свой, а не заёмный мужской.</p>
    __CTA__
  </div>
  <div class="foto" id="foto-hero" role="img" aria-label="Место под фото Виолы Маро"><b>Фото Виолы</b><span>место под фото (формат 4:5)</span></div>
</div></div></section>

<section class="sec" id="uznaete"><div class="in"><div class="band">
  <h2 class="disp">Узнаёте себя?</h2>
  <div class="wasgrid">__RECOG__</div>
  <div class="now"><span class="tag">Всё это решается</span> — потому что за каждым пунктом стоит конкретный механизм психики, и его можно разобрать.</div>
</div></div></section>

<section class="sec" id="izmenitsya"><div class="in">
  <div class="intro"><h2 class="disp" style="margin:0">Что изменится за три месяца?</h2></div>
  <div class="grid4">__CHANGE__</div>
  <div class="panel itog"><p><b>Итог:</b> женщина, которая ведёт свою жизнь сама, опирается на себя и остаётся женщиной в работе, в семье и в отношениях.</p>__CTA__</div>
</div></section>

<section class="sec" id="programma"><div class="in">
  <h2 class="disp">Программа</h2>
  <p class="lead"><b>Пять блоков.</b> Виола ведёт вас от причин к опоре, а от опоры к состоянию, в котором силы не заканчиваются.</p>
  <div class="days">__BLOCKS__</div>
</div></section>

<section class="sec" id="kak"><div class="in"><div class="panel two">
  <h2 class="disp" style="margin:0">Как проходит программа?</h2>
  __HOW__
</div></div></section>

<section class="sec" id="dlya-kogo"><div class="in"><div class="band">
  <h2 class="disp">Для кого эта программа?</h2>
  <div class="pair">
    <div class="was"><p>Если вы ищете <b>быстрый способ заработать</b> или <b>переделать другого человека</b>, программа вам не подойдёт, здесь работа идёт с вами.</p></div>
    <div class="now"><span class="tag">Для вас</span>, если вы давно заботитесь о других и хотите наконец заняться собой, если вам тесно в привычных ролях или если вы уже справляетесь и хотите расти.</div>
  </div>
</div></div></section>

<section class="sec" id="vedet"><div class="in"><div class="panel about">
  <div class="foto" id="foto-viola" role="img" aria-label="Место под фото Виолы Маро"><b>Фото Виолы</b><span>место под фото</span></div>
  <div>
    <h2 class="disp">Кто ведёт?</h2>
    <p class="name">Виола Маро</p>
    <p><b>Дипломированный психолог (СПбГУ)</b>, психотерапевт по образованию и по призванию. <b>25 лет</b> профессиональной практики. Живёт в Италии.</p>
    <p>Идеолог и популяризатор <b>концепции практической эмпатии</b>, на которой построена вся её авторская линейка образовательных продуктов. Автор обучающих программ по психологии отношений и самореализации.</p>
    <p>Виола совмещает <b>глубокую эмпатию</b> с <b>чёткой системной методологией</b>, то есть остаётся гуманистом и при этом «технарём» в психологии.</p>
  </div>
</div></div></section>

<section class="sec" id="otzyvy"><div class="in"><div class="panel">
  <h2 class="disp">Что говорят участницы</h2>
  <div class="slot"><span class="ph">[МЕСТО ПОД ОТЗЫВЫ, ВСТАВИМ СКРИНЫ]</span></div>
</div></div></section>

<section class="sec" id="tarify"><div class="in"><div class="panel">
  <h2 class="disp">Стоимость и оплата</h2>
  <div class="slot"><span class="ph">[БЛОК ТАРИФОВ, ЗАПОЛНИМ ПОСЛЕ РАЗГОВОРА С ВИОЛОЙ]</span></div>
</div></div></section>

<section class="sec" id="voprosy"><div class="in" style="max-width:900px">
  <h2 class="disp">Вопросы и ответы</h2>
  <div class="faq">__FAQ__</div>
</div></section>

<section class="sec" id="zapis"><div class="in"><div class="band final center">
  <h2 class="disp">Как попасть в программу?</h2>
  <p class="when">Старт <b style="color:#fff">17 января</b>, мест __SEATS__.</p>
  __CTA__
</div></div></section>

</main>
<footer>Виола Маро · Женщина-лидер. Пометки в квадратных скобках заполним после разговора с Виолой.</footer>
</body>
</html>'''

out = (PAGE.replace('__CTA__',CTA).replace('__SEATS__',PH('[ЧИСЛО]')).replace('__RECOG__',recog_h)
 .replace('__CHANGE__',change_h).replace('__BLOCKS__',blocks_h).replace('__HOW__',how_h).replace('__FAQ__',faq_h))
open('v2/index.html','w',encoding='utf-8').write(out)
print(len(out))
