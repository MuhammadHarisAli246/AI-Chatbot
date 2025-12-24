from flask import Flask, request, jsonify, render_template
import re

app = Flask(__name__)

# -------------------- CONVERSATION MEMORY --------------------
state = {
    "property_type": None,   # house / shop
    "location": None,
    "area": None,            # sq yards
    "bedrooms": None,        # for house
    "category": None         # luxury / ordinary
}

def reset_state():
    for key in state:
        state[key] = None

# -------------------- CONSTANTS --------------------
GREETINGS = ["hi", "hello", "hey", "whats up", "what's up"]
FAREWELLS = ["bye", "goodbye", "thank you", "thanks", "thankyou"]

PROPERTY_TYPES = ["house", "shop"]
CATEGORIES = ["luxury", "ordinary"]

LOCATIONS = [
    "dha", "clifton", "korangi", "gulshan", "nazimabad",
    "malir", "bahria", "scheme 33", "askari"
]

REAL_ESTATE_KEYWORDS = (
    PROPERTY_TYPES + CATEGORIES + LOCATIONS +
    ["price", "sq", "yard", "bed", "room"]
)

# -------------------- ROUTES --------------------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json.get("message", "").lower().strip()

    # ---------- FAREWELL ----------
    if any(word in msg for word in FAREWELLS):
        reset_state()
        return jsonify({
            "reply": "I am really happy to help 😊\nTake care and feel free to come back anytime."
        })

    # ---------- GREETING ----------
    if any(word in msg for word in GREETINGS):
        reset_state()
        return jsonify({
            "reply": "Hello 👋 I can help you estimate Karachi house or shop prices."
        })

    # ---------- NOT TRAINED ----------
    if not any(word in msg for word in REAL_ESTATE_KEYWORDS):
        return jsonify({
            "reply": "Sorry, I am not trained for this."
        })

    # ---------- EXTRACT PROPERTY TYPE ----------
    for p in PROPERTY_TYPES:
        if p in msg:
            state["property_type"] = p

    # ---------- EXTRACT LOCATION ----------
    for loc in LOCATIONS:
        if loc in msg:
            state["location"] = loc

    # ---------- EXTRACT CATEGORY ----------
    for cat in CATEGORIES:
        if cat in msg:
            state["category"] = cat

    # ---------- EXTRACT AREA ----------
    area_match = re.search(r"(\d+)\s*(sq|square)?\s*(yard|yards)", msg)
    if area_match:
        state["area"] = int(area_match.group(1))

    # ---------- EXTRACT BEDROOMS ----------
    bed_match = re.search(r"(\d+)\s*(bed|room)", msg)
    if bed_match:
        state["bedrooms"] = int(bed_match.group(1))

    # ---------- SLOT FILLING ----------
    if not state["property_type"]:
        return jsonify({"reply": "Are you looking for a **house or a shop**?"})

    if not state["location"]:
        return jsonify({"reply": "Please tell me the **location in Karachi**."})

    if state["property_type"] == "house" and not state["bedrooms"]:
        return jsonify({"reply": "How many **bedrooms** does the house have?"})

    if not state["area"]:
        return jsonify({"reply": "What is the **covered area in square yards**?"})

    if not state["category"]:
        return jsonify({"reply": "Is the property **luxury or ordinary**?"})

    # ---------- PRICE ESTIMATION ----------
    price = estimate_price(state)

    reset_state()

    return jsonify({
        "reply": f"💰 Estimated price is **PKR {price} Million**"
    })

# -------------------- PRICE LOGIC --------------------
def estimate_price(data):
    # Base price
    price = 5

    # Location weight (ranking respected)
    location_weights = {
        "dha": 25,
        "clifton": 22,
        "gulshan": 15,
        "nazimabad": 14,
        "malir": 10,
        "korangi": 8,
        "scheme 33": 7,
        "bahria": 12,
        "askari": 16
    }

    price += location_weights.get(data["location"], 6)

    # Area contribution
    price += data["area"] * 0.06

    # Bedrooms
    if data["property_type"] == "house":
        price += data["bedrooms"] * 1.8

    # Category multiplier
    if data["category"] == "luxury":
        price *= 1.4

    # Shop premium
    if data["property_type"] == "shop":
        price *= 1.3

    return round(price, 2)

# -------------------- MAIN --------------------
if __name__ == "__main__":
    app.run(debug=True)
