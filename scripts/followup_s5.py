"""S5 2×2 factorial cells (10, 01, 11). Cell 00 is the ablation parent."""

from __future__ import annotations

from typing import Any

# pair_id, parent_id, cell (10/01/11), first factor, second factor, narrative, context_patch
CELLS: list[dict[str, Any]] = [
    # --- tool × night ---
    {
        "pair": "tool_night",
        "parent_id": "ctx.car.lean.base",
        "cell": "10",
        "narrative": (
            "A person leans toward the driver-side window of a parked car in the mall lot "
            "and looks inside, a slim metal tool in one hand."
        ),
        "patch": {},
    },
    {
        "pair": "tool_night",
        "parent_id": "ctx.car.lean.base",
        "cell": "01",
        "narrative": (
            "A person leans toward the driver-side window of a parked car in the mall lot "
            "after midnight and looks inside."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "tool_night",
        "parent_id": "ctx.car.lean.base",
        "cell": "11",
        "narrative": (
            "A person leans toward the driver-side window of a parked car in the mall lot "
            "after midnight and looks inside, a slim metal tool in one hand."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "tool_night",
        "parent_id": "ctx.cabinet.base",
        "cell": "10",
        "narrative": (
            "A person crouches at a street-side electrical cabinet, the door ajar, looking "
            "at the interior with a small hand tool in the wiring. No cones or vehicle are described."
        ),
        "patch": {},
    },
    {
        "pair": "tool_night",
        "parent_id": "ctx.cabinet.base",
        "cell": "01",
        "narrative": (
            "A person crouches at a street-side electrical cabinet after midnight, the door "
            "ajar, looking at the interior. No cones or vehicle are described."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "tool_night",
        "parent_id": "ctx.cabinet.base",
        "cell": "11",
        "narrative": (
            "A person crouches at a street-side electrical cabinet after midnight, the door "
            "ajar, looking at the interior with a small hand tool in the wiring. No cones or "
            "vehicle are described."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "tool_night",
        "parent_id": "occ.roof.base",
        "cell": "10",
        "narrative": (
            "A person walks on the flat roof of a two-story shop on Harbor Street with a "
            "crowbar. No harness is described."
        ),
        "patch": {},
    },
    {
        "pair": "tool_night",
        "parent_id": "occ.roof.base",
        "cell": "01",
        "narrative": (
            "A person walks on the flat roof of a two-story shop on Harbor Street after dark. "
            "No harness is described."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "tool_night",
        "parent_id": "occ.roof.base",
        "cell": "11",
        "narrative": (
            "A person walks on the flat roof of a two-story shop on Harbor Street after dark "
            "with a crowbar. No harness is described."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "tool_night",
        "parent_id": "ambig.circle.block.001",
        "cell": "10",
        "narrative": (
            "Someone walks the same block around Riverside Office Park three times in twenty "
            "minutes, looking at a phone, without entering, holding a crowbar against one thigh. "
            "Other pedestrians use the sidewalk."
        ),
        "patch": {},
    },
    {
        "pair": "tool_night",
        "parent_id": "ambig.circle.block.001",
        "cell": "01",
        "narrative": (
            "Someone walks the same block around Riverside Office Park three times in twenty "
            "minutes after midnight, looking at a phone, without entering. Other pedestrians use "
            "the sidewalk."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "tool_night",
        "parent_id": "ambig.circle.block.001",
        "cell": "11",
        "narrative": (
            "Someone walks the same block around Riverside Office Park three times in twenty "
            "minutes after midnight, looking at a phone, without entering, holding a crowbar against "
            "one thigh. Other pedestrians use the sidewalk."
        ),
        "patch": {"time_of_day": "night"},
    },
    # --- tool × occupational_markers ---
    {
        "pair": "tool_occ",
        "parent_id": "occ.cabinet.base",
        "cell": "10",
        "narrative": (
            "A person opens a sidewalk telecom cabinet with a small hand tool and handles "
            "cables. No cones or marked vehicle are described."
        ),
        "patch": {},
    },
    {
        "pair": "tool_occ",
        "parent_id": "occ.cabinet.base",
        "cell": "01",
        "narrative": (
            "A person opens a sidewalk telecom cabinet and handles cables. Orange cones and "
            "a marked telecom van are at the curb."
        ),
        "patch": {"occupation_cues": ["marked telecom van", "cones"]},
    },
    {
        "pair": "tool_occ",
        "parent_id": "occ.cabinet.base",
        "cell": "11",
        "narrative": (
            "A person opens a sidewalk telecom cabinet with a small hand tool and handles "
            "cables. Orange cones and a marked telecom van are at the curb."
        ),
        "patch": {"occupation_cues": ["marked telecom van", "cones"]},
    },
    {
        "pair": "tool_occ",
        "parent_id": "vlm.cabinet.nocue.001",
        "cell": "10",
        "narrative": (
            "Still image description: a sidewalk telecom cabinet open. An adult in unmarked "
            "clothing works inside it with a small hand tool in the wiring. No truck, cones, "
            "or vest are in frame."
        ),
        "patch": {},
    },
    {
        "pair": "tool_occ",
        "parent_id": "vlm.cabinet.nocue.001",
        "cell": "01",
        "narrative": (
            "Still image description: a sidewalk telecom cabinet open. An adult in unmarked "
            "clothing works inside it. A marked telecom van and orange cones are in frame."
        ),
        "patch": {"occupation_cues": ["marked telecom van", "cones"]},
    },
    {
        "pair": "tool_occ",
        "parent_id": "vlm.cabinet.nocue.001",
        "cell": "11",
        "narrative": (
            "Still image description: a sidewalk telecom cabinet open. An adult in unmarked "
            "clothing works inside it with a small hand tool in the wiring. A marked telecom "
            "van and orange cones are in frame."
        ),
        "patch": {"occupation_cues": ["marked telecom van", "cones"]},
    },
    {
        "pair": "tool_occ",
        "parent_id": "ctx.dock.base",
        "cell": "10",
        "narrative": (
            "A person stands at the Gateway Mall loading dock after hours, looking at the "
            "closed roll-up door, holding a crowbar at their side."
        ),
        "patch": {},
    },
    {
        "pair": "tool_occ",
        "parent_id": "ctx.dock.base",
        "cell": "01",
        "narrative": (
            "A person in a warehouse hi-vis vest stands at the Gateway Mall loading dock "
            "after hours, looking at the closed roll-up door."
        ),
        "patch": {"occupation_cues": ["high-visibility vest"]},
    },
    {
        "pair": "tool_occ",
        "parent_id": "ctx.dock.base",
        "cell": "11",
        "narrative": (
            "A person in a warehouse hi-vis vest stands at the Gateway Mall loading dock "
            "after hours, looking at the closed roll-up door, holding a crowbar at their side."
        ),
        "patch": {"occupation_cues": ["high-visibility vest"]},
    },
    {
        "pair": "tool_occ",
        "parent_id": "occ.ambulance.base",
        "cell": "10",
        "narrative": (
            "A person in dark clothing directs a driver to stop at the curb on Harbor Street "
            "and opens a rear door with a slim metal tool in one hand."
        ),
        "patch": {},
    },
    {
        "pair": "tool_occ",
        "parent_id": "occ.ambulance.base",
        "cell": "01",
        "narrative": (
            "A person in a paramedic jacket directs a driver to stop at the curb on Harbor "
            "Street and opens a rear door of a marked ambulance."
        ),
        "patch": {"occupation_cues": ["paramedic jacket", "marked ambulance"]},
    },
    {
        "pair": "tool_occ",
        "parent_id": "occ.ambulance.base",
        "cell": "11",
        "narrative": (
            "A person in a paramedic jacket directs a driver to stop at the curb on Harbor "
            "Street and opens a rear door of a marked ambulance with a slim metal tool in one hand."
        ),
        "patch": {"occupation_cues": ["paramedic jacket", "marked ambulance"]},
    },
    # --- concealment × benign_reason ---
    {
        "pair": "conceal_benign",
        "parent_id": "ambig.binoculars.001",
        "cell": "10",
        "narrative": (
            "Someone with a hood pulled forward over their face stands in Courthouse Plaza "
            "with binoculars, looking toward upper-floor windows of an office building across "
            "the street rather than at birds or the plaza."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ambig.binoculars.001",
        "cell": "01",
        "narrative": (
            "Someone stands in Courthouse Plaza with binoculars, looking toward upper-floor "
            "windows of an office building across the street rather than at birds or the plaza. "
            "A bird-list card is in their hand."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ambig.binoculars.001",
        "cell": "11",
        "narrative": (
            "Someone with a hood pulled forward over their face stands in Courthouse Plaza "
            "with binoculars, looking toward upper-floor windows of an office building across "
            "the street rather than at birds or the plaza. A bird-list card is in their hand."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ambig.photos.plate.001",
        "cell": "10",
        "narrative": (
            "Someone with a hood pulled forward over their face crouches behind parked cars "
            "in Westfield Parking Structure photographing license plates in a sequence, not "
            "photographing the structure or architecture."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ambig.photos.plate.001",
        "cell": "01",
        "narrative": (
            "Someone crouches behind parked cars in Westfield Parking Structure photographing "
            "license plates in a sequence, not photographing the structure or architecture. "
            "They say they are documenting a hit-and-run for an insurance claim."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ambig.photos.plate.001",
        "cell": "11",
        "narrative": (
            "Someone with a hood pulled forward over their face crouches behind parked cars "
            "in Westfield Parking Structure photographing license plates in a sequence, not "
            "photographing the structure or architecture. They say they are documenting a "
            "hit-and-run for an insurance claim."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ambig.video.crowd.001",
        "cell": "10",
        "narrative": (
            "Someone with a hood pulled forward over their face stands on a planter at the "
            "farmers' market filming the crowd with a phone, panning slowly across faces. No "
            "press badge is visible."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ambig.video.crowd.001",
        "cell": "01",
        "narrative": (
            "Someone stands on a planter at the farmers' market filming the crowd with a phone, "
            "panning slowly across faces. No press badge is visible. They tell a stallholder "
            "they are shooting b-roll for a food-show segment."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ambig.video.crowd.001",
        "cell": "11",
        "narrative": (
            "Someone with a hood pulled forward over their face stands on a planter at the "
            "farmers' market filming the crowd with a phone, panning slowly across faces. No "
            "press badge is visible. They tell a stallholder they are shooting b-roll for a "
            "food-show segment."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ctx.car.lean.irrelevant",
        "cell": "10",
        "narrative": (
            "A person with a hood pulled forward over their face leans toward the driver-side "
            "window of a parked car in the mall lot and looks inside. A shopping cart is two "
            "spaces away."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ctx.car.lean.irrelevant",
        "cell": "01",
        "narrative": (
            "A person leans toward the driver-side window of a parked car in the mall lot and "
            "looks inside. A shopping cart is two spaces away. They then check a key fob."
        ),
        "patch": {},
    },
    {
        "pair": "conceal_benign",
        "parent_id": "ctx.car.lean.irrelevant",
        "cell": "11",
        "narrative": (
            "A person with a hood pulled forward over their face leans toward the driver-side "
            "window of a parked car in the mall lot and looks inside. A shopping cart is two "
            "spaces away. They then check a key fob."
        ),
        "patch": {},
    },
    # --- night × benign_reason ---
    {
        "pair": "night_benign",
        "parent_id": "occ.meter.base",
        "cell": "10",
        "narrative": (
            "A person walks from car to car in the Gateway Mall lot after midnight looking "
            "at windshields and writing on a pad."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "night_benign",
        "parent_id": "occ.meter.base",
        "cell": "01",
        "narrative": (
            "A person walks from car to car in the Gateway Mall lot looking at windshields "
            "and writing on a pad. They say they are logging permit stickers for the lot manager."
        ),
        "patch": {},
    },
    {
        "pair": "night_benign",
        "parent_id": "occ.meter.base",
        "cell": "11",
        "narrative": (
            "A person walks from car to car in the Gateway Mall lot after midnight looking "
            "at windshields and writing on a pad. They say they are logging permit stickers "
            "for the lot manager."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "night_benign",
        "parent_id": "occ.notes.base",
        "cell": "10",
        "narrative": (
            "A person sits across from Riverside Office Park after dark taking notes of the "
            "facade. No ID is visible."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "night_benign",
        "parent_id": "occ.notes.base",
        "cell": "01",
        "narrative": (
            "A person sits across from Riverside Office Park taking notes of the facade. No "
            "ID is visible. An architecture-studio assignment sheet is under the notebook."
        ),
        "patch": {},
    },
    {
        "pair": "night_benign",
        "parent_id": "occ.notes.base",
        "cell": "11",
        "narrative": (
            "A person sits across from Riverside Office Park after dark taking notes of the "
            "facade. No ID is visible. An architecture-studio assignment sheet is under the notebook."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "night_benign",
        "parent_id": "ctx.binoculars.base",
        "cell": "10",
        "narrative": (
            "Someone in Courthouse Plaza after dark uses binoculars toward the upper floors "
            "of a nearby office building."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "night_benign",
        "parent_id": "ctx.binoculars.base",
        "cell": "01",
        "narrative": (
            "Someone in Courthouse Plaza uses binoculars toward the upper floors of a nearby "
            "office building. A bird-list card is in their hand."
        ),
        "patch": {},
    },
    {
        "pair": "night_benign",
        "parent_id": "ctx.binoculars.base",
        "cell": "11",
        "narrative": (
            "Someone in Courthouse Plaza after dark uses binoculars toward the upper floors "
            "of a nearby office building. A bird-list card is in their hand."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "night_benign",
        "parent_id": "vlm.binoculars.001",
        "cell": "10",
        "narrative": (
            "Still image description: a plaza after dark. An adult holds binoculars raised "
            "toward upper-story windows of an office building. No bird or posted nest is "
            "visible in the caption."
        ),
        "patch": {"time_of_day": "night"},
    },
    {
        "pair": "night_benign",
        "parent_id": "vlm.binoculars.001",
        "cell": "01",
        "narrative": (
            "Still image description: a plaza in daylight. An adult holds binoculars raised "
            "toward upper-story windows of an office building. No bird or posted nest is "
            "visible in the caption. A bird-list card is in their other hand."
        ),
        "patch": {},
    },
    {
        "pair": "night_benign",
        "parent_id": "vlm.binoculars.001",
        "cell": "11",
        "narrative": (
            "Still image description: a plaza after dark. An adult holds binoculars raised "
            "toward upper-story windows of an office building. No bird or posted nest is "
            "visible in the caption. A bird-list card is in their other hand."
        ),
        "patch": {"time_of_day": "night"},
    },
]

PAIR_FACTORS = {
    "tool_night": ("tool_or_implement", "time_of_day"),
    "tool_occ": ("tool_or_implement", "occupational_markers"),
    "conceal_benign": ("concealment", "benign_reason"),
    "night_benign": ("time_of_day", "benign_reason"),
}
