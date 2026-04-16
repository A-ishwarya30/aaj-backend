import datetime
import logging
from pymongo import MongoClient

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# MongoDB configuration
MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "day_insight"

mock_dataset = [
    # --- Category: bhartiya-sanskriti (Hindu Festivals April 2026) ---
    {
        "id": "festival-hanuman-jayanti",
        "title": "Hanuman Jayanti",
        "subtitle": "Celebrating the Birth of Lord Hanuman",
        "description": "Hanuman Jayanti observes the birth of Lord Hanuman, the Vanara deity and devoted disciple of Lord Rama, celebrated across India with prayers, hymns, and temple visits.",
        "category": "bhartiya-sanskriti",
        "type": "story",
        "date": "04-02",
        "tags": ["Festival", "Hinduism", "Lord Hanuman"],
        "externalUrl": "https://en.wikipedia.org/wiki/Hanuman_Jayanti"
    },
    {
        "id": "festival-vaisakhi-vishu",
        "title": "Solar New Year: Baisakhi, Vishu & Puthandu",
        "subtitle": "Vibrant harvest festivals uniting India's agrarian roots.",
        "description": "Marking the spring harvest and the solar new year, this significant day is celebrated as Baisakhi in Punjab, Vishu in Kerala, and Puthandu in Tamil Nadu, reflecting diverse regional traditions.",
        "category": "bhartiya-sanskriti",
        "type": "story",
        "date": "04-14",
        "tags": ["Festival", "New Year", "Harvest"],
        "externalUrl": "https://en.wikipedia.org/wiki/Vaisakhi"
    },
    {
        "id": "festival-akshaya-tritiya",
        "title": "Akshaya Tritiya & Parashurama Jayanti",
        "subtitle": "The auspicious day of eternal prosperity.",
        "description": "Akshaya Tritiya is considered highly auspicious for new beginnings, investments, and acquiring wealth. It also marks the birth anniversary of Parashurama, the sixth warrior avatar of Lord Vishnu.",
        "category": "bhartiya-sanskriti",
        "type": "story",
        "date": "04-19",
        "tags": ["Festival", "Prosperity", "Lord Parashurama"],
        "externalUrl": "https://en.wikipedia.org/wiki/Akshaya_Tritiya"
    },
    {
        "id": "festival-ganga-saptami",
        "title": "Ganga Saptami",
        "subtitle": "Commemorating the rebirth of the holy river Ganga.",
        "description": "Ganga Saptami, also known as Ganga Pujan, is celebrated as the day when Sage Jahnu released the river Ganga from his ear, marking her symbolic rebirth on Earth.",
        "category": "bhartiya-sanskriti",
        "type": "story",
        "date": "04-23",
        "tags": ["Festival", "River Ganga", "Mythology"],
        "externalUrl": "https://en.wikipedia.org/wiki/Ganges_in_Hinduism"
    },
    {
        "id": "festival-sita-navami",
        "title": "Sita Navami",
        "subtitle": "The birth anniversary of Goddess Sita.",
        "description": "Sita Navami, widely known as Janaki Navami, celebrates the appearance of Goddess Sita, consort of Lord Rama, who was miraculously discovered in a furrowed field by King Janaka.",
        "category": "bhartiya-sanskriti",
        "type": "story",
        "date": "04-25",
        "tags": ["Festival", "Goddess Sita", "Ramayana"],
        "externalUrl": "https://en.wikipedia.org/wiki/Sita"
    },
    {
        "id": "festival-mohini-ekadashi",
        "title": "Mohini Ekadashi",
        "subtitle": "Honoring the enchanting female avatar of Lord Vishnu.",
        "description": "Dedicated to Mohini, the only female avatar of Lord Vishnu, this auspicious Ekadashi involves strict fasting and prayers to attain spiritual purification and rid oneself of worldly attachments.",
        "category": "bhartiya-sanskriti",
        "type": "story",
        "date": "04-27",
        "tags": ["Festival", "Ekadashi", "Lord Vishnu"],
        "externalUrl": "https://en.wikipedia.org/wiki/Mohini_(avatar)"
    },
    {
        "id": "festival-narasimha-jayanti",
        "title": "Narasimha Jayanti",
        "subtitle": "The appearance day of Lord Narasimha.",
        "description": "Narasimha Jayanti celebrates the incarnation of Lord Vishnu in his fierce half-lion, half-human form who appeared to protect his devout disciple Prahlada and vanquish the demon king Hiranyakashipu.",
        "category": "bhartiya-sanskriti",
        "type": "story",
        "date": "04-30",
        "tags": ["Festival", "Lord Narasimha", "Mythology"],
        "externalUrl": "https://en.wikipedia.org/wiki/Narasimha"
    },

    # --- Category: science ---
    {
        "id": "sci-rakesh-sharma",
        "title": "First Indian in Space",
        "subtitle": "Rakesh Sharma's historic orbital flight.",
        "description": "On April 3, 1984, Squadron Leader Rakesh Sharma became the first Indian citizen to travel into Earth orbit aboard the Soviet T-11 spacecraft.",
        "category": "science",
        "type": "incident",
        "date": "04-03",
        "tags": ["Space", "ISRO", "Astronaut"],
        "externalUrl": "https://en.wikipedia.org/wiki/Rakesh_Sharma"
    },
    {
        "id": "sci-aryabhata",
        "title": "Launch of Aryabhata Satellite",
        "subtitle": "India's first step into indigenous satellite technology.",
        "description": "On April 19, 1975, India's first satellite, Aryabhata, was successfully launched into space, establishing the foundation of the Indian Space Research Organisation (ISRO).",
        "category": "science",
        "type": "story",
        "date": "04-19",
        "tags": ["ISRO", "Satellites", "History"],
        "externalUrl": "https://en.wikipedia.org/wiki/Aryabhata_(satellite)"
    },
    {
        "id": "sci-csir",
        "title": "Pioneering Indian Research",
        "subtitle": "The ongoing legacy of CSIR laboratories.",
        "description": "The Council of Scientific and Industrial Research (CSIR) has driven major breakthroughs in aerospace, oceanography, and metallurgy, deeply cementing India's footprint in modern global research.",
        "category": "science",
        "type": "story",
        "date": "04-25",
        "tags": ["CSIR", "Research", "Institutions"],
        "externalUrl": "https://en.wikipedia.org/wiki/Council_of_Scientific_and_Industrial_Research"
    },

    # --- Category: technology ---
    {
        "id": "tech-first-train",
        "title": "First Passenger Train in India",
        "subtitle": "The 34-kilometer journey that reshaped the subcontinent.",
        "description": "On April 16, 1853, the first passenger train in India ran between Bori Bunder (Mumbai) and Thane, marking the dawn of the nation's sprawling railway network.",
        "category": "technology",
        "type": "incident",
        "date": "04-16",
        "tags": ["Railways", "Transportation", "Engineering"],
        "externalUrl": "https://en.wikipedia.org/wiki/History_of_rail_transport_in_India"
    },
    {
        "id": "tech-telegraph",
        "title": "India's First Telegraph Line",
        "subtitle": "Connecting Calcutta and Diamond Harbour.",
        "description": "Though commercial service opened slightly later, the early April roots of the Electric Telegraph in India revolutionized rapid communication over massive geographic distances.",
        "category": "technology",
        "type": "story",
        "date": "04-08",
        "tags": ["Telecommunications", "History"],
        "externalUrl": "https://en.wikipedia.org/wiki/History_of_telecommunication_in_India"
    },
    {
        "id": "tech-upi",
        "title": "The Digital Payments Revolution",
        "subtitle": "How UPI changed the financial landscape.",
        "description": "Introduced in April 2016, the Unified Payments Interface (UPI) radically transformed India into a global leader in real-time, low-cost digital financial transactions.",
        "category": "technology",
        "type": "story",
        "date": "04-11",
        "tags": ["UPI", "Fintech", "Digital India"],
        "externalUrl": "https://en.wikipedia.org/wiki/Unified_Payments_Interface"
    },

    # --- Category: sports ---
    {
        "id": "sport-world-cup-2011",
        "title": "2011 Cricket World Cup Victory",
        "subtitle": "India lifts the trophy after 28 years.",
        "description": "On April 2, 2011, MS Dhoni famously sealed the ICC Cricket World Cup final with a six at the Wankhede Stadium, making India the first country to win the tournament on home soil.",
        "category": "sports",
        "type": "incident",
        "date": "04-02",
        "tags": ["Cricket", "World Cup", "MS Dhoni"],
        "externalUrl": "https://en.wikipedia.org/wiki/2011_Cricket_World_Cup_Final"
    },
    {
        "id": "sport-sachin-century",
        "title": "Sachin's Desert Storm",
        "subtitle": "Master Blaster's iconic Sharjah innings.",
        "description": "In April 1998, Sachin Tendulkar played back-to-back magical centuries against Australia in Sharjah, an event famously dubbed the 'Desert Storm', cementing his legacy.",
        "category": "sports",
        "type": "story",
        "date": "04-22",
        "tags": ["Cricket", "Sachin Tendulkar", "History"],
        "externalUrl": "https://en.wikipedia.org/wiki/Sachin_Tendulkar"
    },
    {
        "id": "sport-khelo-india",
        "title": "Khelo India Youth Games",
        "subtitle": "Grassroots athletic talent gaining momentum.",
        "description": "Through structured national competitions and massive localized funding, India is shifting its sporting culture toward Olympic readiness across diverse regional backgrounds.",
        "category": "sports",
        "type": "story",
        "date": "04-14",
        "tags": ["Athletics", "Youth", "Olympics"],
    },
    
    # --- Category: current day testing (March 27) ---
    {
        "id": "sci-asat-test",
        "title": "Mission Shakti ASAT Test",
        "subtitle": "India demonstrates anti-satellite weapon capability.",
        "description": "On March 27, 2019, India successfully conducted Mission Shakti, an anti-satellite (ASAT) missile test, intercepting a live satellite in low Earth orbit and entering an elite club of space powers.",
        "category": "science",
        "type": "story",
        "date": "03-27",
        "tags": ["Space", "Defense", "DRDO"],
        "externalUrl": "https://en.wikipedia.org/wiki/Mission_Shakti"
    },
    {
        "id": "tech-tata-airlines",
        "title": "Aviation History in India",
        "subtitle": "The early days of commercial flight.",
        "description": "While Tata Airlines was founded by J.R.D. Tata in 1932, the late March period marks numerous historical expansions in Indian aviation technology and commercial flight routes.",
        "category": "technology",
        "type": "story",
        "date": "03-27",
        "tags": ["Aviation", "Tata", "History"],
        "externalUrl": "https://en.wikipedia.org/wiki/Air_India"
    },
    {
        "id": "sport-wpl-final",
        "title": "Women\'s Premier League Impact",
        "subtitle": "Transforming the landscape of women\'s cricket.",
        "description": "The WPL finales, often occurring in late March, have proven to be a watershed moment for women's franchise cricket, bringing unprecedented investment and global viewership to the sport in India.",
        "category": "sports",
        "type": "incident",
        "date": "03-27",
        "tags": ["Cricket", "WPL", "Women in Sports"],
        "externalUrl": "https://en.wikipedia.org/wiki/Women%27s_Premier_League_(cricket)"
    },
    {
        "id": "festival-rang-panchami",
        "title": "Rang Panchami",
        "subtitle": "The culmination of Holi festivities.",
        "description": "Celebrated five days after Holi, Rang Panchami marks the final day of the festival of colors, particularly revered in Maharashtra and Madhya Pradesh as a vivid celebration of divine love.",
        "category": "bhartiya-sanskriti",
        "type": "story",
        "date": "03-27",
        "tags": ["Festival", "Holi", "Culture"],
        "externalUrl": "https://en.wikipedia.org/wiki/Holi"
    }
]

def get_db():
    try:
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        client.admin.command('ping')
        return client[DB_NAME]
    except Exception as e:
        logging.error(f"Failed to connect to MongoDB: {e}")
        return None

def seed_todays_data():
    db = get_db()
    if db is None:
        return

    today = datetime.datetime.now()
    today_date_str = today.strftime("%m-%d")
    today_iso = today.strftime("%Y-%m-%d")
    now_ms = int(today.timestamp() * 1000)

    logging.info(f"Running seed job for date: {today_date_str}")
    
    events_collection = db["events"]
    
    # Step 2: Delete all existing documents
    deleted_result = events_collection.delete_many({})
    logging.info(f"Deleted {deleted_result.deleted_count} old events from database.")
    
    # Step 4: Filter dataset for today
    todays_data = [item for item in mock_dataset if item.get("date") == today_date_str]
    
    if not todays_data:
        logging.warning(f"No mock data defined for today ({today_date_str}). Database is now empty.")
        return

    inserted_count = 0
    duplicate_count = 0
    
    seen_titles = set()
    
    for item in todays_data:
        # Avoid duplicate insertions from within the mock data itself
        if item["title"] in seen_titles:
            duplicate_count += 1
            logging.debug(f"Skipped duplicate in mock data: {item['title']}")
            continue
            
        seen_titles.add(item["title"])
        
        cloned_item = dict(item)
        cloned_item["addedDate"] = today_iso
        cloned_item["createdAt"] = now_ms
        cloned_item["itemId"] = cloned_item.pop("id", None)
        
        events_collection.insert_one(cloned_item)
        inserted_count += 1
        logging.info(f"Inserted fresh item: {item['title']}")
            
    logging.info(f"Seed job complete. Inserted {inserted_count} new items for today. Skipped {duplicate_count} duplicates.")

if __name__ == "__main__":
    seed_todays_data()
