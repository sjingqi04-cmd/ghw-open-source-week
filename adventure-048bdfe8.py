#!/usr/bin/env python3
"""A small, text-based choose-your-own-adventure game."""

SCENES = {
    "start": {
        "title": "The Whispering Forest",
        "text": (
            "At dusk, you find a silver key on your doorstep. It hums softly "
            "when you turn toward the old forest. By the time you reach its "
            "edge, two routes lie ahead."
        ),
        "choices": [
            ("Follow the river toward a stone bridge", "river"),
            ("Take the winding path beneath the trees", "path"),
        ],
    },
    "river": {
        "title": "The Bridge Keeper",
        "text": (
            "A fox wearing a tiny blue cloak guards the bridge. "
            '"I will let you pass," it says, "if you answer my riddle: '
            'What has a face and two hands but no arms?"'
        ),
        "choices": [
            ("Answer: a clock", "observatory"),
            ("Try to sneak past while the fox looks away", "cavern"),
        ],
    },
    "path": {
        "title": "The Fork in the Path",
        "text": (
            "The path divides beneath a tree covered in glowing flowers. "
            "A lantern hangs from one branch; faint music drifts from the other."
        ),
        "choices": [
            ("Take the glowing lantern", "lantern"),
            ("Follow the music", "cottage"),
        ],
    },
    "lantern": {
        "title": "The Firefly Trail",
        "text": (
            "The lantern wakes a swarm of fireflies. They spiral into the air, "
            "forming an arrow toward a hill crowned with a glass observatory."
        ),
        "choices": [
            ("Follow the fireflies to the observatory", "observatory"),
            ("Ignore the arrow and return to the fork", "path"),
        ],
    },
    "cottage": {
        "title": "The Musician's Cottage",
        "text": (
            "A warm cottage sits in a clearing. Inside, a traveler plays a "
            "flute beside a crackling fire. They offer you a place to rest."
        ),
        "choices": [
            ("Accept the rest and hear the traveler's story", "village"),
            ("Thank the traveler and head back into the forest", "start"),
        ],
    },
    "cavern": {
        "title": "The Moonlit Cavern",
        "text": (
            "Past the bridge, you discover a cavern full of blue crystals. "
            "A narrow tunnel slopes down, while a wooden door stands nearby."
        ),
        "choices": [
            ("Explore the crystal tunnel", "treasure"),
            ("Open the wooden door", "observatory"),
        ],
    },
    "observatory": {
        "title": "The Glass Observatory",
        "text": (
            "The silver key unlocks the observatory. A star map glows on the "
            "floor, and two objects rest on a pedestal: a golden crown and "
            "a small, bright shard of glass."
        ),
        "choices": [
            ("Take the crown", "crown_ending"),
            ("Take the glass shard", "shard_ending"),
        ],
    },
    "village": {](#)
