from django.core.management.base import BaseCommand
from pymongo import MongoClient
from dotenv import load_dotenv
import os

from quotes.models import Author, Quote, Tag

load_dotenv()


class Command(BaseCommand):
    def handle(self, *args, **options):
        client = MongoClient(os.getenv("MONGO_DB"))
        db = client["quotes_db"]

        Quote.objects.all().delete()
        Author.objects.all().delete()
        Tag.objects.all().delete()

        author_map = {}
        for doc in db.author.find():
            author_map[doc["_id"]] = Author.objects.create(
                fullname=doc.get("fullname", ""),
                born_date=doc.get("born_date", ""),
                born_location=doc.get("born_location", ""),
                description=doc.get("description", ""),
            )

        for doc in db.quote.find():
            author = author_map.get(doc.get("author"))
            if not author:
                continue

            q = Quote.objects.create(
                quote=doc.get("quote", ""),
                author=author,
            )

            for name in doc.get("tags", []):
                tag, _ = Tag.objects.get_or_create(name=name)
                q.tags.add(tag)

        self.stdout.write("DONE")
