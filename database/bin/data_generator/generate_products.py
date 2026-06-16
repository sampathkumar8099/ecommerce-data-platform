from faker import Faker
import pandas as pd
from datetime import datetime
from pathlib import Path
import random

fake = Faker('en_IN')

def generate_products(
        start_id: int,
        record_count: int,
        file_prefix: str,
        output_path: str
):
    
    CATEGORY_PRODUCTS = {
    1: {
        "category_name": "Electronics",
        "brands": ["Apple", "Samsung", "Sony", "LG", "Dell"],
        "products": [
            "Smartphone", "Laptop", "Tablet", "Headphones", "Smart Watch", 
            "Desktop Computer", "Television", "Bluetooth Speaker", "Soundbar", "Gaming Console", 
            "Wireless Mouse", "Mechanical Keyboard", "Computer Monitor", "External Hard Drive", "Solid State Drive", 
            "Digital Camera", "Action Camera", "Drone", "VR Headset", "Smart Thermostat", 
            "Smart Doorbell", "Security Camera", "Wi-Fi Router", "Power Bank", "Wireless Charger", 
            "Microphone", "Webcam", "Projector", "E-Reader", "Graphic Tablet", 
            "Smart Plug", "Fitness Tracker", "Audio Interface", "Studio Monitors", "Capture Card", 
            "Network Switch", "NAS Storage", "RAM Module", "Graphics Card", "Motherboard", 
            "CPU Cooler", "Computer Case", "Power Supply Unit", "HDMI Cable", "Earbuds", 
            "Car Dash Cam", "GPS Navigator", "Digital Voice Recorder", "Cassette Player Retro", "FM Radio"
        ]
    },

    2: {
        "category_name": "Fashion",
        "brands": ["Nike", "Adidas", "Puma", "Zara", "H&M", "Levi's"],
        "products": [
            "T-Shirt", "Jeans", "Jacket", "Shoes", "Hoodie", 
            "Sweater", "Shorts", "Trousers", "Blazer", "Suit", 
            "Dress", "Skirt", "Blouse", "Coat", "Raincoat", 
            "Activewear", "Swimsuit", "Socks", "Underwear", "Sneakers", 
            "Boots", "Sandals", "Slippers", "Leather Belt", "Wallet", 
            "Handbag", "Backpack", "Sunglasses", "Baseball Cap", "Beanie", 
            "Scarf", "Gloves", "Tie", "Watch", "Jewelry Ring", 
            "Necklace", "Bracelet", "Earrings"
        ]
    },

    3: {
        "category_name": "Books",
        "brands": ["Penguin", "HarperCollins", "Macmillan"],
        "products": [
            "Novel", "Biography", "Science Book", "History Book", "Fantasy Novel", 
            "Sci-Fi Novel", "Mystery Thriller", "Romance Novel", "Historical Fiction", "Horror Book", 
            "Poetry Collection", "Drama Play", "Graphic Novel", "Comic Book", "Childrens Picture Book", 
            "Textbook", "Encyclopedia", "Dictionary", "Atlas", "Self-Help Book", 
            "Business Strategy Book", "Finance Guide", "Cookbook", "Travel Guide", "Art Book", 
            "Photography Book", "Philosophy Text", "Psychology Book", "Sociology Book", "Political Science Book", 
            "Autobiography", "Memoir", "True Crime Book", "Short Story Collection", "Essays Anthologies", 
            "Medical Textbook", "Engineering Manual", "Law Reference Book", "Coding Guide", "Math Workbook", 
            "Gardening Guide", "Crafts Hobby Book", "Fitness Guide", "Spirituality Book", "Mythology Book", 
            "Manga", "Audiobook Script", "Almanac", "Yearbook", "Journal Notebook"
        ]
    },

    4: {
        "category_name": "Sports",
        "brands": ["Under Armour", "Reebok", "Wilson", "Spalding", "Decathlon", "Shimano", "TaylorMade", "Speedo"],
        "products": [
            "Basketball", "Football", "Soccer Ball", "Tennis Racket", "Cricket Bat", 
            "Badminton Racket", "Golf Club", "Baseball Bat", "Yoga Mat", "Dumbbells", 
            "Barbell", "Kettlebell", "Resistance Bands", "Treadmill", "Exercise Bike", 
            "Elliptical Machine", "Punching Bag", "Boxing Gloves", "Running Shoes", "Hiking Boots", 
            "Skateboard", "Rollerblades", "Bicycle", "Cycling Helmet", "Swimming Goggles", 
            "Swim Cap", "Diving Mask", "Snorkel", "Surfboard", "Paddleboard", 
            "Camping Tent", "Sleeping Bag", "Camping Backpack", "Trekking Poles", "Fishing Rod", 
            "Fishing Reel", "Dartboard", "Table Tennis Racket", "Ping Pong Ball", "Shuttlecock", 
            "Tennis Balls", "Cricket Ball", "Agility Ladders", "Jump Rope", "Weightlifting Belt", 
            "Gym Bag", "Water Bottle Sport", "Stopwatch", "Skis", "Snowboard"
        ]
    },

    5: {
        "category_name": "Home",
        "brands": ["IKEA", "Philips", "Dyson", "Instant Pot", "Keurig", "KitchenAid", "Tupperware", "Cuisinart"],
        "products": [
            "Bed Frame", "Mattress", "Pillow", "Bedsheet", "Blanket", 
            "Sofa", "Armchair", "Coffee Table", "TV Stand", "Bookshelf", 
            "Dining Table", "Dining Chair", "Bar Stool", "Wardrobe", "Chest of Drawers", 
            "Desk", "Office Chair", "Curtains", "Area Rug", "Floor Lamp", 
            "Desk Lamp", "Ceiling Fan", "Air Purifier", "Dehumidifier", "Humidifier", 
            "Vacuum Cleaner", "Robot Vacuum", "Steam Mop", "Iron", "Ironing Board", 
            "Toaster", "Microwave", "Blender", "Food Processor", "Coffee Maker", 
            "Electric Kettle", "Juicer", "Air Fryer", "Slow Cooker", "Rice Cooker", 
            "Frying Pan", "Saucepan", "Chef Knife", "Cutting Board", "Dinnerware Set", 
            "Cutlery Set", "Water Filter Pitcher", "Trash Can", "Laundry Basket", "Storage Bin"
        ]
    },

    6: {
        "category_name": "Beauty",
        "brands": ["L'Oreal", "Maybelline", "MAC", "Estee Lauder", "Clinique", "Nivea", "Dove", "Sephora", "Fenty Beauty"],
        "products": [
            "Foundation", "Concealer", "Face Powder", "Blush", "Bronzer", 
            "Highlighter", "Primer", "Setting Spray", "Eyeshadow Palette", "Eyeliner", 
            "Mascara", "Eyebrow Pencil", "Lipstick", "Lip Gloss", "Lip Liner", 
            "Cleanser", "Toner", "Face Serum", "Moisturizer", "Sunscreen", 
            "Face Mask", "Eye Cream", "Lip Balm", "Exfoliating Scrub", "Shampoo", 
            "Conditioner", "Hair Mask", "Hair Oil", "Hair Serum", "Hair Gel", 
            "Hair Spray", "Body Wash", "Body Lotion", "Body Butter", "Hand Cream", 
            "Foot Cream", "Perfume", "Cologne", "Body Mist", "Nail Polish", 
            "Nail Polish Remover", "Makeup Brushes", "Beauty Blender", "Eyelash Curler", "Tweezers", 
            "Cotton Pads", "Sheet Mask", "Beard Oil", "Shaving Cream", "Aftershave"
        ]
    },

    7: {
        "category_name": "Toys",
        "brands": ["LEGO", "Mattel", "Hasbro", "Hot Wheels", "Barbie", "Fisher-Price", "Nerf", "Nintendo", "Ravensburger"],
        "products": [
            "Building Blocks", "Action Figure", "Barbie Doll", "Toy Car", "Model Train", 
            "Remote Control Car", "Remote Control Drone", "Puzzle 1000 Pieces", "Board Game", "Card Game", 
            "Chess Set", "Teddy Bear", "Plush Toy", "Baby Rattle", "Teething Toy", 
            "Play Dough", "Slime Kit", "Crayons Set", "Watercolor Paint Set", "Coloring Book", 
            "Water Gun", "Nerf Blaster", "Yo Yo", "Rubiks Cube", "Fidget Spinner", 
            "Dollhouse", "Toy Kitchen Set", "Doctor Playset", "Tool Toy Set", "Stuffed Animal", 
            "Toy Rocket", "Binoculars Toy", "Walkie Talkie Toy", "Microscope Toy", "Telescope Toy", 
            "Bubble Blower", "Kite", "Frisbee", "Hula Hoop", "Toy Keyboard", 
            "Toy Guitar", "Toy Drums", "Magic Kit", "Science Experiment Kit", "Robot Kit", 
            "Finger Puppets", "Race Track Set", "Toy Airplane", "Marbles Set", "Piggy Bank"
        ]
    },

    8: {
        "category_name": "Automotive",
        "brands": ["Bosch", "Michelin", "Bridgestone", "Castrol", "Meguiar's", "3M", "Pioneer", "Garmin"],
        "products": [
            "Car Tires", "Motorcycle Tires", "Engine Oil", "Brake Pads", "Brake Rotors", 
            "Car Battery", "Spark Plugs", "Oil Filter", "Air Filter Automotive", "Cabin Filter", 
            "Wiper Blades", "Headlight Bulbs", "LED Light Bar", "Car Seat Covers", "Floor Mats", 
            "Steering Wheel Cover", "Car Cover", "Car Wax", "Car Shampoo", "Microfiber Towels", 
            "Jumper Cables", "Tire Inflator", "Pressure Gauge", "Car Jack", "Wrench Set", 
            "OBD2 Scanner", "Car Phone Mount", "Bluetooth Car Adapter", "Car Charger", "FM Transmitter", 
            "Car Stereo", "Car Speakers", "Subwoofer", "Amplifier", "Radar Detector", 
            "Roof Rack", "Bike Rack Car", "Trailer Hitch", "Car Organizer", "Sun Shade", 
            "Fuel Additive", "Coolant Antifreeze", "Windshield Washer Fluid", "Wheel Cleaner", "Scratch Remover", 
            "Leather Cleaner Car", "Car Air Freshener", "Emergency Roadside Kit", "Tow Strap", "Ice Scraper"
        ]
    },

    9: {
        "category_name": "Groceries",
        "brands": ["Nestle", "PepsiCo", "Coca-Cola", "Kellogg's", "Heinz", "Kraft", "Unilever", "General Mills"],
        "products": [
            "White Rice", "Brown Rice", "Whole Wheat Flour", "All Purpose Flour", "Sugar", 
            "Salt", "Black Pepper", "Olive Oil", "Sunflower Oil", "Apple Cider Vinegar", 
            "Soy Sauce", "Ketchup", "Mayonnaise", "Mustard", "Hot Sauce", 
            "Pasta Noodles", "Spaghetti", "Tomato Sauce", "Canned Tuna", "Canned Beans", 
            "Corn Flakes", "Oats", "Granola Bars", "Peanut Butter", "Fruit Jam", 
            "Honey", "Maple Syrup", "Milk Carton", "Cheddar Cheese", "Butter", 
            "Yogurt", "Eggs Pack", "White Bread", "Whole Wheat Bread", "Potato Chips", 
            "Pretzels", "Popcorn Kernels", "Chocolate Bar", "Gummy Candies", "Chewing Gum", 
            "Green Tea Bags", "Black Coffee Powder", "Apple Juice", "Orange Juice", "Soda Can", 
            "Sparkling Water", "Bottled Water", "Almonds", "Cashews", "Walnuts"
        ]
    },

    10: {
        "category_name": "Health",
        "brands": ["Johnson & Johnson", "Pfizer", "Bayer", "GNC", "Nature Made", "Dettol", "Oral-B", "Omron"],
        "products": [
            "Multivitamin Tablets", "Vitamin C Supplements", "Fish Oil Capsules", "Probiotics", "Calcium Supplements", 
            "Protein Powder", "Creatine Powder", "Pain Reliever Tablets", "Cough Syrup", "Throat Lozenges", 
            "Allergy Relief Medicine", "Antacid Tablets", "First Aid Kit", "Band Aids", "Antiseptic Liquid", 
            "Medical Tape", "Gauze Pads", "Thermometer", "Blood Pressure Monitor", "Pulse Oximeter", 
            "Blood Glucose Meter", "Heating Pad", "Ice Pack Medical", "Face Masks Medical", "Hand Sanitizer", 
            "Antibacterial Soap", "Toothpaste", "Toothbrush", "Electric Toothbrush", "Dental Floss", 
            "Mouthwash", "Contact Lens Solution", "Eye Drops", "Saline Nasal Spray", "Ear Wax Removal Drops", 
            "Knee Brace", "Ankle Support Sleeve", "Wrist Splint", "Compression Socks", "Orthopedic Insoles", 
            "Crutches", "Walking Cane", "Massager Gun", "Weight Scale", "Pill Organizer", 
            "Insect Repellent Spray", "Calamine Lotion", "Anti Fungus Cream", "Petroleum Jelly", "Alcohol Swabs"
        ]
    }
}
    product_details = []

    current_time = datetime.now()

    # Create a master pool of all possible products
    product_pool = []

    for category_id, category_data in CATEGORY_PRODUCTS.items():

        for brand in category_data["brands"]:

            for product_name in category_data["products"]:

                product_pool.append({
                    "category_id": category_id,
                    "category_name": category_data["category_name"],
                    "brand": brand,
                    "product_name": product_name
                })

    # Shuffle the pool for randomness
    random.shuffle(product_pool)

    product_id = start_id

    # If record_count exceeds available combinations,
    # allow reuse by randomly picking again
    if record_count <= len(product_pool):

        selected_products = random.sample(
            product_pool,
            record_count
        )

    else:

        selected_products = []

        while len(selected_products) < record_count:

            selected_products.extend(product_pool)

        random.shuffle(selected_products)

        selected_products = selected_products[:record_count]

    # Generate records
    for item in selected_products:

        category_id = item["category_id"]

        # Category-specific pricing
        if category_id == 1:      # Electronics
            price = round(random.uniform(5000, 150000), 2)

        elif category_id == 2:    # Fashion
            price = round(random.uniform(300, 10000), 2)

        elif category_id == 3:    # Books
            price = round(random.uniform(100, 2000), 2)

        elif category_id == 4:    # Sports
            price = round(random.uniform(200, 25000), 2)

        elif category_id == 5:    # Home
            price = round(random.uniform(500, 50000), 2)

        elif category_id == 6:    # Beauty
            price = round(random.uniform(100, 5000), 2)

        elif category_id == 7:    # Toys
            price = round(random.uniform(200, 10000), 2)

        elif category_id == 8:    # Automotive
            price = round(random.uniform(500, 50000), 2)

        elif category_id == 9:    # Groceries
            price = round(random.uniform(20, 2000), 2)

        else:                     # Health
            price = round(random.uniform(100, 10000), 2)

        product_detail = {
            "product_id": product_id,
            "category_id": item["category_id"],
            "product_name": item["product_name"],
            "brand": item["brand"],
            "price": price,
            "created_date": fake.date_time_between(
                start_date="-2y",
                end_date="now"
            )
        }

        product_details.append(product_detail)

        product_id += 1

    df = pd.DataFrame(product_details)

    timestamp = current_time.strftime("%Y%m%d_%H%M%S")

    file_name = f"products_{timestamp}.csv"

    file_path = Path(output_path) / file_name

    df.to_csv(file_path, index=False)

    print(f"Products file generated successfully: {file_path}")

    return file_path