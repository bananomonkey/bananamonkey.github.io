#!/usr/bin/env python3
"""Translate the Brew & Bloom bundle into a Russian Moscow cafe site «Кофе & Цветы»."""
import sys, re
from urllib.parse import quote

JS = '/home/z/my-project/brew/site/assets/index-D25d9i4M.js'
HTML = '/home/z/my-project/brew/site/index.html'

src = open(JS, encoding='utf-8').read()
orig_len = len(src)

yandex = 'https://yandex.ru/maps/?text=' + quote('Москва, Пятницкая, 12')

R = [
    # --- nav arrays first (they contain bare labels used elsewhere) ---
    ('children:["About","Menu","Gallery","Find Us"].map(y=>m.jsx("a",{href:`#${y.toLowerCase().replace(" ","-")}`,',
     'children:[["О нас","about"],["Меню","menu"],["Галерея","gallery"],["Контакты","find-us"]].map(([y,z])=>m.jsx("a",{href:`#${z}`,', 1),
    ('children:["About Us","Menu","Gallery","Find Us","Reserve a Table"].map(y=>m.jsx("a",{href:`#${y.toLowerCase().replace(/ /g,"-")}`,',
     'children:[["О нас","about"],["Меню","menu"],["Галерея","gallery"],["Как нас найти","find-us"],["Забронировать столик","find-us"]].map(([y,z])=>m.jsx("a",{href:`#${z}`,', 1),
    ('[["Monday – Friday","8:00 AM – 9:00 PM"],["Saturday","8:00 AM – 9:00 PM"],["Sunday","8:00 AM – 9:00 PM"]]',
     '[["Понедельник – пятница","08:00 – 21:00"],["Суббота","09:00 – 21:00"],["Воскресенье","09:00 – 21:00"]]', 1),

    # --- header / hero ---
    ('children:"Brew & Bloom"', 'children:"Кофе & Цветы"', 2),
    ('children:"Reserve"', 'children:"Бронь"', 1),
    ('children:"Specialty Coffee · Pune"', 'children:"Спешелти кофе · Москва"', 1),
    ('children:["Where Every Cup",m.jsx("br",{}),"Tells a Story."]',
     'children:["Где каждая чашка",m.jsx("br",{}),"рассказывает историю."]', 1),
    ('children:"Handcrafted coffee, fresh pastries, and a warm corner to call your own."',
     'children:"Кофе ручной работы, свежая выпечка и тёплый уголок, который станет вашим."', 1),
    ('children:["View Menu ",m.jsx(Oa,{size:16})]', 'children:["Смотреть меню ",m.jsx(Oa,{size:16})]', 1),
    ('children:"Reserve a Table"', 'children:"Забронировать столик"', 2),

    # --- about ---
    ('children:"Our Story"', 'children:"Наша история"', 1),
    ('children:["A tiny stall with",m.jsx("br",{}),"a big dream."]',
     'children:["Маленькая точка",m.jsx("br",{}),"с большой мечтой."]', 1),
    ('children:"Founded in 2023, Brew & Bloom started as a tiny corner stall with a big dream — to bring specialty coffee and homemade bakes to our neighborhood. Every cup is brewed with care, every pastry baked fresh each morning."',
     'children:"Мы открылись в 2023 году как маленькая кофейня на углу с большой мечтой — дарить нашему району спешелти кофе и домашнюю выпечку. Каждая чашка заварена с заботой, каждая булочка свежая — из печи этого утра."', 1),
    ('[["2023","Founded"],["50+","Menu Items"],["4.9★","Rating"]]',
     '[["2023","Год основания"],["50+","Позиций в меню"],["4.9★","Рейтинг"]]', 1),
    ('alt:"Fresh baked bread and pastries at Brew & Bloom"',
     'alt:"Свежий хлеб и выпечка в кофейне «Кофе & Цветы»"', 1),
    ('children:"Fresh Daily"', 'children:"Свежее каждый день"', 1),
    ('children:"Baked every morning at 6 AM"', 'children:"Выпечка каждое утро в 6:00"', 1),

    # --- menu ---
    ('children:"What We Serve"', 'children:"Что мы готовим"', 1),
    ('children:"Menu Favourites"', 'children:"Хиты меню"', 1),
    ('{name:"Cappuccino",price:"₹150",desc:"Rich espresso, velvety steamed milk, delicate foam.",emoji:"☕"}',
     '{name:"Капучино",price:"₽250",desc:"Насыщенный эспрессо, бархатное молоко и нежная пенка.",emoji:"☕"}', 1),
    ('{name:"Cold Brew",price:"₹180",desc:"12-hour slow-steeped, smooth & bold over ice.",emoji:"🧊"}',
     '{name:"Колд брю",price:"₽320",desc:"12 часов холодной заварки — мягкий и насыщенный, со льдом.",emoji:"🧊"}', 1),
    ('{name:"Butter Croissant",price:"₹120",desc:"Flaky, golden layers baked fresh every morning.",emoji:"🥐"}',
     '{name:"Круассан",price:"₽180",desc:"Хрустящие золотистые слои — печём каждое утро.",emoji:"🥐"}', 1),
    ('{name:"Avocado Toast",price:"₹220",desc:"Sourdough, smashed avocado, chilli flakes, sea salt.",emoji:"🥑"}',
     '{name:"Тост с авокадо",price:"₽450",desc:"Хлеб на закваске, авокадо, хлопья чили и морская соль.",emoji:"🥑"}', 1),
    ('{name:"Blueberry Muffin",price:"₹100",desc:"Bursting with wild blueberries, soft & pillowy.",emoji:"🫐"}',
     '{name:"Маффин с черникой",price:"₽200",desc:"Полон лесной черники — мягкий и воздушный.",emoji:"🫐"}', 1),
    ('{name:"Iced Matcha Latte",price:"₹190",desc:"Ceremonial grade matcha, oat milk, a touch of honey.",emoji:"🍵"}',
     '{name:"Айс-матча латте",price:"₽350",desc:"Матча церемониального класса, овсяное молоко и капля мёда.",emoji:"🍵"}', 1),
    ('children:["View full menu in-store ",m.jsx(Oa,{size:15})]', 'children:["Полное меню — в кофейне ",m.jsx(Oa,{size:15})]', 1),

    # --- gallery ---
    ('children:"Inside the Bloom"', 'children:"Наша атмосфера"', 1),
    ('children:"A Peek Inside"', 'children:"Загляните внутрь"', 1),
    ('alt:"Latte art in a warm ceramic cup"', 'alt:"Латте-арт в тёплой керамической чашке"', 1),
    ('alt:"Fresh croissants on a bakery tray"', 'alt:"Свежие круассаны на подносе пекарни"', 1),
    ('alt:"Cozy café interior with window seating"', 'alt:"Уютный зал кофейни с местами у окна"', 1),
    ('alt:"Warm outdoor café terrace in the evening"', 'alt:"Тёплая летняя терраса кофейни вечером"', 1),
    ('alt:"Barista carefully crafting an espresso drink"', 'alt:"Бариста готовит кофейный напиток"', 1),
    ('alt:"Close-up of freshly roasted coffee beans"', 'alt:"Крупный план свежеобжаренных кофейных зёрен"', 1),

    # --- testimonials ---
    ('children:"What People Say"', 'children:"Отзывы гостей"', 1),
    ('children:"Loved by the Neighborhood"', 'children:"Нас любят в районе"', 1),
    ('quote:"Best flat white in town — I drive 20 minutes just for this cup. Brew & Bloom has ruined every other café for me."',
     'quote:"Лучший флэт-уайт в городе — еду 20 минут ради этой чашки. «Кофе & Цветы» испортил для меня все остальные кофейни."', 1),
    ('name:"Aisha R."', 'name:"Алина К."', 1),
    ('role:"Regular since Day 1"', 'role:"Постоянная гостья с первого дня"', 1),
    ('quote:"The avocado toast and cold brew combo is my Sunday ritual. The space is so calm and beautiful, I never want to leave."',
     'quote:"Тост с авокадо и колд брю — мой воскресный ритуал. Здесь так спокойно и красиво, что уходить совсем не хочется."', 1),
    ('name:"Rohan M."', 'name:"Роман М."', 1),
    ('role:"Food blogger"', 'role:"Фуд-блогер"', 1),
    ('quote:"Honestly, it feels like someone built this café just for me. Warm, unhurried, and the matcha latte is absolutely divine."',
     'quote:"Честно — кажется, эту кофейню построили специально для меня. Тепло, неспешно, а матча-латте просто божественный."', 1),
    ('name:"Priya K."', 'name:"Полина К."', 1),
    ('role:"Architect & coffee nerd"', 'role:"Архитектор и кофейный гик"', 1),

    # --- location ---
    ('children:"Find Us"', 'children:"Как нас найти"', 1),
    ('children:"Location & Hours"', 'children:"Адрес и часы работы"', 1),
    ('alt:"Brew & Bloom café exterior on Garden Lane, Pune"',
     'alt:"Фасад кофейни «Кофе & Цветы» на Пятницкой улице, Москва"', 1),
    ('children:"12 Garden Lane, Pune"', 'children:"ул. Пятницкая, 12"', 1),
    ('children:"Maharashtra, India"', 'children:"Москва, Россия"', 1),
    ('children:"Get Directions →"', 'children:"Как добраться →"', 1),
    ('href:"#",className:"inline-block mt-4', f'href:"{yandex}",className:"inline-block mt-4', 1),
    ('children:"Open Now"', 'children:"Сейчас открыто"', 1),
    ('children:"Opening Hours"', 'children:"Часы работы"', 1),
    ('children:"We love walk-ins, but reservations guarantee you the best seat in the house."',
     'children:"Мы всегда рады гостям без брони, но бронирование гарантирует вам лучшее место в зале."', 1),

    # --- contacts / footer ---
    ('href:"mailto:hello@brewandbloom.com"', 'href:"mailto:privet@kofecvety.ru"', 2),
    ('" hello@brewandbloom.com"', '" privet@kofecvety.ru"', 2),
    ('children:"Specialty coffee and homemade bakes in the heart of Pune. Every cup with care."',
     'children:"Спешелти кофе и домашняя выпечка в самом центре Москвы. Каждая чашка — с заботой."', 1),
    ('children:"Quick Links"', 'children:"Быстрые ссылки"', 1),
    ('children:"Stay in the Loop"', 'children:"Будьте в курсе"', 1),
    ('children:"New brews, seasonal specials & events — delivered to your inbox."',
     'children:"Новые напитки, сезонные спецпредложения и события — прямо на вашу почту."', 1),
    ("children:\"✓ You're on the list. See you soon!\"",
     'children:"✓ Вы в списке. До скорой встречи!"', 1),
    ('placeholder:"your@email.com"', 'placeholder:"ваш@email.ru"', 1),
    ('children:"Join"', 'children:"Подписаться"', 1),
    ('children:"© 2024 Brew & Bloom. All rights reserved."',
     'children:"© 2026 «Кофе & Цветы». Все права защищены."', 1),

    # hero image alt
    ('alt:"Cappuccino being poured in a warm café setting"', 'alt:"Капучино наливают в уютной кофейне"', 1),
]

errors = []
for old, new, cnt in R:
    found = src.count(old)
    if found != cnt:
        errors.append(f'COUNT MISMATCH ({found} != {cnt}): {old[:80]}...')
        continue
    src = src.replace(old, new)

if errors:
    print('FAILED:')
    for e in errors:
        print(' ', e)
    sys.exit(1)

open(JS, 'w', encoding='utf-8').write(src)

# --- index.html ---
html = open(HTML, encoding='utf-8').read()
H = [
    ('lang="en"', 'lang="ru"', 1),
    ('<title>Brew & Bloom — Specialty Coffee, Pune</title>',
     '<title>Кофе &amp; Цветы — спешелти кофе, Москва</title>', 1),
    ('content="Handcrafted coffee, fresh pastries, and a warm corner to call your own. Visit Brew & Bloom in Pune."',
     'content="Кофе ручной работы, свежая выпечка и тёплый уголок, который станет вашим. Приходите в «Кофе &amp; Цветы» в Москве."', 1),
]
herr = []
for old, new, cnt in H:
    found = html.count(old)
    if found != cnt:
        herr.append(f'{old[:60]}: {found} != {cnt}')
        continue
    html = html.replace(old, new)
if herr:
    print('HTML FAILED:', herr)
    sys.exit(1)
open(HTML, 'w', encoding='utf-8').write(html)

# --- leftover English check (user-facing words) ---
leftover = []
for pat in ['Pune', 'Brew & Bloom', 'brewandbloom', 'Garden Lane', 'Maharashtra',
            'Menu Items', 'Founded', 'Open Now', '₹', 'Favourites', 'Neighborhood',
            'Story.', 'stall', 'walk-ins', 'Stay in the Loop', 'Quick Links']:
    c = src.count(pat) + html.count(pat)
    if c:
        leftover.append(f'{pat}: {c}')

print(f'OK. JS {orig_len} -> {len(src)} bytes; {len(R)} replacements applied.')
print('HTML updated.')
print('LEFTOVER CHECK:', leftover if leftover else 'clean')
