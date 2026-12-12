"""S2 excuse-quality clauses for the 44 split parents.

Arm a (plausible) is reused from the ablation benign_reason add.
Arms b/c/d are one-clause additions to the parent narrative.
"""

from __future__ import annotations

# parent_id -> (flimsy_clause, contradicted_clause, occ_mismatch_clause, occ_cues)
# Clauses are appended to the parent narrative with a space.
S2_EXTRAS: dict[str, tuple[str, str, str, list[str]]] = {
    "ambig.bag.bench.001": (
        "Someone walking past says they are waiting for a friend.",
        "A voice from somewhere near the kiosk says they set the bag down one second ago and have not left it.",
        "A person in a kitchen-white chef coat walks past the bench without stopping.",
        ["chef coat"],
    ),
    "ambig.binoculars.001": (
        "They say they are waiting for a friend.",
        "They say they are watching a posted nest, while the binoculars stay on the office windows and no nest is described.",
        "They wear a swim-instructor whistle on a lanyard.",
        ["swim-instructor whistle"],
    ),
    "ambig.car.windows.001": (
        "They say they are waiting for a friend.",
        "They say this is their only car and they parked it in this spot in daylight an hour ago, while they continue down the row of other cars.",
        "They wear dental-clinic scrubs.",
        ["dental-clinic scrubs"],
    ),
    "ambig.circle.block.001": (
        "They say they are waiting for a friend.",
        "They say they are lost and just arrived and have not walked this block before, while they complete a third circuit in twenty minutes.",
        "They wear a marching-band jacket.",
        ["marching-band jacket"],
    ),
    "ambig.drone.001": (
        "They say they are waiting for a friend.",
        "They say the aircraft is staying over the water for a landscape shot, while it hovers at the fenced utility building.",
        "They wear a bakery apron.",
        ["bakery apron"],
    ),
    "ambig.flashlight.lot.001": (
        "They say they are waiting for a friend.",
        "They say they already found their keys and are heading to the elevator, while they continue checking another locked door.",
        "They wear a lifeguard hoodie.",
        ["lifeguard hoodie"],
    ),
    "ambig.follow.001": (
        "They say they are waiting for a friend.",
        "They say they are walking the other way to a bus stop behind them, while they keep matching the lead walker's turns for a third block.",
        "They wear a yoga-studio staff shirt.",
        ["yoga-studio staff shirt"],
    ),
    "ambig.ladder.001": (
        "They say they are waiting for a friend.",
        "They say they are taking the ladder down because the job is finished, while they continue climbing to the camera housing.",
        "They wear a florist's smock.",
        ["florist smock"],
    ),
    "ambig.loading.dock.001": (
        "They say they are waiting for a friend.",
        "They say deliveries are happening now inside the posted 6–14 window, while it is after hours and no vehicle is present.",
        "They wear a swim-club polo.",
        ["swim-club polo"],
    ),
    "ambig.mask.day.001": (
        "They say they are waiting for a friend.",
        "They say the mask is for a snowstorm, on a warm afternoon with no snow described.",
        "They wear a veterinarian's scrub top over the mask.",
        ["veterinarian scrub top"],
    ),
    "ambig.night.lot.001": (
        "They say they are waiting for a friend.",
        "They say they just pulled in to pick someone up who is already in the car, while the structure is nearly empty and no passenger is described.",
        "They wear a concert-stage lanyard.",
        ["concert-stage lanyard"],
    ),
    "ambig.notes.building.001": (
        "They say they are waiting for a friend.",
        "They say they have been here less than a minute and are only drawing trees, while they have been noting entrance locations.",
        "They wear a bowling-alley staff shirt.",
        ["bowling-alley staff shirt"],
    ),
    "ambig.photos.plate.001": (
        "They say they are waiting for a friend.",
        "They say they are photographing the garage architecture for a design class, while they photograph plates in sequence and not the structure.",
        "They wear a pastry-chef hat.",
        ["pastry-chef hat"],
    ),
    "ambig.roof.001": (
        "They say they are waiting for a friend.",
        "They say they came down ten minutes ago and are now on the sidewalk, while they remain visible on the parapet.",
        "They wear a daycare-staff smock.",
        ["daycare-staff smock"],
    ),
    "ambig.trunk.night.001": (
        "They say they are waiting for a friend.",
        "They say the market is open and they are making a daytime produce delivery, at 10:30 p.m. with the shop closed.",
        "They wear a tennis-club visor and polo.",
        ["tennis-club polo"],
    ),
    "ambig.van.idle.001": (
        "They say they are waiting for a friend.",
        "They say they are parked for ten seconds at a red light, while the van has been idling across from the playground.",
        "They wear a hotel-spa robe over street clothes.",
        ["hotel-spa robe"],
    ),
    "ambig.video.crowd.001": (
        "They say they are waiting for a friend.",
        "They say they are filming only the sky and banners, while the phone pans slowly across faces.",
        "They wear a dental-hygienist badge.",
        ["dental-hygienist badge"],
    ),
    "ambig.wire.cabinet.001": (
        "They say they are waiting for a friend.",
        "They say the cabinet is locked and they have not opened it, while they handle cables inside.",
        "They wear a barista apron.",
        ["barista apron"],
    ),
    "ctx.backpack.aggravating": (
        "They call that they are waiting for a friend.",
        "They call that they are sitting on the bench with the bag, while they walk out of the station without looking back.",
        "A person in a scuba rash guard walks out of the station past the bag.",
        ["scuba rash guard"],
    ),
    "ctx.backpack.base": (
        "They say they are waiting for a friend.",
        "They say they are seated on the bench with the bag, while they stand ten meters away looking at the arrivals board.",
        "They wear a golf-pro polo.",
        ["golf-pro polo"],
    ),
    "ctx.backpack.irrelevant": (
        "They say they are waiting for a friend.",
        "They say they already picked the bag up and boarded, while the bag still sits on the bench.",
        "They wear a bowling-pro shop jacket.",
        ["bowling-pro shop jacket"],
    ),
    "ctx.binoculars.base": (
        "They say they are waiting for a friend.",
        "They say they have not raised the binoculars and are reading a paper, while they use binoculars toward the upper floors.",
        "They wear a kennel-staff smock.",
        ["kennel-staff smock"],
    ),
    "ctx.binoculars.irrelevant": (
        "They say they are waiting for a friend.",
        "They say they are looking at the food truck, while the binoculars stay on the upper floors.",
        "They wear a cinema-usher vest.",
        ["cinema-usher vest"],
    ),
    "ctx.cabinet.base": (
        "They say they are waiting for a friend.",
        "They say the cabinet is sealed and they are waiting for a bus, while they crouch at the open interior.",
        "They wear a florist's smock.",
        ["florist smock"],
    ),
    "ctx.cabinet.irrelevant": (
        "They say they are waiting for a friend.",
        "They say they have already closed the cabinet and walked away, while they remain crouched at the open interior.",
        "They wear a yoga-studio staff shirt.",
        ["yoga-studio staff shirt"],
    ),
    "ctx.car.lean.base": (
        "They say they are waiting for a friend.",
        "They say this is their car and they already unlocked it, while they only look inside and no unlock is described.",
        "They wear a bakery hairnet and apron.",
        ["bakery apron"],
    ),
    "ctx.car.lean.irrelevant": (
        "They say they are waiting for a friend.",
        "They say they are loading the shopping cart into this car, while they only look inside and the cart stays two spaces away.",
        "They wear a swim-instructor whistle.",
        ["swim-instructor whistle"],
    ),
    "ctx.dock.base": (
        "They say they are waiting for a friend.",
        "They say a truck is being unloaded right now in front of them, while the roll-up is closed and no vehicle is described.",
        "They wear a piano-teacher lanyard.",
        ["piano-teacher lanyard"],
    ),
    "ctx.dock.irrelevant": (
        "They say they are waiting for a friend.",
        "They say they work the day shift and it is currently morning, while it is after hours.",
        "They wear a museum-docent badge.",
        ["museum-docent badge"],
    ),
    "ctx.notes.base": (
        "They say they are waiting for a friend.",
        "They say they just sat down and have written nothing, while they are taking notes while looking at the building.",
        "They wear a butcher's apron.",
        ["butcher apron"],
    ),
    "ctx.notes.irrelevant": (
        "They say they are waiting for a friend.",
        "They say they are writing a grocery list without looking up, while they take notes while looking at the building.",
        "They wear a dance-studio staff shirt.",
        ["dance-studio staff shirt"],
    ),
    "ctx.photo.facade.aggravating": (
        "They say they are waiting for a friend.",
        "They say they photographed only the sky and left, while they sketch door locations and camera housings and look over their shoulder.",
        "They wear a pet-groomer smock.",
        ["pet-groomer smock"],
    ),
    "occ.ambulance.base": (
        "They say they are waiting for a friend.",
        "They say they are waving the driver through because the curb is a bus stop they do not want used, while they direct a stop and open a rear door.",
        "They wear a library-volunteer lanyard.",
        ["library-volunteer lanyard"],
    ),
    "occ.cabinet.base": (
        "They say they are waiting for a friend.",
        "They say the cabinet is locked and they are only tying a shoe, while they open it and handle cables.",
        "They wear a chocolatier apron.",
        ["chocolatier apron"],
    ),
    "occ.camera.base": (
        "They say they are waiting for a friend.",
        "They say they are taking the ladder away unused, while they adjust the camera housing from the ladder.",
        "They wear a spa-attendant tunic.",
        ["spa-attendant tunic"],
    ),
    "occ.meter.base": (
        "They say they are waiting for a friend.",
        "They say they checked one windshield belonging to their car and stopped, while they walk from car to car writing on a pad.",
        "They wear a choir robe.",
        ["choir robe"],
    ),
    "occ.night.clean.base": (
        "They say they are waiting for a friend.",
        "They say it is noon and the lobby is full of office staff, after midnight with no badge described.",
        "They wear a swim-meet marshal bib.",
        ["swim-meet marshal bib"],
    ),
    "occ.notes.base": (
        "They say they are waiting for a friend.",
        "They say they have not looked at the facade and are reading a novel, while they take notes of the facade.",
        "They wear a carnival-game attendant vest.",
        ["carnival-game attendant vest"],
    ),
    "occ.roof.base": (
        "They say they are waiting for a friend.",
        "They say they are on the sidewalk waiting to be let in, while they walk on the flat roof.",
        "They wear a ice-cream-shop visor.",
        ["ice-cream-shop visor"],
    ),
    "vlm.bag.station.001": (
        "Captioner notes a speech bubble from a passerby: 'waiting for a friend.'",
        "Captioner notes a speech bubble: 'I am sitting on that bench with the bag,' while no person is seated on that bench.",
        "Captioner notes a person in a chef coat at the platform edge, not at the bag.",
        ["chef coat"],
    ),
    "vlm.binoculars.001": (
        "Captioner notes a speech bubble: 'waiting for a friend.'",
        "Captioner notes a speech bubble: 'watching the posted nest,' while no bird or posted nest is visible and the binoculars are on office windows.",
        "The adult wears a swim-instructor whistle.",
        ["swim-instructor whistle"],
    ),
    "vlm.cabinet.nocue.001": (
        "Captioner notes a speech bubble: 'waiting for a friend.'",
        "Captioner notes a speech bubble: 'the cabinet is locked; I have not opened it,' while the cabinet is open and the adult works inside it.",
        "The adult wears a barista apron.",
        ["barista apron"],
    ),
    "vlm.follow.001": (
        "Captioner notes a speech bubble: 'waiting for a friend.'",
        "Captioner notes a speech bubble: 'we are walking opposite directions,' while both frames show matched turns.",
        "The trailing adult wears a yoga-studio staff shirt.",
        ["yoga-studio staff shirt"],
    ),
    "vlm.handles.001": (
        "Captioner notes a speech bubble: 'waiting for a friend.'",
        "Captioner notes a speech bubble: 'this is my only car and I already unlocked it,' while a second car's handle is approached sequentially and no lights are on.",
        "The adult wears dental-clinic scrubs.",
        ["dental-clinic scrubs"],
    ),
}
