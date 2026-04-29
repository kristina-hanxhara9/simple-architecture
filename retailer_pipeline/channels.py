"""Channel definitions knowledge base.

A module-level dictionary of UK retail channel definitions consumed by the
classification agent. Each channel entry has the same key structure so the
agent can reason uniformly across them.
"""

CHANNEL_DEFINITIONS: dict[str, dict] = {
    "Grocery Multiples": {
        "description": (
            "Large national or regional supermarket chains whose primary offer is food, "
            "fresh produce, chilled and ambient grocery, drink, and household consumables. "
            "Examples are major chains with fifty or more stores. They buy direct from "
            "suppliers and are not buying group members. A single-site operation is never "
            "a Grocery Multiple."
        ),
        "product_indicators": [
            "fresh produce", "chilled foods", "ambient grocery", "bakery",
            "dairy", "frozen foods", "household consumables", "beverages",
        ],
        "brand_indicators": [
            "own-label ranges", "major FMCG brands", "Kellogg's", "Unilever",
            "Procter & Gamble", "Nestlé", "Coca-Cola",
        ],
        "format_signals": [
            "large format supermarket", "multiple aisles", "self-checkout",
            "online delivery service", "click and collect",
        ],
        "chain_indicator": "chains only — fifty or more locations",
        "buying_group_signals": [],
        "exclusions": [
            "fewer than fifty locations",
            "buying group member",
            "primary offer is non-food",
        ],
    },
    "Convenience and Symbol Groups": {
        "description": (
            "Smaller format food and drink retailers under three thousand square feet, "
            "typically on high streets, petrol forecourts, or residential parade locations. "
            "May trade under a symbol group fascia. Can also be unaffiliated independents "
            "with a general food and drink offer."
        ),
        "product_indicators": [
            "confectionery", "tobacco", "soft drinks", "newspapers",
            "snacks", "chilled sandwiches", "alcohol", "lottery",
            "bread", "milk", "ready meals",
        ],
        "brand_indicators": [
            "Coca-Cola", "Cadbury", "Walkers", "Red Bull",
            "Warburtons", "Müller",
        ],
        "format_signals": [
            "small format under 3000 sq ft", "high street", "petrol forecourt",
            "residential parade", "symbol group fascia",
        ],
        "chain_indicator": "independents or small chains; symbol group membership common",
        "buying_group_signals": [
            "Spar", "Nisa", "Londis", "Costcutter", "Best-one", "Premier",
            "Budgens", "Mace", "Centra", "Lifestyle Express",
        ],
        "exclusions": [
            "large format grocery",
            "primary offer is non-food",
        ],
    },
    "Garden Centres": {
        "description": (
            "Retailers whose primary or prominent offer is plants, seeds, bulbs, "
            "gardening tools, garden furniture, and outdoor living. Secondary categories "
            "often include gifts, pet supplies, seasonal decorations, and a restaurant or café."
        ),
        "product_indicators": [
            "plants", "seeds", "bulbs", "compost", "gardening tools",
            "garden furniture", "outdoor living", "pots and planters",
            "fencing", "landscaping", "BBQ",
        ],
        "brand_indicators": [
            "Westland", "Miracle-Gro", "Keter", "Weber", "Gardena",
            "Bosch Garden", "Hartman",
        ],
        "format_signals": [
            "greenhouse or covered growing area", "outdoor display area",
            "on-site café or restaurant", "seasonal Christmas department",
        ],
        "chain_indicator": "independents or small regional chains",
        "buying_group_signals": [
            "Garden Centre Association", "Tillington Group", "HTA",
        ],
        "exclusions": [
            "no plant or gardening offer",
            "pure online retailer",
        ],
    },
    "DIY Trade and Builders Merchants": {
        "description": (
            "Retailers or merchants selling tools, hardware, building materials, timber, "
            "plumbing, electrical supplies, fixings, and decorating products. May serve "
            "both consumer and trade customers. Trade account availability and trade "
            "pricing are strong signals."
        ),
        "product_indicators": [
            "tools", "hardware", "building materials", "timber", "plumbing",
            "electrical supplies", "fixings", "decorating", "paint",
            "cement", "aggregates", "insulation",
        ],
        "brand_indicators": [
            "Dulux", "Farrow & Ball", "DeWalt", "Stanley", "Makita",
            "Bosch Professional", "Screwfix own-brand", "Toolstation own-brand",
            "Knauf", "Polypipe",
        ],
        "format_signals": [
            "trade counter", "trade account", "bulk buy pricing",
            "builders yard", "drive-through collection",
        ],
        "chain_indicator": "chains or independents",
        "buying_group_signals": [
            "Buying Group Alliance", "NBG", "BMF member",
        ],
        "exclusions": [
            "no tools or building materials offer",
        ],
    },
    "Pet Specialist": {
        "description": (
            "Retailers whose primary offer is pet food, pet accessories, veterinary "
            "products, pet healthcare, and sometimes live animals or aquatics."
        ),
        "product_indicators": [
            "pet food", "pet accessories", "veterinary products",
            "pet healthcare", "live animals", "aquatics", "reptile supplies",
            "small animal bedding", "bird seed",
        ],
        "brand_indicators": [
            "Royal Canin", "Hill's Science Plan", "Pedigree", "Whiskas",
            "Frontline", "Bob Martin", "Burgess", "Lily's Kitchen",
            "Wainwright's", "James Wellbeloved",
        ],
        "format_signals": [
            "dedicated pet store", "aquatics section", "grooming salon",
            "veterinary practice on-site or adjacent",
        ],
        "chain_indicator": "chains or independents",
        "buying_group_signals": [
            "PETS Industry Federation", "Companion Group",
        ],
        "exclusions": [
            "pet is a minor secondary category alongside a large non-pet primary offer",
        ],
    },
    "Pharmacy and Health": {
        "description": (
            "Retailers primarily offering prescription and over-the-counter medicines, "
            "health supplements, vitamins, personal care, and pharmacy services. "
            "Dispensing pharmacy is the strongest signal."
        ),
        "product_indicators": [
            "prescription medicines", "over-the-counter medicines",
            "health supplements", "vitamins", "personal care",
            "pharmacy services", "first aid",
        ],
        "brand_indicators": [
            "Seven Seas", "Holland & Barrett own-brand", "Solgar", "Bupa",
            "Lloyds Pharmacy", "Day Lewis", "Nurofen", "Gaviscon",
        ],
        "format_signals": [
            "dispensing pharmacy counter", "pharmacist on duty",
            "NHS services signage", "prescription collection point",
        ],
        "chain_indicator": "chains or independents",
        "buying_group_signals": [
            "NPA", "Alphega Pharmacy", "Numark",
        ],
        "exclusions": [
            "no pharmaceutical or supplement offer",
        ],
    },
    "Online Pure Play": {
        "description": (
            "Retailers operating exclusively through a website or marketplace with no "
            "walk-in physical retail premises. The address found will be a warehouse, "
            "fulfilment centre, or registered office rather than a shop."
        ),
        "product_indicators": [
            "any — defined by channel format not product",
        ],
        "brand_indicators": [],
        "format_signals": [
            "website or marketplace only", "no store locator",
            "warehouse or fulfilment centre address",
            "registered office address only",
        ],
        "chain_indicator": "not applicable",
        "buying_group_signals": [],
        "exclusions": [
            "any retailer with a store finder or physical retail location listed",
        ],
    },
    "Discount and Value": {
        "description": (
            "Retailers competing primarily on low price with a broad but often "
            "inconsistent or rotating range. Typical signals include pound-format pricing, "
            "clearance or end-of-line stock, heavy own-label, and a wide variety of "
            "unrelated categories in one store."
        ),
        "product_indicators": [
            "household goods", "cleaning products", "stationery",
            "confectionery", "toiletries", "seasonal items",
            "party supplies", "DIY basics",
        ],
        "brand_indicators": [
            "own-label dominant", "mixed clearance brands",
        ],
        "format_signals": [
            "pound-format pricing", "clearance stock",
            "end-of-line stock", "rotating range",
            "wide variety of unrelated categories",
        ],
        "chain_indicator": "chains or independents",
        "buying_group_signals": [],
        "exclusions": [
            "curated specialist range with consistent stock",
            "premium positioning",
        ],
    },
    "Department Stores and Mixed Retail": {
        "description": (
            "Large format retailers selling across multiple unrelated categories "
            "including clothing, homeware, electricals, beauty, food, and accessories "
            "in a single large building, often multi-floor. Concession brands within "
            "the store are common."
        ),
        "product_indicators": [
            "clothing", "homeware", "electricals", "beauty", "food hall",
            "accessories", "furniture", "toys", "stationery",
        ],
        "brand_indicators": [
            "concession brands", "designer labels", "own-label ranges",
        ],
        "format_signals": [
            "single large store or small number of flagship stores",
            "multi-floor", "concession counters",
            "in-store café or restaurant",
        ],
        "chain_indicator": "small number of flagship locations typical",
        "buying_group_signals": [],
        "exclusions": [
            "small format or specialist retailers",
        ],
    },
    "Wholesale Cash and Carry and Foodservice": {
        "description": (
            "Businesses that sell primarily to other businesses rather than directly to "
            "consumers. Signals include trade-only access or registration required to buy, "
            "catering pack sizes, bulk pricing, and delivery to commercial premises."
        ),
        "product_indicators": [
            "catering pack sizes", "bulk foods", "commercial cleaning",
            "disposables", "catering equipment", "bulk beverages",
        ],
        "brand_indicators": [
            "catering-size brands", "foodservice own-label",
        ],
        "format_signals": [
            "trade-only access", "membership or registration required",
            "bulk pricing", "delivery to commercial premises",
            "warehouse format",
        ],
        "chain_indicator": "chains or independents",
        "buying_group_signals": [
            "Landmark Wholesale", "Today's Group", "Confex",
            "Caterforce", "Fairway Foodservice",
        ],
        "exclusions": [
            "clear consumer-facing retail with walk-in shopping",
        ],
    },
    "Independent General Retail": {
        "description": (
            "Single-site or very small independently owned retailers that do not fit "
            "cleanly into any of the above specialist channels. Use this channel only "
            "when no other channel produces a confidence score above 0.55. This is "
            "explicitly the catch-all channel."
        ),
        "product_indicators": [
            "mixed or unclear product range",
        ],
        "brand_indicators": [],
        "format_signals": [
            "single site", "very small independent",
        ],
        "chain_indicator": "independents only",
        "buying_group_signals": [],
        "exclusions": [],
    },
}
