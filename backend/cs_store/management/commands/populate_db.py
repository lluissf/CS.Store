from django.core.management.base import BaseCommand
from cs_store.models import Category, SubCategory, Weapon, Skin, Product
from decimal import Decimal

class Command(BaseCommand):
    help = 'Popula o banco de dados com produtos do CS2'

    def handle(self, *args, **kwargs):
        self.stdout.write('Limpando dados antigos...')
        Product.objects.all().delete()
        Weapon.objects.all().delete()
        Skin.objects.all().delete()
        SubCategory.objects.all().delete()
        Category.objects.all().delete()

        self.stdout.write('Criando categorias...')
        
        # Categorias
        rifles = Category.objects.create(name='Rifles')
        pistols = Category.objects.create(name='Pistolas')
        smgs = Category.objects.create(name='SMGs')
        snipers = Category.objects.create(name='Snipers')
        heavy = Category.objects.create(name='Pesadas')

        # SubCategorias (ainda criamos para manter a estrutura)
        assault_rifles = SubCategory.objects.create(name='Rifles de Assalto', category=rifles)
        pistols_sub = SubCategory.objects.create(name='Pistolas', category=pistols)
        smgs_sub = SubCategory.objects.create(name='Submetralhadoras', category=smgs)
        snipers_sub = SubCategory.objects.create(name='Snipers', category=snipers)
        shotguns = SubCategory.objects.create(name='Escopetas', category=heavy)
        machine_guns = SubCategory.objects.create(name='Metralhadoras', category=heavy)

        self.stdout.write('Criando armas...')
        
        # Armas (usando apenas category)
        ak47 = Weapon.objects.create(
            name='AK-47',
            damage=36,
            fire_rate=600,
            magazine_size=30,
            category=rifles  # ← Mudou aqui
        )
        
        m4a4 = Weapon.objects.create(
            name='M4A4',
            damage=33,
            fire_rate=666,
            magazine_size=30,
            category=rifles
        )
        
        awp = Weapon.objects.create(
            name='AWP',
            damage=115,
            fire_rate=41,
            magazine_size=10,
            category=snipers
        )
        
        deagle = Weapon.objects.create(
            name='Desert Eagle',
            damage=53,
            fire_rate=267,
            magazine_size=7,
            category=pistols
        )
        
        glock = Weapon.objects.create(
            name='Glock-18',
            damage=28,
            fire_rate=400,
            magazine_size=20,
            category=pistols
        )

        mp9 = Weapon.objects.create(
            name='MP9',
            damage=26,
            fire_rate=857,
            magazine_size=30,
            category=smgs
        )

        self.stdout.write('Criando skins...')
        
        # Skins
        asiimov = Skin.objects.create(
            name='Asiimov',
            rarity='Covert',
            collection='Operation Phoenix'
        )
        
        redline = Skin.objects.create(
            name='Redline',
            rarity='Classified',
            collection='Operation Phoenix'
        )
        
        fade = Skin.objects.create(
            name='Fade',
            rarity='Covert',
            collection='The Arms Deal'
        )
        
        hyper_beast = Skin.objects.create(
            name='Hyper Beast',
            rarity='Covert',
            collection='Operation Bloodhound'
        )
        
        dragon_lore = Skin.objects.create(
            name='Dragon Lore',
            rarity='Covert',
            collection='The Cobblestone Collection'
        )

        neon_rider = Skin.objects.create(
            name='Neon Rider',
            rarity='Classified',
            collection='Operation Breakout'
        )

        wasteland_rebel = Skin.objects.create(
            name='Wasteland Rebel',
            rarity='Classified',
            collection='Cobblestone Collection'
        )

        self.stdout.write('Criando produtos...')
        
        # Produtos
        products = [
            # AK-47
            {'weapon': ak47, 'skin': redline, 'wear': 'FT', 'price': 150.00, 'stattrak': False},
            {'weapon': ak47, 'skin': redline, 'wear': 'FT', 'price': 320.00, 'stattrak': True},
            {'weapon': ak47, 'skin': asiimov, 'wear': 'FT', 'price': 450.00, 'stattrak': False},
            {'weapon': ak47, 'skin': wasteland_rebel, 'wear': 'MW', 'price': 280.00, 'stattrak': False},
            {'weapon': ak47, 'skin': neon_rider, 'wear': 'FN', 'price': 520.00, 'stattrak': False},
            
            # M4A4
            {'weapon': m4a4, 'skin': asiimov, 'wear': 'FT', 'price': 380.00, 'stattrak': False},
            {'weapon': m4a4, 'skin': asiimov, 'wear': 'MW', 'price': 650.00, 'stattrak': False},
            {'weapon': m4a4, 'skin': hyper_beast, 'wear': 'FT', 'price': 280.00, 'stattrak': False},
            {'weapon': m4a4, 'skin': hyper_beast, 'wear': 'FT', 'price': 580.00, 'stattrak': True},
            
            # AWP
            {'weapon': awp, 'skin': asiimov, 'wear': 'FT', 'price': 950.00, 'stattrak': False},
            {'weapon': awp, 'skin': asiimov, 'wear': 'FT', 'price': 1850.00, 'stattrak': True},
            {'weapon': awp, 'skin': dragon_lore, 'wear': 'FT', 'price': 15000.00, 'stattrak': False},
            {'weapon': awp, 'skin': dragon_lore, 'wear': 'FN', 'price': 35000.00, 'stattrak': False},
            {'weapon': awp, 'skin': hyper_beast, 'wear': 'MW', 'price': 580.00, 'stattrak': False},
            
            # Desert Eagle
            {'weapon': deagle, 'skin': fade, 'wear': 'FN', 'price': 1200.00, 'stattrak': False},
            {'weapon': deagle, 'skin': hyper_beast, 'wear': 'FT', 'price': 85.00, 'stattrak': False},
            
            # Glock
            {'weapon': glock, 'skin': fade, 'wear': 'FN', 'price': 920.00, 'stattrak': False},
            {'weapon': glock, 'skin': wasteland_rebel, 'wear': 'MW', 'price': 45.00, 'stattrak': False},

            # MP9
            {'weapon': mp9, 'skin': hyper_beast, 'wear': 'FT', 'price': 35.00, 'stattrak': False},
        ]

        for product_data in products:
            Product.objects.create(
                weapon=product_data['weapon'],
                skin=product_data['skin'],
                wear=product_data['wear'],
                price=Decimal(str(product_data['price'])),
                stattrak=product_data['stattrak'],
                stock=5,
                description=f"{product_data['weapon'].name} com skin {product_data['skin'].name}"
            )

        self.stdout.write(self.style.SUCCESS(f'✅ Banco populado com sucesso!'))
        self.stdout.write(f'   📦 {Product.objects.count()} produtos criados')
        self.stdout.write(f'   🔫 {Weapon.objects.count()} armas criadas')
        self.stdout.write(f'   🎨 {Skin.objects.count()} skins criadas')