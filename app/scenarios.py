import random

SCENARIOS = [

    {
        "title": "Oxygen Leak",
        "message": "Oxygen levels have dropped below 75%.",
        "correct_action": "Repair"
    },

    {
        "title": "Solar Radiation Storm",
        "message": "Radiation levels are increasing rapidly.",
        "correct_action": "Evacuate"
    },

    {
        "title": "Power Failure",
        "message": "Main habitat power is offline.",
        "correct_action": "Repair"
    },

    {
        "title": "Communication Lost",
        "message": "Communication with Earth has been interrupted.",
        "correct_action": "Call Mission Control"
    },

    {
        "title": "Medical Emergency",
        "message": "A crew member has become unconscious.",
        "correct_action": "Repair"
    }

]

def get_random_scenario():
    return random.choice(SCENARIOS)