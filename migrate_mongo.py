import os
import django
from pymongo import MongoClient

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from quotes.models import Author, Quote, Tag


client = MongoClient("mongodb://localhost:27017/")
mongo_db = client["quotes_hw"]

mongo_authors = mongo_db["authors"]
mongo_quotes = mongo_db["quotes"]


def migrate_authors():
    author_map = {}

    for mongo_author in mongo_authors.find():
        author, created = Author.objects.get_or_create(
            fullname=mongo_author["fullname"],
            defaults={
                "born_date": mongo_author.get("born_date", ""),
                "born_location": mongo_author.get("born_location", ""),
                "description": mongo_author.get("description", ""),
            }
        )

        author_map[mongo_author["_id"]] = author

        if created:
            print(f"Created author: {author.fullname}")
        else:
            print(f"Author already exists: {author.fullname}")

    return author_map


def migrate_quotes(author_map):
    for mongo_quote in mongo_quotes.find():
        mongo_author_id = mongo_quote["author"]
        author = author_map.get(mongo_author_id)

        if author is None:
            print(f"Skipped quote, author not found: {mongo_quote['quote'][:40]}")
            continue

        quote, created = Quote.objects.get_or_create(
            quote=mongo_quote["quote"],
            author=author,
        )

        for tag_name in mongo_quote.get("tags", []):
            tag, _ = Tag.objects.get_or_create(name=tag_name)
            quote.tags.add(tag)

        if created:
            print(f"Created quote: {quote.quote[:50]}")
        else:
            print(f"Quote already exists: {quote.quote[:50]}")


if __name__ == "__main__":
    authors = migrate_authors()
    migrate_quotes(authors)
    print("MongoDB migration finished.")