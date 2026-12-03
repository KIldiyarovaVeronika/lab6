from rest_framework import serializers
from .models import Author, Publisher, Book


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'first_name', 'last_name', 'bio']


class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = ['id', 'name', 'address', 'website']


class BookSerializer(serializers.ModelSerializer):
    # Для чтения показываем вложенные данные, для записи — только ID
    publisher_detail = PublisherSerializer(source='publisher', read_only=True)
    authors_detail = AuthorSerializer(source='authors', many=True, read_only=True)

    class Meta:
        model = Book
        fields = [
            'id', 'title', 'isbn', 'price', 'publication_date',
            'publisher', 'publisher_detail',
            'authors', 'authors_detail',
        ]