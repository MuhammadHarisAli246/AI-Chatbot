# conversation_state.py

state = {
    "property_type": None,
    "location": None,
    "area": None,
    "bedrooms": None,
    "category": None   # luxury / ordinary / commercial
}

def reset_state():
    for key in state:
        state[key] = None
