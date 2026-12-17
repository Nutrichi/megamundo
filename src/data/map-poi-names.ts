/*
 * De namen van de groepen en categorieën op de kaart, in onze zes talen.
 *
 * De plaatsen zelf komen van gta6map.io (src/data/map-poi.json, geschreven
 * door scripts/update_gta6map.py), met Engelse namen. Die namen houden we
 * zoals ze zijn: het zijn bijna altijd namen uit de game. De groepen en
 * categorieën vertalen we hier, met de hand.
 *
 * Komt er bij een update een categorie bij die hier niet staat, dan toont de
 * kaart de Engelse naam van gta6map.io; `npm run map:check` meldt welke ontbreken.
 *
 * Volgorde in elke rij: en, nl, fr, es, it, de.
 */
import type { Locale } from '../i18n/ui';

type Row = [string, string, string, string, string, string];

const ORDER: Locale[] = ['en', 'nl', 'fr', 'es', 'it', 'de'];

export const groupNames: Record<string, Row> = {
  important: ['Important', 'Belangrijk', 'Important', 'Importante', 'Importante', 'Wichtig'],
  missions: ['Missions', 'Missies', 'Missions', 'Misiones', 'Missioni', 'Missionen'],
  robberies: ['Robberies', 'Overvallen', 'Braquages', 'Atracos', 'Rapine', 'Überfälle'],
  activities: ['Activities', 'Activiteiten', 'Activités', 'Actividades', 'Attività', 'Aktivitäten'],
  stunts: ['Stunts', 'Stunts', 'Cascades', 'Acrobacias', 'Acrobazie', 'Stunts'],
  collectibles: ['Collectibles', 'Verzamelobjecten', 'Objets à collectionner', 'Coleccionables', 'Collezionabili', 'Sammelobjekte'],
  cards: ['Collectible cards', 'Verzamelkaarten', 'Cartes à collectionner', 'Cartas coleccionables', 'Carte collezionabili', 'Sammelkarten'],
  vehicles: ['Vehicles', 'Voertuigen', 'Véhicules', 'Vehículos', 'Veicoli', 'Fahrzeuge'],
  weapons: ['Weapons', 'Wapens', 'Armes', 'Armas', 'Armi', 'Waffen'],
  style: ['Style', 'Stijl', 'Style', 'Estilo', 'Stile', 'Style'],
  'food-drink': ['Food & drink', 'Eten & drinken', 'Nourriture et boissons', 'Comida y bebida', 'Cibo e bevande', 'Essen & Trinken'],
  'local-places': ['Local places', 'Plaatsen', 'Lieux', 'Lugares', 'Luoghi', 'Orte'],
};

export const categoryNames: Record<string, Row> = {
  safehouse: ['Safehouses', 'Schuilplaatsen', 'Planques', 'Pisos francos', 'Rifugi', 'Unterschlüpfe'],
  'smash-n-grab': ["Smash 'n' Grab", "Smash 'n' Grab", "Smash 'n' Grab", "Smash 'n' Grab", "Smash 'n' Grab", "Smash 'n' Grab"],
  atm: ['ATMs', 'Geldautomaten', 'Distributeurs', 'Cajeros', 'Bancomat', 'Geldautomaten'],
  'payday-loan': ['Payday loans', 'Flitskredieten', 'Prêts sur salaire', 'Préstamos rápidos', 'Prestiti lampo', 'Kurzzeitkredite'],
  bank: ['Banks', 'Banken', 'Banques', 'Bancos', 'Banche', 'Banken'],
  'big-bank': ['Big banks', 'Grote banken', 'Grandes banques', 'Grandes bancos', 'Grandi banche', 'Großbanken'],
  'gang-operation': ['Illegal operations', 'Illegale operaties', 'Opérations illégales', 'Operaciones ilegales', 'Attività illegali', 'Illegale Geschäfte'],
  'kitty-litter-lab': ['Kitty Litter labs', 'Labs van Kitty Litter', 'Labos Kitty Litter', 'Laboratorios Kitty Litter', 'Laboratori Kitty Litter', 'Kitty-Litter-Labore'],
  airport: ['Airports & airfields', 'Luchthavens & vliegvelden', 'Aéroports et aérodromes', 'Aeropuertos y aeródromos', 'Aeroporti e aviosuperfici', 'Flughäfen & Flugplätze'],
  garage: ['Garages', 'Garages', 'Garages', 'Garajes', 'Garage', 'Garagen'],
  fence: ['Fences', 'Helers', 'Receleurs', 'Peristas', 'Ricettatori', 'Hehler'],
  safe: ['Safes', 'Kluizen', 'Coffres-forts', 'Cajas fuertes', 'Casseforti', 'Tresore'],
  'vehicle-request-randy': ["Randy's wish list", 'Verlanglijst van Randy', 'Liste de souhaits de Randy', 'Lista de deseos de Randy', 'Lista dei desideri di Randy', 'Randys Wunschliste'],
  'vehicle-request-moses': ['Vehicles for Moses', 'Voertuigen voor Moses', 'Véhicules pour Moses', 'Vehículos para Moses', 'Veicoli per Moses', 'Fahrzeuge für Moses'],
  'card-nine1nine': ['NINE1NINE', 'NINE1NINE', 'NINE1NINE', 'NINE1NINE', 'NINE1NINE', 'NINE1NINE'],
  'card-jack-of-hearts': ['Jack of Hearts', 'Jack of Hearts', 'Jack of Hearts', 'Jack of Hearts', 'Jack of Hearts', 'Jack of Hearts'],
  'card-delights': ['Delights', 'Delights', 'Delights', 'Delights', 'Delights', 'Delights'],
  'card-vice-city-flamingos': ['Vice City Flamingos', 'Vice City Flamingos', 'Vice City Flamingos', 'Vice City Flamingos', 'Vice City Flamingos', 'Vice City Flamingos'],
  'card-vice-city-narcos': ['Vice City Narcos', 'Vice City Narcos', 'Vice City Narcos', 'Vice City Narcos', 'Vice City Narcos', 'Vice City Narcos'],
  'card-vice-city-manatees': ['Vice City Manatees', 'Vice City Manatees', 'Vice City Manatees', 'Vice City Manatees', 'Vice City Manatees', 'Vice City Manatees'],
  'card-vice-city-club-de-futbol': ['Vice City Club de Fútbol', 'Vice City Club de Fútbol', 'Vice City Club de Fútbol', 'Vice City Club de Fútbol', 'Vice City Club de Fútbol', 'Vice City Club de Fútbol'],
  'card-liberty-city-swingers': ['Liberty City Swingers', 'Liberty City Swingers', 'Liberty City Swingers', 'Liberty City Swingers', 'Liberty City Swingers', 'Liberty City Swingers'],
  'card-liberty-city-penetrators': ['Liberty City Penetrators', 'Liberty City Penetrators', 'Liberty City Penetrators', 'Liberty City Penetrators', 'Liberty City Penetrators', 'Liberty City Penetrators'],
  'card-liberty-city-wrath': ['Liberty City Wrath', 'Liberty City Wrath', 'Liberty City Wrath', 'Liberty City Wrath', 'Liberty City Wrath', 'Liberty City Wrath'],
  'card-los-santos-corkers': ['Los Santos Corkers', 'Los Santos Corkers', 'Los Santos Corkers', 'Los Santos Corkers', 'Los Santos Corkers', 'Los Santos Corkers'],
  'card-los-santos-panic': ['Los Santos Panic', 'Los Santos Panic', 'Los Santos Panic', 'Los Santos Panic', 'Los Santos Panic', 'Los Santos Panic'],
  'card-los-santos-pounders': ['Los Santos Pounders', 'Los Santos Pounders', 'Los Santos Pounders', 'Los Santos Pounders', 'Los Santos Pounders', 'Los Santos Pounders'],
  'card-backyard-wrestling': ['Backyard Wrestling', 'Backyard Wrestling', 'Backyard Wrestling', 'Backyard Wrestling', 'Backyard Wrestling', 'Backyard Wrestling'],
  'card-americas-next-top-hooker': ["America's Next Top Hooker", "America's Next Top Hooker", "America's Next Top Hooker", "America's Next Top Hooker", "America's Next Top Hooker", "America's Next Top Hooker"],
  'card-legends-of-ratface': ['The Legends of Ratface', 'The Legends of Ratface', 'The Legends of Ratface', 'The Legends of Ratface', 'The Legends of Ratface', 'The Legends of Ratface'],
  'card-right-wing': ["Right Wing: America's Hero", "Right Wing: America's Hero", "Right Wing: America's Hero", "Right Wing: America's Hero", "Right Wing: America's Hero", "Right Wing: America's Hero"],
  'card-ed-comics': ['ED Comics Universe', 'ED Comics Universe', 'ED Comics Universe', 'ED Comics Universe', 'ED Comics Universe', 'ED Comics Universe'],
  'waink-landmark': ['WAiNK landmarks', 'WAiNK: bezienswaardigheden', 'WAiNK : monuments', 'WAiNK: lugares emblemáticos', 'WAiNK: luoghi simbolo', 'WAiNK: Wahrzeichen'],
  'waink-sculpture': ['WAiNK sculptures', 'WAiNK: beelden', 'WAiNK : sculptures', 'WAiNK: esculturas', 'WAiNK: sculture', 'WAiNK: Skulpturen'],
  'waink-curiosity': ['WAiNK curiosities', 'WAiNK: curiosa', 'WAiNK : curiosités', 'WAiNK: curiosidades', 'WAiNK: curiosità', 'WAiNK: Kuriositäten'],
  'peewee-billboard': ['Peewees billboards', 'Reclameborden van Peewees', 'Panneaux Peewees', 'Vallas de Peewees', 'Cartelloni Peewees', 'Peewees-Plakatwände'],
  'noflusher-tag': ['No Flusher tags', 'Tags van No Flusher', 'Tags No Flusher', 'Grafitis de No Flusher', 'Tag di No Flusher', 'No-Flusher-Tags'],
  'book-swap': ['Book swaps', 'Ruilboekenkastjes', "Boîtes à livres", 'Intercambio de libros', 'Scambio libri', 'Bücherschränke'],
  magazine: ['Magazines', 'Tijdschriften', 'Magazines', 'Revistas', 'Riviste', 'Magazine'],
  'style-magazine': ['Style magazines', 'Stijlmagazines', 'Magazines de mode', 'Revistas de estilo', 'Riviste di stile', 'Stilmagazine'],
  playlist: ['Unique playlists', 'Unieke afspeellijsten', 'Playlists uniques', 'Listas únicas', 'Playlist uniche', 'Einzigartige Playlists'],
  mural: ['Murals', 'Muurschilderingen', 'Fresques murales', 'Murales', 'Murales', 'Wandbilder'],
  meteorite: ['Meteorites', 'Meteorieten', 'Météorites', 'Meteoritos', 'Meteoriti', 'Meteoriten'],
  'cocaine-flamingo': ['Cocaine flamingos', 'Cocaïneflamingo’s', 'Flamants à cocaïne', 'Flamencos de cocaína', 'Fenicotteri di cocaina', 'Kokain-Flamingos'],
  'ahol-street-art': ['Ahol street art', 'Street art van Ahol', "Street art d'Ahol", 'Arte urbano de Ahol', 'Street art di Ahol', 'Street-Art von Ahol'],
  'easter-egg': ['Easter eggs', 'Easter eggs', 'Easter eggs', 'Easter eggs', 'Easter egg', 'Easter Eggs'],
  'gold-doubloon': ['Gold doubloons', 'Gouden dubloenen', 'Doublons d’or', 'Doblones de oro', 'Dobloni d’oro', 'Golddublonen'],
  'scoop-container': ['Scoop containers', 'Containers van Scoop', 'Conteneurs Scoop', 'Contenedores Scoop', 'Container Scoop', 'Scoop-Container'],
  'yellow-loot-box': ['Yellow loot boxes','Gele buitkisten', 'Caisses de butin jaunes', 'Cajas de botín amarillas', 'Casse bottino gialle', 'Gelbe Beutekisten'],
  'kenton-treasure': ["Kenton's treasures", 'Schatten van Kenton', 'Trésors de Kenton', 'Tesoros de Kenton', 'Tesori di Kenton', 'Kentons Schätze'],
  'underwater-discovery': ['Underwater discoveries', 'Vondsten onder water', 'Découvertes sous-marines', 'Hallazgos submarinos', 'Scoperte subacquee', 'Unterwasserfunde'],
  'luxury-watch': ['Luxury watches', 'Luxehorloges', 'Montres de luxe', 'Relojes de lujo', 'Orologi di lusso', 'Luxusuhren'],
  'wyman-car': ['Cars for Wyman', 'Auto’s voor Wyman', 'Voitures pour Wyman', 'Coches para Wyman', 'Auto per Wyman', 'Autos für Wyman'],
  'rare-animal': ['Rare animals', 'Zeldzame dieren', 'Animaux rares', 'Animales raros', 'Animali rari', 'Seltene Tiere'],
  'unique-animal': ['Unique animals', 'Unieke dieren', 'Animaux uniques', 'Animales únicos', 'Animali unici', 'Einzigartige Tiere'],
  'other-animal': ['Other animals', 'Andere dieren', 'Autres animaux', 'Otros animales', 'Altri animali', 'Andere Tiere'],
  'random-event': ['Random events', 'Willekeurige gebeurtenissen', 'Événements aléatoires', 'Eventos aleatorios', 'Eventi casuali', 'Zufallsereignisse'],
  fishing: ['Fishing spots', 'Visplekken', 'Coins de pêche', 'Puntos de pesca', 'Punti di pesca', 'Angelplätze'],
  golf: ['Golf', 'Golf', 'Golf', 'Golf', 'Golf', 'Golf'],
  basketball: ['Basketball hoops', 'Basketbalringen', 'Paniers de basket', 'Canastas de baloncesto', 'Canestri da basket', 'Basketballkörbe'],
  pool: ['Pool tables', 'Pooltafels', 'Tables de billard', 'Mesas de billar', 'Tavoli da biliardo', 'Billardtische'],
  race: ['Races', 'Races', 'Courses', 'Carreras', 'Gare', 'Rennen'],
  'shooting-range': ['Shooting ranges', 'Schietbanen', 'Stands de tir', 'Campos de tiro', 'Poligoni di tiro', 'Schießstände'],
  arcade: ['Arcade machines', 'Arcadekasten', "Bornes d'arcade", 'Máquinas recreativas', 'Cabinati arcade', 'Spielautomaten'],
  'stunt-jump': ['Stunt jumps', 'Stuntsprongen', 'Cascades', 'Saltos acrobáticos', 'Salti acrobatici', 'Stuntsprünge'],
  'under-the-bridge': ['Under the bridges', 'Onder de bruggen', 'Sous les ponts', 'Bajo los puentes', 'Sotto i ponti', 'Unter den Brücken'],
  'knife-flight': ['Knife flights', 'Mesvluchten', 'Vols en lame de couteau', 'Vuelos de cuchillo', 'Voli a coltello', 'Messerflüge'],
  'base-jump': ['BASE jumps', 'BASE-sprongen', 'Sauts en BASE', 'Saltos BASE', 'Lanci BASE', 'BASE-Sprünge'],
  'drone-race': ['Drone races', 'Droneraces', 'Courses de drones', 'Carreras de drones', 'Gare di droni', 'Drohnenrennen'],
  gym: ['Gyms', 'Sportscholen', 'Salles de sport', 'Gimnasios', 'Palestre', 'Fitnessstudios'],
  nightclub: ['Clubs', 'Clubs', 'Clubs', 'Discotecas', 'Locali notturni', 'Clubs'],
  meditation: ['Meditation spots', 'Meditatieplekken', 'Coins de méditation', 'Puntos de meditación', 'Punti di meditazione', 'Meditationsorte'],
  'standout-vehicle': ['Standout vehicles', 'Opvallende voertuigen', 'Véhicules remarquables', 'Vehículos destacados', 'Veicoli speciali', 'Besondere Fahrzeuge'],
  'vehicle-mod-shop': ['Mod shops', 'Tuningzaken', 'Ateliers de tuning', 'Talleres de tuning', 'Officine di tuning', 'Tuning-Werkstätten'],
  'pay-n-spray': ["Pay 'n' Spray", "Pay 'n' Spray", "Pay 'n' Spray", "Pay 'n' Spray", "Pay 'n' Spray", "Pay 'n' Spray"],
  'gas-station': ['Gas stations', 'Tankstations', 'Stations-service', 'Gasolineras', 'Distributori', 'Tankstellen'],
  'car-wash': ['Car washes', 'Autowasstraten', 'Stations de lavage', 'Lavaderos', 'Autolavaggi', 'Waschanlagen'],
  'ev-charger': ['EV chargers', 'Laadpalen', 'Bornes de recharge', 'Cargadores eléctricos', 'Colonnine di ricarica', 'Ladesäulen'],
  'bus-stop': ['Bus stops', 'Bushaltes', "Arrêts de bus", 'Paradas de autobús', 'Fermate del bus', 'Bushaltestellen'],
  'train-station': ['Train stations', 'Treinstations', 'Gares', 'Estaciones de tren', 'Stazioni ferroviarie', 'Bahnhöfe'],
  'ferry-terminal': ['Ferry terminals', 'Veerterminals', 'Terminaux de ferry', 'Terminales de ferry', 'Terminal dei traghetti', 'Fährterminals'],
  'public-transport': ['Public transport', 'Openbaar vervoer', 'Transports en commun', 'Transporte público', 'Trasporto pubblico', 'Öffentlicher Verkehr'],
  helipad: ['Helipads', 'Helikopterplatformen', 'Héliports', 'Helipuertos', 'Eliporti', 'Hubschrauberlandeplätze'],
  'vehicle-rental': ['Vehicle rentals', 'Voertuigverhuur', 'Location de véhicules', 'Alquiler de vehículos', 'Noleggio veicoli', 'Fahrzeugverleih'],
  'unique-weapon': ['Unique weapons', 'Unieke wapens', 'Armes uniques', 'Armas únicas', 'Armi uniche', 'Einzigartige Waffen'],
  'ammu-nation-standard': ['Ammu-Nation', 'Ammu-Nation', 'Ammu-Nation', 'Ammu-Nation', 'Ammu-Nation', 'Ammu-Nation'],
  'ammu-nation-high-end': ['Ammu-Nation high-end', 'Ammu-Nation luxe', 'Ammu-Nation haut de gamme', 'Ammu-Nation de lujo', 'Ammu-Nation di lusso', 'Ammu-Nation Premium'],
  'ammu-nation-hunting': ['Ammu-Nation hunting', 'Ammu-Nation jacht', 'Ammu-Nation chasse', 'Ammu-Nation caza', 'Ammu-Nation caccia', 'Ammu-Nation Jagd'],
  'ammu-nation-pawn': ['Ammu-Nation pawn', 'Ammu-Nation pandjeshuis', 'Ammu-Nation prêteur sur gages', 'Ammu-Nation empeño', 'Ammu-Nation banco dei pegni', 'Ammu-Nation Pfandhaus'],
  'casual-street': ['Casual & street wear', 'Casual en streetwear', 'Décontracté et streetwear', 'Ropa casual y urbana', 'Casual e streetwear', 'Freizeit & Streetwear'],
  sportswear: ['Sportswear', 'Sportkleding', 'Vêtements de sport', 'Ropa deportiva', 'Abbigliamento sportivo', 'Sportbekleidung'],
  formal: ['Formal wear', 'Nette kleding', 'Tenues habillées', 'Ropa formal', 'Abbigliamento elegante', 'Festliche Kleidung'],
  'souvenir-swimwear': ['Souvenirs & swimwear', 'Souvenirs en badkleding', 'Souvenirs et maillots', 'Recuerdos y bañadores', 'Souvenir e costumi', 'Souvenirs & Bademode'],
  thrift: ['Thrift stores', 'Kringwinkels', 'Friperies', 'Tiendas de segunda mano', 'Negozi dell’usato', 'Secondhandläden'],
  footwear: ['Footwear', 'Schoenen', 'Chaussures', 'Calzado', 'Calzature', 'Schuhe'],
  haircut: ['Hair & beauty', 'Kapper en schoonheid', 'Coiffure et beauté', 'Peluquería y belleza', 'Parrucchiere e bellezza', 'Friseur & Beauty'],
  tattoo: ['Tattoos', 'Tattoos', 'Tatouages', 'Tatuajes', 'Tatuaggi', 'Tattoos'],
  electronics: ['Electronics', 'Elektronica', 'Électronique', 'Electrónica', 'Elettronica', 'Elektronik'],
  'convenience-store': ['Convenience stores', 'Buurtwinkels', 'Supérettes', 'Tiendas de conveniencia', 'Minimarket', 'Gemischtwarenläden'],
  'food-and-drink': ['Fast food', 'Fastfood', 'Fast-food', 'Comida rápida', 'Fast food', 'Fast Food'],
  'cafe-takeout': ['Cafés & takeout', 'Cafés en afhaal', 'Cafés et vente à emporter', 'Cafeterías y comida para llevar', 'Caffè e asporto', 'Cafés & Imbisse'],
  'liquor-store': ['Liquor stores', 'Drankwinkels', 'Magasins d’alcool', 'Licorerías', 'Negozi di liquori', 'Spirituosenläden'],
  bar: ['Bars', 'Bars', 'Bars', 'Bares', 'Bar', 'Bars'],
  'street-food': ['Street food', 'Streetfood', 'Street food', 'Comida callejera', 'Cibo di strada', 'Streetfood'],
  'city-town': ['Cities & towns', 'Steden en dorpen', 'Villes et villages', 'Ciudades y pueblos', 'Città e paesi', 'Städte & Orte'],
  landmark: ['Landmarks', 'Bezienswaardigheden', 'Monuments', 'Lugares emblemáticos', 'Luoghi simbolo', 'Wahrzeichen'],
};

export function nameIn(table: Record<string, Row>, id: string, locale: Locale, fallback: string) {
  const row = table[id];
  return row ? row[ORDER.indexOf(locale)] : fallback;
}
