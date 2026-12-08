# cloud-mini-project — «Тапсырмалар тізімі»

Бұлтты есептеулер пәні бойынша №15 зертханалық жұмыс: Flask негізіндегі шағын веб-қосымша, бұлттық PaaS платформасына (Render) орналастырылған.

## Мүмкіндіктер
- Жаңа тапсырма қосу
- Тапсырманы «Орындалды» деп белгілеу
- Тапсырманы жою
- CSS дизайн, мобильді экранға бейімделу
- 404 қате беті, `/health` тексеру нүктесі

## Жергілікті іске қосу
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
FLASK_DEBUG=1 python app.py     # http://127.0.0.1:5000
```

## Бұлтқа орналастыру (Render)
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

Ескерту: тапсырмалар жедел жадта сақталады, сервер қайта іске қосылғанда өшеді.
