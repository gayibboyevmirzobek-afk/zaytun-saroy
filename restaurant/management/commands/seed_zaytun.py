from django.core.management.base import BaseCommand
from restaurant.models import Dish, SiteConfig

DEFAULT_DISHES = [
    {
        "name": "Samarqand To‘y Oshi (Maxsus)",
        "category": "Milliy Taomlar",
        "price": "85 000 so‘m",
        "badge": "Shef Tavsiyasi",
        "desc": "Zig‘ir yog‘ida damlangan devzira guruch, yumshoq qo‘y go‘shti, sariq sabzi, no‘xat va bedana tuxumi bilan.",
        "image": "https://images.unsplash.com/photo-1633945274405-b6c8069047b0?auto=format&fit=crop&w=800&q=80",
    },
    {
        "name": "Ribeye Steyk (Olovda Pishgan)",
        "category": "Yevropa Oshxonasi",
        "price": "240 000 so‘m",
        "badge": "Premium",
        "desc": "Marmar mol go‘shtidan tayyorlangan steyk, rozmarin, sarimsoq yog‘i va trufel sousi bilan tortiladi.",
        "image": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80",
    },
    {
        "name": "Tandir Go‘sht (Tog‘ Ziravorlari Bilan)",
        "category": "Milliy Taomlar",
        "price": "145 000 so‘m",
        "badge": "Xit Taom",
        "desc": "Archa shoxlari tutunida 6 soat davomida pishirilgan mayin qo‘y go‘shti va yangi sabzavotlar.",
        "image": "https://images.unsplash.com/photo-1529193591184-b1d58069ecdd?auto=format&fit=crop&w=800&q=80",
    },
    {
        "name": "Norvegiya Losos Filesi",
        "category": "Yevropa Oshxonasi",
        "price": "185 000 so‘m",
        "badge": "Yangi",
        "desc": "Grilda qovurilgan losos balig‘i, shpinatli qaymoqli sous va qushqo‘nmas (asparagus) garniri bilan.",
        "image": "https://images.unsplash.com/photo-1467003909585-2f8a72700288?auto=format&fit=crop&w=800&q=80",
    },
    {
        "name": "Pistali Paxlava & Oltin Asal",
        "category": "Shirinliklar",
        "price": "65 000 so‘m",
        "badge": "Klassika",
        "desc": "Eron pistasi, yupqa qatlamli xamir va tog‘ asali bilan tayyorlangan sharqona shirinlik.",
        "image": "https://images.unsplash.com/photo-1519676867240-f03562e64548?auto=format&fit=crop&w=800&q=80",
    },
    {
        "name": "Anor va Yalpizli Qirollik Limonaidi",
        "category": "Ichimliklar",
        "price": "48 000 so‘m",
        "badge": "Tetiklashtiruvchi",
        "desc": "Yangi siqilgan Quva anori sharbati, tog‘ yalpizi va laym bo‘laklari bilan tayyorlangan mualliflik ichimligi.",
        "image": "https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?auto=format&fit=crop&w=800&q=80",
    },
]


class Command(BaseCommand):
    help = "Zaytun Saroyi restorani uchun boshlang'ich menyu va sozlamalarni yuklaydi"

    def handle(self, *args, **options):
        SiteConfig.objects.get_or_create(pk=1)
        created_count = 0
        for item in DEFAULT_DISHES:
            _, created = Dish.objects.get_or_create(
                name=item["name"],
                defaults=item,
            )
            if created:
                created_count += 1
        self.stdout.write(self.style.SUCCESS(f"Tayyor! {created_count} ta yangi taom qo‘shildi."))
