from app.models.game_models import Event, Storyline

STORYLINE_EVENTS: dict[Storyline, list[Event]] = {
    Storyline.COMMON: [
        Event(id=1, number=12, title="The Crumbling Bridge", storyline=Storyline.COMMON, image_key="bridge"),
        Event(id=2, number=15, title="Whispering Crossroads", storyline=Storyline.COMMON, image_key="crossroads"),
        Event(id=3, number=10, title="Gate of the Ancient Archive", storyline=Storyline.COMMON, image_key="archive_gate"),
    ],
    Storyline.DARK_SWAMP: [
        Event(id=4, number=14, title="Mire of Spaghetti Code", storyline=Storyline.DARK_SWAMP, image_key="swamp_mire"),
        Event(id=5, number=16, title="Bog of Circular Dependencies", storyline=Storyline.DARK_SWAMP, image_key="swamp_bog"),
        Event(id=6, number=11, title="Sunken Monolith Altar", storyline=Storyline.DARK_SWAMP, image_key="swamp_altar"),
    ],
    Storyline.ENCHANTED_FOREST: [
        Event(id=7, number=13, title="Grove of Abstract Trees", storyline=Storyline.ENCHANTED_FOREST, image_key="forest_grove"),
        Event(id=8, number=15, title="Canopy of Decoupled Paths", storyline=Storyline.ENCHANTED_FOREST, image_key="forest_canopy"),
        Event(id=9, number=12, title="Shrine of Clean Interfaces", storyline=Storyline.ENCHANTED_FOREST, image_key="forest_shrine"),
    ],
    Storyline.MOUNTAIN_FORTRESS: [
        Event(id=10, number=14, title="Bastion of High Availability", storyline=Storyline.MOUNTAIN_FORTRESS, image_key="mountain_bastion"),
        Event(id=11, number=17, title="Citadel of Formal Proofs", storyline=Storyline.MOUNTAIN_FORTRESS, image_key="mountain_citadel"),
        Event(id=12, number=13, title="Summit of Resilient Systems", storyline=Storyline.MOUNTAIN_FORTRESS, image_key="mountain_summit"),
    ],
}

BOSS_EVENT = Event(
    id=99,
    number=20,
    title="The Architectural Overlord",
    storyline=Storyline.MOUNTAIN_FORTRESS,
    image_key="boss_overlord",
)


def get_event_for_step(storyline: Storyline, tile_index: int, in_boss_fight: bool) -> Event:
    if in_boss_fight:
        return BOSS_EVENT
    events = STORYLINE_EVENTS[storyline]
    safe_index = min(tile_index, len(events) - 1)
    return events[safe_index]
