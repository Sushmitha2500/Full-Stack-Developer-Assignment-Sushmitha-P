from django.core.management.base import BaseCommand
from apps.users.models import User
from apps.products.models import Product

class Command(BaseCommand):
    help = 'Seed admin and sample products'

    def handle(self, *args, **options):
        admin_email = 'admin@example.com'
        admin_password = 'Admin@12345'
        if not User.objects.filter(username='admin').exists():
            u = User.objects.create_superuser(username='admin', email=admin_email, password=admin_password)
            u.role = 'admin'; u.save()
            self.stdout.write(self.style.SUCCESS(f'Admin created: {admin_email}'))
        else:
            self.stdout.write('Admin already exists')

        Product.objects.all().delete()
        sample = [
            {'name':'Classic White T-Shirt','slug':'classic-white-tshirt','price':19.99,'stock':150,'description':'Comfortable cotton t-shirt.'},
            {'name':'Blue Denim Jeans','slug':'blue-denim-jeans','price':49.99,'stock':80,'description':'Slim fit denim jeans.'},
            {'name':'Wireless Headphones','slug':'wireless-headphones','price':79.99,'stock':50,'description':'Noise-cancelling headphones.'},
        ]
        for p in sample:
            Product.objects.create(**p)
        self.stdout.write(self.style.SUCCESS('Products seeded'))
