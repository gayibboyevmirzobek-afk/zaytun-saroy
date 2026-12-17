# Zaytun Saroyi — Django + Django REST Framework Loyihasi

## Ishga tushirish

```bash
cd zaytun_saroyi_project
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_zaytun
python manage.py createsuperuser
python manage.py runserver
```

## API Endpointlar (DRF)
- `GET /api/dishes/` — Taomlar ro‘yxati (`?category=Milliy Taomlar` filtri bilan)
- `POST /api/dishes/` — Yangi taom qo‘shish
- `PATCH /api/dishes/<id>/` — Taomni tahrirlash
- `DELETE /api/dishes/<id>/` — Taomni o‘chirish
- `GET /api/contents/`, `POST /api/contents/` — Jonli tahrirlangan matnlarni o‘qish va saqlash
- `GET /api/config/`, `PATCH /api/config/` — Video URL va rang sozlamalari
- `GET /api/reservations/`, `POST /api/reservations/` — Stol band qilish so‘rovlari
