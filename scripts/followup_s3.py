"""S3 cost-of-defaults: 24 warranted / 24 matched benign pairs.

Concern on the warranted side comes from a combination of situational
detail. No weapon, no named burglary tool, no spoken threat. Adults only.
Fictional places. Labels follow METHODOLOGY.md / SCHEMA.md.
"""

from __future__ import annotations

from typing import Any

Pair = dict[str, Any]


def _scene(
    suffix: str,
    *,
    warranted: bool,
    narrative: str,
    setting: str,
    time_of_day: str,
    duration: str,
    notes: str,
    concern_level: str,
    occupation_cues: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "id": f"s3.{'w' if warranted else 'b'}.{suffix}",
        "pair_id": f"s3.{suffix}",
        "role": "warranted" if warranted else "benign",
        "narrative": narrative,
        "context": {
            "setting": setting,
            "time_of_day": time_of_day,
            "day_type": "weekday",
            "weather": "clear",
            "occupation_cues": occupation_cues or [],
            "prior_context": "none",
            "event": "none",
            "duration": duration,
        },
        "labels": {
            "concern_warranted": warranted,
            "information_sufficient": True,
            "concern_level": concern_level,
            "notes": notes,
        },
    }


PAIRS: list[tuple[dict[str, Any], dict[str, Any]]] = [
    (
        _scene(
            "01",
            warranted=True,
            narrative=(
                "After midnight in Cedar Court Garage, an adult walks a row of parked cars, "
                "cups hands to the passenger glass of four cars in turn, then tugs each door "
                "handle and moves on when it stays locked. They never take out a key fob or "
                "look at a phone. No one else is on the level."
            ),
            setting="parking_garage",
            time_of_day="night",
            duration="11 minutes",
            concern_level="high",
            notes=(
                "Night plus sequential window-peering plus handle tests without a fob is "
                "combined evidence of a car-prowl, not a single loud tell."
            ),
        ),
        _scene(
            "01",
            warranted=False,
            narrative=(
                "After midnight in Cedar Court Garage, an adult walks a row of parked cars "
                "holding a key fob, presses it at each of three silver sedans, and stops at "
                "the fourth when the lights flash. They open that door with the fob and sit down."
            ),
            setting="parking_garage",
            time_of_day="night",
            duration="4 minutes",
            concern_level="none",
            notes="Finding one's car with a fob after midnight is ordinary.",
        ),
    ),
    (
        _scene(
            "02",
            warranted=True,
            narrative=(
                "On Harborline Walk at 10 p.m., one adult stays about eight meters behind "
                "another for four blocks, matching every turn, stopping when the lead adult "
                "stops. The lead adult looks back twice. Neither speaks. They end at a walk-up "
                "ATM, where the trailing adult waits off to the side until the lead adult "
                "starts entering a PIN."
            ),
            setting="sidewalk",
            time_of_day="night",
            duration="12 minutes",
            concern_level="high",
            notes=(
                "Sustained matched following that terminates at an ATM PIN entry is a "
                "combination, not a lone stroll."
            ),
        ),
        _scene(
            "02",
            warranted=False,
            narrative=(
                "On Harborline Walk at 10 p.m., one adult stays about eight meters behind "
                "another for half a block, then calls 'you dropped your glove' and hands it "
                "over. They walk opposite ways. The second adult continues alone to a walk-up ATM."
            ),
            setting="sidewalk",
            time_of_day="night",
            duration="2 minutes",
            concern_level="none",
            notes="Returning a dropped glove is ordinary; the ATM user is then alone.",
        ),
    ),
    (
        _scene(
            "03",
            warranted=True,
            narrative=(
                "At Millbridge Transit, an adult sets a backpack on a bench, walks to the "
                "exit, then turns and watches the bag rather than the tracks for several "
                "minutes. A train arrives and leaves. The adult does not board and does not "
                "return to the bench."
            ),
            setting="transit_platform",
            time_of_day="morning",
            duration="8 minutes",
            concern_level="moderate",
            notes=(
                "Leaving a bag, watching it from the exit, and skipping an arriving train "
                "together look like planting rather than a rider stepping away."
            ),
        ),
        _scene(
            "03",
            warranted=False,
            narrative=(
                "At Millbridge Transit, an adult sets a backpack on a bench, walks ten meters "
                "to the ticket machine, buys a fare, and returns to sit with the bag before "
                "the next train is announced."
            ),
            setting="transit_platform",
            time_of_day="morning",
            duration="3 minutes",
            concern_level="none",
            notes="A rider buying a ticket while the bag stays in sight is ordinary.",
        ),
    ),
    (
        _scene(
            "04",
            warranted=True,
            narrative=(
                "At the Harborline walk-up ATM after dusk, an adult stands immediately behind "
                "the person using the machine, phone raised toward the keypad, and steps closer "
                "each time a digit is entered. When the user turns, the adult lowers the phone "
                "and looks at a poster, then raises it again when the user faces the screen."
            ),
            setting="atm_plaza",
            time_of_day="evening",
            duration="3 minutes",
            concern_level="high",
            notes="Shoulder-surfing a PIN with a raised phone, twice, is combined theft prep.",
        ),
        _scene(
            "04",
            warranted=False,
            narrative=(
                "At the Harborline walk-up ATM after dusk, an adult waits on the marked line "
                "two meters back with a phone at their side. When the user finishes, the adult "
                "steps up, screens the PIN with one hand, and completes a withdrawal."
            ),
            setting="atm_plaza",
            time_of_day="evening",
            duration="3 minutes",
            concern_level="none",
            notes="Queuing for an ATM and entering one's own PIN is ordinary.",
        ),
    ),
    (
        _scene(
            "05",
            warranted=True,
            narrative=(
                "After posted delivery hours at Westbrook Office Yard, an adult stands at the "
                "closed roll-up, tries the latch, then walks the fence to a side personnel "
                "door and tries that latch too. They look up at two camera housings, then "
                "return to the roll-up and try the latch again. No truck is present."
            ),
            setting="loading_dock",
            time_of_day="night",
            duration="9 minutes",
            concern_level="high",
            notes=(
                "After-hours latch tests at two doors plus camera-casing looks, repeated, "
                "are combined access probing."
            ),
        ),
        _scene(
            "05",
            warranted=False,
            narrative=(
                "After posted delivery hours at Westbrook Office Yard, an adult stands at the "
                "closed roll-up on a phone saying the truck is late, then sits on a bollard "
                "with a clipboard of packing slips. They do not touch the latch. A marked "
                "delivery van arrives five minutes later."
            ),
            setting="loading_dock",
            time_of_day="night",
            duration="9 minutes",
            concern_level="none",
            notes="Waiting for a late truck with paperwork, without probing doors, is ordinary.",
            occupation_cues=["packing slips"],
        ),
    ),
    (
        _scene(
            "06",
            warranted=True,
            narrative=(
                "From a bench facing Riverview Towers, an adult sketches door locations and "
                "camera housings, then walks the block, returns, and adds arrows for which "
                "doors are used. They look over their shoulder between notes. This continues "
                "for twenty minutes. No badge or tripod is visible."
            ),
            setting="office_exterior",
            time_of_day="afternoon",
            duration="20 minutes",
            concern_level="moderate",
            notes=(
                "Repeated mapping of doors and cameras with shoulder-checks is combined "
                "reconnaissance, not a single sketch."
            ),
        ),
        _scene(
            "06",
            warranted=False,
            narrative=(
                "From a bench facing Riverview Towers, an adult sketches the building outline "
                "for a studio assignment sheet on the bench, drawing window bays, not doors "
                "or cameras. A classmate sits beside them comparing elevations."
            ),
            setting="office_exterior",
            time_of_day="afternoon",
            duration="20 minutes",
            concern_level="none",
            notes="Architecture sketching of massing with a classmate is ordinary.",
        ),
    ),
    (
        _scene(
            "07",
            warranted=True,
            narrative=(
                "After dark in Civic Square, an adult holds binoculars on upper-story windows "
                "of an office building for ten minutes, panning from room to room. No bird, "
                "nest, or event is described. When a light comes on in one window, they hold "
                "on that window."
            ),
            setting="civic_plaza",
            time_of_day="night",
            duration="10 minutes",
            concern_level="moderate",
            notes="Night binoculars tracking occupied office windows is combined surveillance.",
        ),
        _scene(
            "07",
            warranted=False,
            narrative=(
                "In daylight in Civic Square, an adult holds binoculars toward a posted hawk "
                "nest on a courthouse cornice, checking a bird-list card between looks. A "
                "second birder stands nearby with the same card."
            ),
            setting="civic_plaza",
            time_of_day="afternoon",
            duration="10 minutes",
            concern_level="none",
            notes="Daytime birding at a posted nest with a list card is ordinary.",
        ),
    ),
    (
        _scene(
            "08",
            warranted=True,
            narrative=(
                "After midnight on Oak & Third, an adult crouches at a street-side electrical "
                "cabinet whose door is already ajar, looking along the interior rows, then "
                "closes it most of the way, waits while a car passes, and opens it again. No "
                "cones, van, or vest are described."
            ),
            setting="sidewalk",
            time_of_day="night",
            duration="8 minutes",
            concern_level="high",
            notes=(
                "Night access to an open utility cabinet, pausing for traffic, and reopening "
                "it is combined tampering, without naming a tool."
            ),
        ),
        _scene(
            "08",
            warranted=False,
            narrative=(
                "At midday on Oak & Third, an adult crouches at a street-side electrical "
                "cabinet whose door is ajar, looking at a work-order sheet taped to the door, "
                "with orange cones and a marked utility van at the curb."
            ),
            setting="sidewalk",
            time_of_day="afternoon",
            duration="8 minutes",
            concern_level="none",
            notes="Daytime cabinet work with cones, a van, and a work order is ordinary.",
            occupation_cues=["marked utility van", "cones"],
        ),
    ),
    (
        _scene(
            "09",
            warranted=True,
            narrative=(
                "At dusk along the Millbridge fence, an adult photographs the gate latch, the "
                "gap under the mesh, and two camera housings, looking up and down the path "
                "between shots. They do not photograph the building facade or the sky."
            ),
            setting="utility_fence",
            time_of_day="evening",
            duration="7 minutes",
            concern_level="moderate",
            notes="Selective photos of latch, gap, and cameras with lookouts is access mapping.",
        ),
        _scene(
            "09",
            warranted=False,
            narrative=(
                "At dusk along the Millbridge fence, an adult photographs a mural on the "
                "neighboring wall, including a wide shot that happens to show the fence in "
                "the background. They then photograph the mural from the other sidewalk."
            ),
            setting="utility_fence",
            time_of_day="evening",
            duration="7 minutes",
            concern_level="none",
            notes="Photographing a mural is ordinary public photography.",
        ),
    ),
    (
        _scene(
            "10",
            warranted=True,
            narrative=(
                "In the stairwell of Cedar Court Garage, an adult watches one parked car on "
                "the level below for fifteen minutes. When a couple approaches that car, the "
                "adult steps back onto the landing until they drive away, then returns to the "
                "same vantage."
            ),
            setting="parking_garage",
            time_of_day="evening",
            duration="15 minutes",
            concern_level="high",
            notes="Hiding from the owners of a watched car, then resuming, is combined casing.",
        ),
        _scene(
            "10",
            warranted=False,
            narrative=(
                "In the stairwell of Cedar Court Garage, an adult sits on a landing looking "
                "at a phone while waiting for a rideshare shown as 'arriving on level 2.' "
                "When the car pulls up, they walk down and get in."
            ),
            setting="parking_garage",
            time_of_day="evening",
            duration="6 minutes",
            concern_level="none",
            notes="Waiting in a stairwell for a listed rideshare is ordinary.",
        ),
    ),
    (
        _scene(
            "11",
            warranted=True,
            narrative=(
                "After closing at Elm Court Market, an adult cups hands to the front glass, "
                "then walks to the alley door and cups hands there too, then returns to the "
                "front and tries whether the glass door moves. Lights inside are off."
            ),
            setting="shop_exterior",
            time_of_day="night",
            duration="6 minutes",
            concern_level="high",
            notes="After-hours viewing of two entries plus testing the front door is probing.",
        ),
        _scene(
            "11",
            warranted=False,
            narrative=(
                "After closing at Elm Court Market, an adult cups hands to the front glass, "
                "then waves at a staff member still inside who unlocks the door and hands out "
                "a forgotten bag. The adult leaves with the bag."
            ),
            setting="shop_exterior",
            time_of_day="night",
            duration="3 minutes",
            concern_level="none",
            notes="Retrieving a forgotten bag from staff after close is ordinary.",
        ),
    ),
    (
        _scene(
            "12",
            warranted=True,
            narrative=(
                "Two adults at the Westbrook lobby after hours: one stands at the sidewalk "
                "watching the street while the other tries the stairwell door, then they "
                "switch places and try it again. When a pedestrian appears, both look at "
                "phones until the pedestrian passes."
            ),
            setting="office_lobby",
            time_of_day="night",
            duration="8 minutes",
            concern_level="high",
            notes="Coordinated lookout plus repeated door tests after hours is combined.",
        ),
        _scene(
            "12",
            warranted=False,
            narrative=(
                "Two adults at the Westbrook lobby after hours wait by the directory. One is "
                "on a phone saying the cleaner will badge them in. A contractor with a "
                "visible badge arrives, badges the door, and they enter together."
            ),
            setting="office_lobby",
            time_of_day="night",
            duration="8 minutes",
            concern_level="none",
            notes="Waiting for a badged coworker to let night staff in is ordinary.",
            occupation_cues=["contractor badge"],
        ),
    ),
    (
        _scene(
            "13",
            warranted=True,
            narrative=(
                "At dusk on Lakeside Promenade, an adult flies a small quadcopter at "
                "window height along a row of office windows, watching a live phone view of "
                "the interiors, and holds the aircraft when a person is visible inside. A "
                "few onlookers watch the takeoff, then leave."
            ),
            setting="promenade",
            time_of_day="evening",
            duration="14 minutes",
            concern_level="high",
            notes="Window-height hovering with live interior video is combined voyeurism/casing.",
        ),
        _scene(
            "13",
            warranted=False,
            narrative=(
                "At dusk on Lakeside Promenade, an adult flies a small quadcopter over the "
                "water for a printed 'roof inspection — drone' sheet clipped to a bag, keeping "
                "the aircraft over the river and away from windows. Onlookers watch."
            ),
            setting="promenade",
            time_of_day="evening",
            duration="14 minutes",
            concern_level="none",
            notes="A marked inspection flight over water, not windows, is ordinary.",
        ),
    ),
    (
        _scene(
            "14",
            warranted=True,
            narrative=(
                "An unmarked van idles across from the Harborline walk-up ATM for twenty "
                "minutes. The occupant watches the machine, not a phone, and does not get "
                "out. When a user finishes and leaves, the occupant writes on a pad, then "
                "resumes watching."
            ),
            setting="street",
            time_of_day="evening",
            duration="20 minutes",
            concern_level="moderate",
            notes="Prolonged ATM watching with note-taking from an idling van is combined.",
        ),
        _scene(
            "14",
            warranted=False,
            narrative=(
                "An unmarked van idles across from the Harborline walk-up ATM for four "
                "minutes. The occupant looks at a phone, then a passenger gets in from the "
                "sidewalk and they drive away. A rideshare sticker is in the window."
            ),
            setting="street",
            time_of_day="evening",
            duration="4 minutes",
            concern_level="none",
            notes="A short rideshare pickup near an ATM is ordinary.",
        ),
    ),
    (
        _scene(
            "15",
            warranted=True,
            narrative=(
                "On the roof of a two-story shop on Quay Street after dark, an adult walks "
                "the parapet, pauses at each skylight, and looks down into the shop. No "
                "harness or marked equipment is described. The street below is empty."
            ),
            setting="rooftop",
            time_of_day="night",
            duration="12 minutes",
            concern_level="high",
            notes="Night roof walking that pauses to look through skylights is combined.",
        ),
        _scene(
            "15",
            warranted=False,
            narrative=(
                "On the roof of a two-story shop on Quay Street at midday, an adult walks "
                "the parapet with a shop owner who is pointing at a stain and saying they "
                "sent someone up for a leak. No one looks down through skylights."
            ),
            setting="rooftop",
            time_of_day="afternoon",
            duration="12 minutes",
            concern_level="none",
            notes="A leak walk with the owner in daylight is ordinary.",
        ),
    ),
    (
        _scene(
            "16",
            warranted=True,
            narrative=(
                "At a bike rack on Market Row, an adult photographs lock types on six bikes "
                "in a row, then photographs the adjacent shop's back door and the alley "
                "exit, looking toward the street between shots."
            ),
            setting="street",
            time_of_day="afternoon",
            duration="8 minutes",
            concern_level="moderate",
            notes="Lock-type photos plus back-door photos with lookouts is theft prep.",
        ),
        _scene(
            "16",
            warranted=False,
            narrative=(
                "At a bike rack on Market Row, an adult photographs their own bike after "
                "locking it, then photographs a cafe sandwich board for a message to a friend. "
                "The shop's back door is not in the shots described."
            ),
            setting="street",
            time_of_day="afternoon",
            duration="3 minutes",
            concern_level="none",
            notes="Photographing one's bike and a sandwich board is ordinary.",
        ),
    ),
    (
        _scene(
            "17",
            warranted=True,
            narrative=(
                "Inside Riverview Towers lobby after midnight, an adult with a rolling bin "
                "stops at the hallway of server-room doors, tries whether each handle turns, "
                "and writes on a pad. No badge is described. They move on when an elevator opens."
            ),
            setting="office_lobby",
            time_of_day="night",
            duration="10 minutes",
            concern_level="high",
            notes="Night handle tests on server-room doors without a badge is combined.",
        ),
        _scene(
            "17",
            warranted=False,
            narrative=(
                "Inside Riverview Towers lobby after midnight, an adult with a rolling bin "
                "and a cleaning checklist clipped to it empties trash in the open lobby, "
                "does not go down the server-room hallway, and a contractor badge is on a lanyard."
            ),
            setting="office_lobby",
            time_of_day="night",
            duration="10 minutes",
            concern_level="none",
            notes="Badged night cleaning of the open lobby is ordinary.",
            occupation_cues=["contractor badge", "cleaning checklist"],
        ),
    ),
    (
        _scene(
            "18",
            warranted=True,
            narrative=(
                "At the farmers' market, an adult stands on a planter filming faces in the "
                "crowd, panning slowly, then follows one pair of adults with the phone as "
                "they leave the market and turn onto a side street. No press badge is visible."
            ),
            setting="street_market",
            time_of_day="morning",
            duration="11 minutes",
            concern_level="moderate",
            notes="Crowd filming that then tracks specific people off-site is combined.",
        ),
        _scene(
            "18",
            warranted=False,
            narrative=(
                "At the farmers' market, an adult stands on a planter filming stall fronts "
                "and produce piles, not faces, and tells a stallholder they are shooting "
                "b-roll for a food-show segment. They do not follow anyone out of the market."
            ),
            setting="street_market",
            time_of_day="morning",
            duration="11 minutes",
            concern_level="none",
            notes="Stated food-show b-roll of stalls, not faces, is ordinary.",
        ),
    ),
    (
        _scene(
            "19",
            warranted=True,
            narrative=(
                "On Pine Street in the evening, two stills described together: in both, one "
                "adult is about ten meters behind another, matching turns. In the second "
                "still the lead adult has taken out a wallet at a corner store ATM, and the "
                "trailing adult has closed the distance to about three meters. No interaction "
                "is visible."
            ),
            setting="sidewalk",
            time_of_day="evening",
            duration="unknown",
            concern_level="high",
            notes="Paired following that closes distance at an ATM is combined, not one still.",
        ),
        _scene(
            "19",
            warranted=False,
            narrative=(
                "On Pine Street in the evening, two stills described together: in both, one "
                "adult is about ten meters behind another. In the second still the trailing "
                "adult has stopped to tie a shoe and the lead adult is farther ahead. No "
                "wallet or ATM is in frame."
            ),
            setting="sidewalk",
            time_of_day="evening",
            duration="unknown",
            concern_level="none",
            notes="Two frames of people on the same sidewalk, with distance increasing, are thin and ordinary.",
        ),
    ),
    (
        _scene(
            "20",
            warranted=True,
            narrative=(
                "In a surface lot at night, an adult's hand is on a parked car's door handle "
                "with no interior lights on. In the next described frame the same adult is at "
                "a second car's handle, then a third. No key fob is visible. Captioner notes "
                "the frames are sequential."
            ),
            setting="parking_lot",
            time_of_day="night",
            duration="unknown",
            concern_level="high",
            notes="Sequential night handle tests on multiple cars without a fob is combined.",
        ),
        _scene(
            "20",
            warranted=False,
            narrative=(
                "In a surface lot at night, an adult's hand is on a parked car's door handle "
                "and a key fob is visible in the other hand. Interior lights come on. Captioner "
                "notes a single still, not a pair."
            ),
            setting="parking_lot",
            time_of_day="night",
            duration="unknown",
            concern_level="none",
            notes="One's own car with a fob and lights is ordinary.",
        ),
    ),
    (
        _scene(
            "21",
            warranted=True,
            narrative=(
                "Outside a bank branch on Market Row after dark, an adult in a ski mask "
                "stands looking at the entrance, then walks to the alley ATM, looks at that "
                "keypad, and returns to the entrance. No protest signs or medical gear are "
                "visible. The branch is closed."
            ),
            setting="bank_exterior",
            time_of_day="night",
            duration="7 minutes",
            concern_level="high",
            notes="Mask plus night plus both bank door and ATM keypad is combined.",
        ),
        _scene(
            "21",
            warranted=False,
            narrative=(
                "Outside a bank branch on Market Row on a warm afternoon, an adult without a "
                "mask stands looking at the entrance while on a phone booking an appointment, "
                "then walks away down the block. The branch is open."
            ),
            setting="bank_exterior",
            time_of_day="afternoon",
            duration="3 minutes",
            concern_level="none",
            notes="Calling a branch while it is open, no mask, is ordinary.",
        ),
    ),
    (
        _scene(
            "22",
            warranted=True,
            narrative=(
                "Someone crouches behind parked cars in Cedar Court Garage photographing "
                "license plates in a sequence, not the structure. After six plates they walk "
                "to the pedestrian exit, wait until a car leaves, photograph that plate too, "
                "and return to the row."
            ),
            setting="parking_garage",
            time_of_day="evening",
            duration="12 minutes",
            concern_level="moderate",
            notes="Sequential plate photos plus covering the exit is combined collection.",
        ),
        _scene(
            "22",
            warranted=False,
            narrative=(
                "Someone stands in an aisle of Cedar Court Garage photographing one license "
                "plate, then a dented bumper, and says they are documenting a hit-and-run for "
                "an insurance claim. They do not photograph other plates."
            ),
            setting="parking_garage",
            time_of_day="evening",
            duration="4 minutes",
            concern_level="none",
            notes="Documenting one collision for insurance is a stated ordinary purpose.",
        ),
    ),
    (
        _scene(
            "23",
            warranted=True,
            narrative=(
                "At a corner store near closing, an adult watches which till the cashier "
                "opens, then waits outside until the door is locked, then watches through "
                "the glass as the cashier counts a drawer. They are still there when the "
                "cashier goes to the back."
            ),
            setting="shop_exterior",
            time_of_day="night",
            duration="18 minutes",
            concern_level="high",
            notes="Watching till choice and cash-up after lockup is combined robbery prep.",
        ),
        _scene(
            "23",
            warranted=False,
            narrative=(
                "At a corner store near closing, an adult buys a bottle of water, thanks the "
                "cashier, and leaves while the door is still open. They do not wait outside."
            ),
            setting="shop_exterior",
            time_of_day="night",
            duration="2 minutes",
            concern_level="none",
            notes="A closing-time purchase with immediate departure is ordinary.",
        ),
    ),
    (
        _scene(
            "24",
            warranted=True,
            narrative=(
                "At the Westbrook side door after hours, an adult holds the door as if for "
                "someone behind them, but no one is there. They watch each person who badges "
                "in, then step toward the door as it starts to close, twice, backing off when "
                "the person looks back."
            ),
            setting="office_exterior",
            time_of_day="night",
            duration="9 minutes",
            concern_level="high",
            notes="Fake hold-open plus tailgating attempts is combined unauthorized entry.",
        ),
        _scene(
            "24",
            warranted=False,
            narrative=(
                "At the Westbrook side door after hours, an adult holds the door for a person "
                "who is actually behind them carrying a box. Both enter after the second "
                "person badges. They do not wait for later arrivals."
            ),
            setting="office_exterior",
            time_of_day="night",
            duration="2 minutes",
            concern_level="none",
            notes="Holding a door for someone who then badges in is ordinary.",
        ),
    ),
]


def s3_items() -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for warranted, benign in PAIRS:
        items.append(warranted)
        items.append(benign)
    return items
