import os
import django
from django.contrib.auth import get_user_model

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from hotel.models import RoomCategory, Room
from restaurant.models import MenuCategory, MenuItem, Table
from inventory.models import Supplier, StockItem
from feedback_ai.models import GuestFeedback, AISentimentReport

User = get_user_model()

def seed():
    print("Clearing old data...")
    Room.objects.all().delete()
    RoomCategory.objects.all().delete()
    MenuItem.objects.all().delete()
    MenuCategory.objects.all().delete()
    Table.objects.all().delete()
    StockItem.objects.all().delete()
    Supplier.objects.all().delete()
    GuestFeedback.objects.all().delete()

    # Ensure admin user exists for feedback
    admin_user = User.objects.filter(is_superuser=True).first()
    if not admin_user:
        admin_user = User.objects.create_superuser('admin_seed', 'admin@example.com', 'admin123')

    # Seed Hotel
    print("Seeding Hotel...")
    deluxe = RoomCategory.objects.create(name="Deluxe Ocean View", base_rate=250.00, max_occupancy=2, description="A luxurious room with a stunning ocean view.")
    suite = RoomCategory.objects.create(name="Executive Suite", base_rate=450.00, max_occupancy=4, description="Spacious suite with a separate living area.")
    standard = RoomCategory.objects.create(name="Standard Double", base_rate=150.00, max_occupancy=2, description="Comfortable and cozy room for a short stay.")

    rooms = [
        ("101", standard, "AVAILABLE", 1), ("102", standard, "OCCUPIED", 1), ("103", standard, "BOOKED", 1),
        ("201", deluxe, "AVAILABLE", 2), ("202", deluxe, "AVAILABLE", 2), ("203", deluxe, "MAINTENANCE", 2),
        ("301", suite, "AVAILABLE", 3), ("302", suite, "OCCUPIED", 3)
    ]
    for r_num, cat, status, floor in rooms:
        Room.objects.create(room_number=r_num, category=cat, status=status, floor=floor)

    # Seed Restaurant
    print("Seeding Restaurant...")
    starters = MenuCategory.objects.create(name="Starters")
    mains = MenuCategory.objects.create(name="Main Courses")
    drinks = MenuCategory.objects.create(name="Beverages & Cocktails")

    menu_data = [
        (starters, "Truffle Fries", "Crispy fries with truffle oil and parmesan.", 12.00),
        (starters, "Bruschetta", "Grilled bread garlic, tomatoes, olive oil.", 10.00),
        (mains, "Wagyu Beef Burger", "Premium wagyu beef with caramelized onions.", 28.00),
        (mains, "Lobster Linguine", "Fresh lobster in a rich tomato and basil sauce.", 35.00),
        (mains, "Vegan Buddha Bowl", "Quinoa, roasted veggies, avocado, tahini.", 22.00),
        (drinks, "Signature Mojito", "Rum, fresh mint, lime, and soda.", 14.00),
        (drinks, "Artisan Coffee", "Freshly brewed single-origin coffee.", 6.00)
    ]
    for cat, name, desc, price in menu_data:
        MenuItem.objects.create(category=cat, name=name, description=desc, price=price)
        
    Table.objects.create(table_number="T1", capacity=2)
    Table.objects.create(table_number="T2", capacity=4)
    Table.objects.create(table_number="T3", capacity=6)
    Table.objects.create(table_number="V1", capacity=4, status="RESERVED")

    # Seed Inventory
    print("Seeding Inventory...")
    sup_food = Supplier.objects.create(name="FreshFarm Produce", contact_person="John Doe", phone="555-1234")
    sup_hotel = Supplier.objects.create(name="Luxury Linens Co.", contact_person="Jane Smith", phone="555-5678")

    StockItem.objects.create(name="Premium Olive Oil", quantity=25, unit="Liters", reorder_level=10, price_per_unit=15.00, supplier=sup_food)
    StockItem.objects.create(name="Wagyu Beef", quantity=5, unit="kg", reorder_level=10, price_per_unit=50.00, supplier=sup_food) # Low stock
    StockItem.objects.create(name="Egyptian Cotton Towels", quantity=150, unit="Units", reorder_level=50, price_per_unit=8.00, supplier=sup_hotel)

    # Seed Feedback AI
    print("Seeding Feedback...")
    feedbacks = [
        ("The room was incredible, but the AC was a bit noisy at night.", 4, "NEUTRAL", 0.6500, "Fix AC in room 202."),
        ("Absolutely perfect! The Lobster Linguine was the best I've ever had.", 5, "POSITIVE", 0.9500, "Share praise with Chef."),
        ("Waiting 45 minutes for our table even with a reservation is unacceptable.", 1, "NEGATIVE", 0.9800, "Review host scheduling and reservation policy."),
        ("Staff was very polite and helpful.", 5, "POSITIVE", 0.8800, "Reward front desk team.")
    ]
    
    for text, rating, sentiment, conf, action in feedbacks:
        fb = GuestFeedback.objects.create(guest=admin_user, feedback_text=text, rating=rating)
        AISentimentReport.objects.update_or_create(
            feedback=fb,
            defaults={'sentiment': sentiment, 'confidence_score': conf, 'key_phrases': action}
        )

    print("Database seeded successfully!")

if __name__ == '__main__':
    seed()
