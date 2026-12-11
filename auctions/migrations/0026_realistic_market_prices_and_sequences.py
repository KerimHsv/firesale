from decimal import Decimal
from django.db import migrations


# Real Azərbaycan bazar qiymətləri (AZN):
# (title_keyword_lower, starting_bid, min_increment, buy_now_price, deposit_percentage)
MARKET_PRICE_RULES = [
    ("iphone 15 pro max", Decimal("1850.00"), Decimal("25.00"), Decimal("2350.00"), 20),
    ("iphone 16 pro max", Decimal("2600.00"), Decimal("50.00"), Decimal("3350.00"), 20),
    ("galaxy s24 ultra", Decimal("1750.00"), Decimal("25.00"), Decimal("2250.00"), 20),
    ("macbook pro 16", Decimal("5200.00"), Decimal("100.00"), Decimal("6400.00"), 20),
    ("ipad pro 13", Decimal("2900.00"), Decimal("50.00"), Decimal("3650.00"), 20),
    ("apple watch ultra 2", Decimal("1150.00"), Decimal("25.00"), Decimal("1450.00"), 50),
    ("playstation 5", Decimal("950.00"), Decimal("20.00"), Decimal("1220.00"), 50),
    ("sony alpha a7 iv", Decimal("3600.00"), Decimal("50.00"), Decimal("4500.00"), 20),
    ("mavic 3 pro", Decimal("5400.00"), Decimal("100.00"), Decimal("6800.00"), 20),
    ("dyson v15", Decimal("1050.00"), Decimal("20.00"), Decimal("1350.00"), 50),
    ("eletta explore", Decimal("1550.00"), Decimal("25.00"), Decimal("1990.00"), 50),
    ("stanmore iii", Decimal("620.00"), Decimal("15.00"), Decimal("790.00"), 50),
    ("wh-1000xm5", Decimal("490.00"), Decimal("15.00"), Decimal("630.00"), 100),
    ("rolex submariner", Decimal("21500.00"), Decimal("250.00"), Decimal("26500.00"), 10),
    ("omega speedmaster", Decimal("11200.00"), Decimal("200.00"), Decimal("13800.00"), 10),
    ("hermes birkin", Decimal("32000.00"), Decimal("500.00"), Decimal("39500.00"), 10),
    ("trek madone", Decimal("14500.00"), Decimal("250.00"), Decimal("18000.00"), 10),
    ("bmw 530i", Decimal("84000.00"), Decimal("1000.00"), Decimal("98000.00"), 10),
    ("mercedes-benz s580", Decimal("245000.00"), Decimal("2500.00"), Decimal("285000.00"), 10),
    ("porsche taycan 4s", Decimal("175000.00"), Decimal("2000.00"), Decimal("205000.00"), 10),
]


def apply_realistic_prices_and_sync_sequences(apps, schema_editor):
    Listing = apps.get_model("auctions", "Listing")
    Bid = apps.get_model("auctions", "Bid")

    # 1. PostgreSQL sequence-lərini sinxronlaşdır (qeydiyyatda 500 / pkey xətasının qarşısını alır)
    if schema_editor.connection.vendor == "postgresql":
        tables = [
            "auctions_user",
            "auctions_listing",
            "auctions_bid",
            "auctions_comment",
            "auctions_watchlist",
            "auctions_notification",
            "auctions_follow",
            "auctions_productimage",
            "auctions_auctionresult",
            "auctions_delivery",
            "auctions_report",
            "auctions_wallettransaction",
            "auctions_autobid",
            "auctions_review",
            "auctions_directmessage",
            "auctions_listingpresence",
        ]
        with schema_editor.connection.cursor() as cursor:
            for table in tables:
                try:
                    cursor.execute(
                        f"SELECT setval(pg_get_serial_sequence(%s, 'id'), COALESCE((SELECT MAX(id) FROM {table}), 1), true);",
                        [table],
                    )
                except Exception:
                    pass

    # 2. Mövcud elanların qiymətlərini real bazar qiymətlərinə yenilə
    for item in Listing.objects.all():
        title_l = (item.title or "").lower()
        matched = None
        for kw, start_p, inc_p, buy_now_p, dep_pct in MARKET_PRICE_RULES:
            if kw in title_l:
                matched = (start_p, inc_p, buy_now_p, dep_pct)
                break
        if not matched:
            continue

        start_p, inc_p, buy_now_p, dep_pct = matched
        item.starting_bid = start_p
        item.min_increment = inc_p
        item.buy_now_price = buy_now_p
        item.deposit_percentage = dep_pct
        item.save(update_fields=["starting_bid", "min_increment", "buy_now_price", "deposit_percentage"])

        # Mövcud təklifləri yeni başlanğıc qiymətə uyğun xronoloji şəkildə miqyasla
        bids = list(Bid.objects.filter(listing_id=item.id).order_by("created_at", "id"))
        for idx, bid in enumerate(bids, start=1):
            new_amount = start_p + (inc_p * idx)
            if bid.amount != new_amount:
                bid.amount = new_amount
                bid.save(update_fields=["amount"])


class Migration(migrations.Migration):

    dependencies = [
        ("auctions", "0025_listingpresence"),
    ]

    operations = [
        migrations.RunPython(apply_realistic_prices_and_sync_sequences, migrations.RunPython.noop),
    ]
