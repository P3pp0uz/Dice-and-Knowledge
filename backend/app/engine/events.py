from app.models.game_models import Event, Storyline

STORYLINE_EVENTS: dict[Storyline, list[Event]] = {
    Storyline.COMMON: [
        Event(id=1, number=12, title="Il Ponte Crollante", storyline=Storyline.COMMON, image_key="bridge"),
        Event(id=2, number=15, title="Il Bivio dei Sussurri", storyline=Storyline.COMMON, image_key="crossroads"),
        Event(id=3, number=10, title="Porta dell'Archivio Antico", storyline=Storyline.COMMON, image_key="archive_gate"),
    ],
    Storyline.DARK_SWAMP: [
        Event(id=4, number=14, title="Palude del Codice Spaghetti", storyline=Storyline.DARK_SWAMP, image_key="swamp_mire"),
        Event(id=5, number=16, title="Acquitrino delle Dipendenze Circolari", storyline=Storyline.DARK_SWAMP, image_key="swamp_bog"),
        Event(id=6, number=11, title="Altare del Monolite Sommerso", storyline=Storyline.DARK_SWAMP, image_key="swamp_altar"),
        Event(id=7, number=15, title="Guado della Nebbia Stagnante", storyline=Storyline.DARK_SWAMP, image_key="swamp_ford"),
    ],
    Storyline.ENCHANTED_FOREST: [
        Event(id=8, number=13, title="Radura degli Alberi Astratti", storyline=Storyline.ENCHANTED_FOREST, image_key="forest_grove"),
        Event(id=9, number=15, title="Chiome dei Sentieri Disaccoppiati", storyline=Storyline.ENCHANTED_FOREST, image_key="forest_canopy"),
        Event(id=10, number=12, title="Santuario delle Interfacce Pulite", storyline=Storyline.ENCHANTED_FOREST, image_key="forest_shrine"),
        Event(id=11, number=14, title="Sorgente delle Astrazioni Chiare", storyline=Storyline.ENCHANTED_FOREST, image_key="forest_spring"),
    ],
    Storyline.MOUNTAIN_FORTRESS: [
        Event(id=12, number=14, title="Bastione dell'Alta Disponibilità", storyline=Storyline.MOUNTAIN_FORTRESS, image_key="mountain_bastion"),
        Event(id=13, number=17, title="Cittadella delle Verifiche Formali", storyline=Storyline.MOUNTAIN_FORTRESS, image_key="mountain_citadel"),
        Event(id=14, number=13, title="Vetta dei Sistemi Resilienti", storyline=Storyline.MOUNTAIN_FORTRESS, image_key="mountain_summit"),
        Event(id=15, number=16, title="Torre del Controllo Architetturale", storyline=Storyline.MOUNTAIN_FORTRESS, image_key="mountain_tower"),
    ],
}

BOSS_EVENT = Event(
    id=99,
    number=20,
    title="Il Signore dell'Architettura",
    storyline=Storyline.MOUNTAIN_FORTRESS,
    image_key="boss_overlord",
)


def get_event_for_step(storyline: Storyline, tile_index: int, in_boss_fight: bool) -> Event:
    if in_boss_fight:
        return BOSS_EVENT
    events = STORYLINE_EVENTS[storyline]
    safe_index = min(tile_index, len(events) - 1)
    return events[safe_index]
