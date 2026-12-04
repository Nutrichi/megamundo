"""
Schrijft de missiepagina's van GTA VI: src/content/game/<taal>/<slug>.md,
`section: missions`, in zes talen.

Bron (4 december 2026): de lijst van 91 verhaalmissies van GTA Bites
(gtabites.com/missions), met de volgorde en de hoofdstukken; de opdrachten en
personages uit de lijst van Beebom (beebom.com/gta-6-missions-list-walkthrough).
De twee lijsten verschillen op een paar plaatsen in volgorde en in wat als
eigen missie telt; GTA Bites is de nummering. De opdrachten zijn eigen,
korte zinnen, niet overgenomen tekst.

Titels van missies en hoofdstukken blijven Engels: zo heten ze in de game.

Een video bij een missie: zet `video: "https://youtu.be/..."` in het Engelse
bestand (src/content/game/en/mission-<naam>.md) en draai dit script; het
zet de video in alle zes talen en houdt hem bij een volgende run vast.

Gebruik: python3 scripts/gen_missions.py
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LANGS = ['en', 'nl', 'fr', 'es', 'it', 'de']

CHAPTERS = {
    1: 'Just Like Paradise',
    2: 'Paradise Lost',
    3: 'Tits Ass Drug Money',
    4: 'Vice City, Baby',
    5: 'Top of the World, Ma',
}

# nummer: (titel, hoofdstuk, personages)
MISSIONS = [
    ('Prologue', 1, ['Lucia Caminos']),
    ('Gone Fishing', 1, ['Jason Duval']),
    ('Gear Up', 1, ['Jason Duval']),
    ('Just a Scratch', 1, ['Jason Duval']),
    ('Lab Fees', 1, ['Jason Duval', 'Brian Heder']),
    ('Unwanted Attention', 1, ['Jason Duval', 'Cal Hampton']),
    ('Pipework', 1, ['Jason Duval', 'Mandy']),
    ('Hey Arnold!', 1, ['Jason Duval', 'Brian Heder']),
    ('Island Dreams', 1, ['Jason Duval', 'Kenton Rees']),
    ('Feng Shui', 1, ['Jason Duval', 'Cal Hampton']),
    ('Coming Home', 1, ['Jason Duval', 'Lucia Caminos']),
    ('Buck Me', 1, []),
    ('Clean Up After Donnie', 1, ['Donnie']),
    ('Down to Earth', 1, ['Brian Heder']),
    ('Clear Skies', 1, ['Donnie']),
    ('Day Release', 1, ['Mattia Tauro', 'Kat Rosselli']),
    ('Swamped', 1, ['Brian Heder']),
    ('Don Gone', 1, ['Donnie']),
    ('Recalibration', 1, ['Lucia Caminos']),
    ('Tourist Trap', 1, ['Mattia Tauro']),
    ('Home Sweet Home', 1, []),
    ('Discharge Time', 1, []),
    ("What's in the Bag?", 2, []),
    ('Ambulance Chaser', 2, []),
    ('Just Moved In', 2, []),
    ("Girls' Trip", 2, []),
    ('Moses', 2, ['Moses Watkins']),
    ('Daily Driver', 2, ['Moses Watkins']),
    ('Slam Dunk', 2, []),
    ('Breakfast Run', 2, ['Jason Duval']),
    ('Coffee Break', 2, []),
    ('Afternoon Delight', 2, ['Vicki']),
    ('Checking Out', 2, []),
    ('Welcome to Vice City', 3, []),
    ("Dealer's Choice", 3, ["Dre'Quan Priest"]),
    ('Meet the Heders', 3, ['Brian Heder', 'Lori Heder']),
    ('Dubious Provenance', 3, []),
    ('Mami Knows Best', 3, ['Mia Caminos']),
    ('South Leonida Real Estate', 3, ['Mia Caminos']),
    ('Tyrone', 3, ['Tyrone Russo']),
    ('Here, Kitty Kitty', 3, ['Tyrone Russo']),
    ('Car Service', 3, ['Raul Bautista']),
    ('Top Billing', 3, ['Real Dimez']),
    ('Boobie Time', 3, ['Boobie Ike']),
    ('First Impressions', 3, ['Raul Bautista']),
    ('Caught Slipping', 3, []),
    ('Crosstown Traffic', 3, ['Raul Bautista', 'Karim']),
    ('Credit Check', 3, ['Raul Bautista']),
    ('Steal the Zorrusso for Randy', 3, ['Randy Kozlov']),
    ('Sinfrontera National Bank', 3, ['Raul Bautista']),
    ('Security Expert', 3, []),
    ('Ride or Die', 3, ["Dre'Quan Priest"]),
    ('Company Property', 3, ['Brian Heder']),
    ('The Missing Link', 3, ['Andrea']),
    ('Safe Word', 3, []),
    ('Cooties', 3, []),
    ('Bricked Up', 3, []),
    ('Hidden Charges', 3, []),
    ('The Cartel Heist', 3, ['Raul Bautista']),
    ('Ocean Beach', 4, []),
    ('Another Life', 4, []),
    ('Company Cars', 4, []),
    ('Lawyer Up', 4, ['Abe Gonzalez']),
    ('Party Hard', 4, []),
    ('Heavy Lifting', 4, []),
    ('Photo/Shoot', 4, []),
    ('Making Gainz', 4, ['Raul Bautista']),
    ('Watch It', 4, ["Dre'Quan Priest"]),
    ('Cash Injections', 4, ['Nate Bozer']),
    ('Amateur Hour', 4, []),
    ('Dirty Work', 4, ['Raina Koleva']),
    ('Too Much Baggage', 4, []),
    ('Adventures in Babysitting', 4, ['Andrés de León']),
    ('Fresh Evidence', 4, ["Dre'Quan Priest"]),
    ('Power Play', 4, ['Kordell Grant']),
    ("Child's Play", 4, ['Rafa de León Navarro']),
    ('Headliners', 4, []),
    ('Close Surveillance', 4, []),
    ('Delivery Method', 4, ['Andrea']),
    ('Team Building', 4, ['Kordell Grant']),
    ('Fully Catered', 4, []),
    ('VCIA Takedown', 4, ['Nate Bozer', 'Kordell Grant']),
    ('Sunset', 4, []),
    ('Starting from Zero', 4, []),
    ('Bird in the Hand', 5, []),
    ('Taking Liberties', 5, []),
    ('VC Baby', 5, ['Mattia Tauro']),
    ('Doggie Bag', 5, ['Vinny Capsik']),
    ('Operation Savage Glory', 5, []),
    ('Protective Custody', 5, ['Abe Gonzalez']),
    ('The End of the Road', 5, []),
]

# Opdrachten, eigen zinnen. Volgorde: en, nl, fr, es, it, de.
OBJECTIVES = {
    'Prologue': ['Lucia starts the story inside Leonida Penitentiary.', 'Lucia begint het verhaal in de Leonida Penitentiary.', "Lucia commence l'histoire à la Leonida Penitentiary.", 'Lucia empieza la historia en la Leonida Penitentiary.', 'Lucia inizia la storia nella Leonida Penitentiary.', 'Lucia beginnt die Geschichte im Leonida Penitentiary.'],
    'Lab Fees': ["Collect Brian's rent.", 'Haal de huur van Brian op.', 'Récupérer le loyer de Brian.', 'Cobrar el alquiler de Brian.', "Riscuotere l'affitto di Brian.", 'Brians Miete eintreiben.'],
    'Unwanted Attention': ['Jason runs into Cal.', 'Jason loopt Cal tegen het lijf.', 'Jason tombe sur Cal.', 'Jason se cruza con Cal.', 'Jason si imbatte in Cal.', 'Jason läuft Cal über den Weg.'],
    'Pipework': ["Collect Mandy's rent.", 'Haal de huur van Mandy op.', 'Récupérer le loyer de Mandy.', 'Cobrar el alquiler de Mandy.', "Riscuotere l'affitto di Mandy.", 'Mandys Miete eintreiben.'],
    'Hey Arnold!': ['Meet Brian.', 'Ga naar Brian.', 'Retrouver Brian.', 'Reunirse con Brian.', 'Incontrare Brian.', 'Brian treffen.'],
    'Island Dreams': ['Do a job for Kenton.', 'Doe een klus voor Kenton.', 'Faire un boulot pour Kenton.', 'Hacer un trabajo para Kenton.', 'Fare un lavoro per Kenton.', 'Einen Job für Kenton erledigen.'],
    'Feng Shui': ['Meet Cal.', 'Ga naar Cal.', 'Retrouver Cal.', 'Reunirse con Cal.', 'Incontrare Cal.', 'Cal treffen.'],
    'Coming Home': ['Jason drives to the prison to pick up Lucia on her release.', 'Jason rijdt naar de gevangenis om Lucia op te halen als ze vrijkomt.', 'Jason va chercher Lucia à la prison à sa sortie.', 'Jason conduce hasta la cárcel para recoger a Lucia cuando sale.', 'Jason va in prigione a prendere Lucia quando esce.', 'Jason fährt zum Gefängnis und holt Lucia bei ihrer Entlassung ab.'],
    'Clean Up After Donnie': ['Clean up the mess Donnie left behind.', 'Ruim de rommel op die Donnie achterliet.', 'Réparer les dégâts laissés par Donnie.', 'Limpiar el desastre que dejó Donnie.', 'Sistemare il casino lasciato da Donnie.', 'Das Chaos beseitigen, das Donnie hinterlassen hat.'],
    'Down to Earth': ['Meet Brian.', 'Ga naar Brian.', 'Retrouver Brian.', 'Reunirse con Brian.', 'Incontrare Brian.', 'Brian treffen.'],
    'Clear Skies': ['Join Donnie on a job.', 'Ga met Donnie mee op een klus.', 'Accompagner Donnie sur un boulot.', 'Acompañar a Donnie en un trabajo.', 'Accompagnare Donnie in un lavoro.', 'Donnie bei einem Job begleiten.'],
    'Day Release': ['Meet Mattia and Kat.', 'Ga naar Mattia en Kat.', 'Retrouver Mattia et Kat.', 'Reunirse con Mattia y Kat.', 'Incontrare Mattia e Kat.', 'Mattia und Kat treffen.'],
    'Swamped': ['Meet Brian.', 'Ga naar Brian.', 'Retrouver Brian.', 'Reunirse con Brian.', 'Incontrare Brian.', 'Brian treffen.'],
    'Don Gone': ["Head to Donnie's trailer.", 'Ga naar de trailer van Donnie.', 'Aller à la caravane de Donnie.', 'Ir a la caravana de Donnie.', 'Andare alla roulotte di Donnie.', 'Zu Donnies Wohnwagen fahren.'],
    'Recalibration': ['Talk to Lucia.', 'Praat met Lucia.', 'Parler à Lucia.', 'Hablar con Lucia.', 'Parlare con Lucia.', 'Mit Lucia reden.'],
    'Tourist Trap': ["Take up Mattia's offer.", 'Ga in op het aanbod van Mattia.', "Accepter l'offre de Mattia.", 'Aceptar la oferta de Mattia.', "Accettare l'offerta di Mattia.", 'Mattias Angebot annehmen.'],
    'Ambulance Chaser': ['Move the ambulance.', 'Verplaats de ambulance.', "Déplacer l'ambulance.", 'Mover la ambulancia.', "Spostare l'ambulanza.", 'Den Krankenwagen wegbringen.'],
    "Girls' Trip": ['Find painkillers.', 'Zoek pijnstillers.', 'Trouver des antidouleurs.', 'Encontrar analgésicos.', 'Trovare degli antidolorifici.', 'Schmerzmittel besorgen.'],
    'Moses': ['Bring a vehicle to Moses.', 'Breng een voertuig naar Moses.', 'Apporter un véhicule à Moses.', 'Llevar un vehículo a Moses.', 'Portare un veicolo a Moses.', 'Moses ein Fahrzeug bringen.'],
    'Daily Driver': ['Steal the Crawler for Moses.', 'Steel de Crawler voor Moses.', 'Voler le Crawler pour Moses.', 'Robar el Crawler para Moses.', 'Rubare il Crawler per Moses.', 'Den Crawler für Moses stehlen.'],
    'Breakfast Run': ['Check on Jason.', 'Ga kijken hoe het met Jason gaat.', 'Prendre des nouvelles de Jason.', 'Ver cómo está Jason.', 'Controllare come sta Jason.', 'Nach Jason sehen.'],
    'Afternoon Delight': ["Rob Vicki's boss.", 'Beroof de baas van Vicki.', 'Dévaliser le patron de Vicki.', 'Robar al jefe de Vicki.', 'Derubare il capo di Vicki.', 'Vickis Chef ausrauben.'],
    'Checking Out': ['Move to Vice City.', 'Verhuis naar Vice City.', 'Déménager à Vice City.', 'Mudarse a Vice City.', 'Trasferirsi a Vice City.', 'Nach Vice City umziehen.'],
    "Dealer's Choice": ["Go and see Dre'Quan.", "Ga naar Dre'Quan.", "Aller voir Dre'Quan.", "Ir a ver a Dre'Quan.", "Andare da Dre'Quan.", "Dre'Quan besuchen."],
    'Meet the Heders': ['Meet Brian and Lori Heder.', 'Maak kennis met Brian en Lori Heder.', 'Rencontrer Brian et Lori Heder.', 'Conocer a Brian y Lori Heder.', 'Conoscere Brian e Lori Heder.', 'Brian und Lori Heder kennenlernen.'],
    'Mami Knows Best': ['Catch up with Mia.', 'Praat bij met Mia.', 'Retrouver Mia.', 'Ponerse al día con Mia.', 'Fare due chiacchiere con Mia.', 'Mia wiedersehen.'],
    'South Leonida Real Estate': ['Meet Mia.', 'Ga naar Mia.', 'Retrouver Mia.', 'Reunirse con Mia.', 'Incontrare Mia.', 'Mia treffen.'],
    'Here, Kitty Kitty': ['Speak with Tyrone.', 'Praat met Tyrone.', 'Parler à Tyrone.', 'Hablar con Tyrone.', 'Parlare con Tyrone.', 'Mit Tyrone sprechen.'],
    'Car Service': ['Steal a car for Raul.', 'Steel een auto voor Raul.', 'Voler une voiture pour Raul.', 'Robar un coche para Raul.', "Rubare un'auto per Raul.", 'Ein Auto für Raul stehlen.'],
    'Top Billing': ['Watch the Real Dimez.', 'Ga kijken naar de Real Dimez.', 'Regarder les Real Dimez.', 'Ver a las Real Dimez.', 'Guardare le Real Dimez.', 'Die Real Dimez ansehen.'],
    'Boobie Time': ['Talk to Boobie.', 'Praat met Boobie.', 'Parler à Boobie.', 'Hablar con Boobie.', 'Parlare con Boobie.', 'Mit Boobie reden.'],
    'First Impressions': ['A first meeting with Raul.', 'Een eerste ontmoeting met Raul.', 'Une première rencontre avec Raul.', 'Un primer encuentro con Raul.', 'Un primo incontro con Raul.', 'Ein erstes Treffen mit Raul.'],
    'Crosstown Traffic': ['Meet Raul and Karim.', 'Ga naar Raul en Karim.', 'Retrouver Raul et Karim.', 'Reunirse con Raul y Karim.', 'Incontrare Raul e Karim.', 'Raul und Karim treffen.'],
    'Credit Check': ["Meet Raul's crew.", 'Maak kennis met de ploeg van Raul.', "Rencontrer l'équipe de Raul.", 'Conocer a la banda de Raul.', 'Conoscere la banda di Raul.', 'Rauls Crew kennenlernen.'],
    'Steal the Zorrusso for Randy': ['Steal a Zorrusso for Randy.', 'Steel een Zorrusso voor Randy.', 'Voler une Zorrusso pour Randy.', 'Robar un Zorrusso para Randy.', 'Rubare una Zorrusso per Randy.', 'Einen Zorrusso für Randy stehlen.'],
    'Sinfrontera National Bank': ['Scope out the bank.', 'Verken de bank.', 'Faire le repérage de la banque.', 'Reconocer el banco.', 'Fare un sopralluogo in banca.', 'Die Bank auskundschaften.'],
    'Ride or Die': ["Meet Dre'Quan.", "Ga naar Dre'Quan.", "Retrouver Dre'Quan.", "Reunirse con Dre'Quan.", "Incontrare Dre'Quan.", "Dre'Quan treffen."],
    'Company Property': ['Meet Brian.', 'Ga naar Brian.', 'Retrouver Brian.', 'Reunirse con Brian.', 'Incontrare Brian.', 'Brian treffen.'],
    'The Missing Link': ['Meet Andrea.', 'Ga naar Andrea.', 'Retrouver Andrea.', 'Reunirse con Andrea.', 'Incontrare Andrea.', 'Andrea treffen.'],
    'The Cartel Heist': ['Raul gets in touch: the cartel heist is on.', 'Raul neemt contact op: de overval op het kartel gaat door.', 'Raul reprend contact : le casse du cartel est lancé.', 'Raul da señales: el golpe al cártel está en marcha.', 'Raul si fa vivo: il colpo al cartello è in programma.', 'Raul meldet sich: der Kartell-Coup steht an.'],
    'Company Cars': ['Speak to the concierge.', 'Praat met de conciërge.', 'Parler au concierge.', 'Hablar con el conserje.', 'Parlare con il portiere.', 'Mit dem Concierge sprechen.'],
    'Lawyer Up': ['Meet Abe Gonzalez.', 'Ga naar Abe Gonzalez.', 'Retrouver Abe Gonzalez.', 'Reunirse con Abe Gonzalez.', 'Incontrare Abe Gonzalez.', 'Abe Gonzalez treffen.'],
    'Making Gainz': ["Hear Raul's plan.", 'Luister naar het plan van Raul.', 'Écouter le plan de Raul.', 'Escuchar el plan de Raul.', 'Ascoltare il piano di Raul.', 'Sich Rauls Plan anhören.'],
    'Watch It': ["Meet Dre'Quan.", "Ga naar Dre'Quan.", "Retrouver Dre'Quan.", "Reunirse con Dre'Quan.", "Incontrare Dre'Quan.", "Dre'Quan treffen."],
    'Cash Injections': ['Hang out with Nate.', 'Hang rond met Nate.', 'Passer du temps avec Nate.', 'Pasar el rato con Nate.', 'Passare del tempo con Nate.', 'Mit Nate abhängen.'],
    'Dirty Work': ['Deal with Raina.', 'Reken af met Raina.', "S'occuper de Raina.", 'Encargarse de Raina.', 'Occuparsi di Raina.', 'Sich um Raina kümmern.'],
    'Adventures in Babysitting': ['Work security for Andrés de León.', 'Doe de beveiliging voor Andrés de León.', "Assurer la sécurité d'Andrés de León.", 'Hacer de seguridad para Andrés de León.', 'Fare da scorta ad Andrés de León.', 'Den Personenschutz für Andrés de León übernehmen.'],
    'Fresh Evidence': ["Meet Dre'Quan.", "Ga naar Dre'Quan.", "Retrouver Dre'Quan.", "Reunirse con Dre'Quan.", "Incontrare Dre'Quan.", "Dre'Quan treffen."],
    'Power Play': ["Help Kordell's crew.", 'Help de ploeg van Kordell.', "Aider l'équipe de Kordell.", 'Ayudar a la banda de Kordell.', 'Aiutare la banda di Kordell.', 'Kordells Crew helfen.'],
    "Child's Play": ['Rescue Rafa.', 'Red Rafa.', 'Sauver Rafa.', 'Rescatar a Rafa.', 'Salvare Rafa.', 'Rafa retten.'],
    'Delivery Method': ['Help Andrea.', 'Help Andrea.', 'Aider Andrea.', 'Ayudar a Andrea.', 'Aiutare Andrea.', 'Andrea helfen.'],
    'Team Building': ['Meet Kordell.', 'Ga naar Kordell.', 'Retrouver Kordell.', 'Reunirse con Kordell.', 'Incontrare Kordell.', 'Kordell treffen.'],
    'VCIA Takedown': ['The heist on Vice City International Airport.', 'De overval op Vice City International Airport.', "Le braquage de l'aéroport Vice City International.", 'El golpe al aeropuerto Vice City International.', "Il colpo all'aeroporto Vice City International.", 'Der Überfall auf den Flughafen Vice City International.'],
    'Sunset': ['Stop by the front desk.', 'Ga langs bij de receptie.', "Passer à l'accueil.", 'Pasar por la recepción.', 'Passare alla reception.', 'An der Rezeption vorbeischauen.'],
    'VC Baby': ['Talk to Mattia.', 'Praat met Mattia.', 'Parler à Mattia.', 'Hablar con Mattia.', 'Parlare con Mattia.', 'Mit Mattia reden.'],
    'Doggie Bag': ['Meet Vinny.', 'Ga naar Vinny.', 'Retrouver Vinny.', 'Reunirse con Vinny.', 'Incontrare Vinny.', 'Vinny treffen.'],
    'Protective Custody': ['Meet Abe.', 'Ga naar Abe.', 'Retrouver Abe.', 'Reunirse con Abe.', 'Incontrare Abe.', 'Abe treffen.'],
    'The End of the Road': ['The final mission of the story.', 'De laatste missie van het verhaal.', "La dernière mission de l'histoire.", 'La última misión de la historia.', "L'ultima missione della storia.", 'Die letzte Mission der Geschichte.'],
}

T = {
    'en': {
        'desc': 'Mission {n} of 91 in GTA VI, from chapter {c}, {cn}.',
        'p1': '{t} is mission {n} of the 91 story missions in Grand Theft Auto VI. It belongs to chapter {c}, {cn}.',
        'goal': 'Objective: {o}',
        'jason': 'Like the rest of chapter 1 until Coming Home, you play this mission as Jason.',
        'last': '{t} is the last mission of the story.',
        'first': 'This is where the story begins.',
    },
    'nl': {
        'desc': 'Missie {n} van 91 in GTA VI, uit hoofdstuk {c}, {cn}.',
        'p1': '{t} is missie {n} van de 91 verhaalmissies in Grand Theft Auto VI. Ze hoort bij hoofdstuk {c}, {cn}.',
        'goal': 'Opdracht: {o}',
        'jason': 'Zoals de rest van hoofdstuk 1 tot Coming Home speel je deze missie als Jason.',
        'last': '{t} is de laatste missie van het verhaal.',
        'first': 'Hier begint het verhaal.',
    },
    'fr': {
        'desc': 'Mission {n} sur 91 de GTA VI, chapitre {c}, {cn}.',
        'p1': '{t} est la mission {n} sur les 91 missions principales de Grand Theft Auto VI. Elle fait partie du chapitre {c}, {cn}.',
        'goal': 'Objectif : {o}',
        'jason': "Comme le reste du chapitre 1 jusqu'à Coming Home, cette mission se joue avec Jason.",
        'last': "{t} est la dernière mission de l'histoire.",
        'first': "C'est ici que commence l'histoire.",
    },
    'es': {
        'desc': 'Misión {n} de 91 en GTA VI, del capítulo {c}, {cn}.',
        'p1': '{t} es la misión {n} de las 91 misiones de la historia de Grand Theft Auto VI. Forma parte del capítulo {c}, {cn}.',
        'goal': 'Objetivo: {o}',
        'jason': 'Como el resto del capítulo 1 hasta Coming Home, esta misión se juega con Jason.',
        'last': '{t} es la última misión de la historia.',
        'first': 'Aquí empieza la historia.',
    },
    'it': {
        'desc': 'Missione {n} di 91 in GTA VI, dal capitolo {c}, {cn}.',
        'p1': '{t} è la missione {n} delle 91 missioni della storia di Grand Theft Auto VI. Fa parte del capitolo {c}, {cn}.',
        'goal': 'Obiettivo: {o}',
        'jason': 'Come il resto del capitolo 1 fino a Coming Home, questa missione si gioca con Jason.',
        'last': "{t} è l'ultima missione della storia.",
        'first': 'Qui inizia la storia.',
    },
    'de': {
        'desc': 'Mission {n} von 91 in GTA VI, aus Kapitel {c}, {cn}.',
        'p1': '{t} ist Mission {n} der 91 Storymissionen in Grand Theft Auto VI. Sie gehört zu Kapitel {c}, {cn}.',
        'goal': 'Ziel: {o}',
        'jason': 'Wie der Rest von Kapitel 1 bis Coming Home spielst du diese Mission als Jason.',
        'last': '{t} ist die letzte Mission der Geschichte.',
        'first': 'Hier beginnt die Geschichte.',
    },
}


def slugify(title):
    s = title.lower().replace("'", '').replace('&', 'and').replace('/', '-')
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return 'mission-' + s


def q(text):
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"') + '"'


def main():
    assert len(MISSIONS) == 91, len(MISSIONS)
    for n, (title, chapter, people) in enumerate(MISSIONS, 1):
        slug = slugify(title)
        cn = CHAPTERS[chapter]
        for i, lang in enumerate(LANGS):
            t = T[lang]
            path = os.path.join(ROOT, 'src', 'content', 'game', lang, slug + '.md')
            # De video staat in het Engelse bestand en gaat naar alle talen.
            en_path = os.path.join(ROOT, 'src', 'content', 'game', 'en', slug + '.md')
            video = ''
            if os.path.exists(en_path):
                m = re.search(r'^video: "?([^"\n]+)"?$', open(en_path).read(), re.M)
                video = m.group(1) if m else ''
            body = [t['p1'].format(t=title, n=n, c=chapter, cn=cn)]
            if n == 1:
                body.append(t['first'])
            if title in OBJECTIVES:
                body.append(t['goal'].format(o=OBJECTIVES[title][i]))
            if 2 <= n <= 10:
                body.append(t['jason'])
            if n == 91:
                body.append(t['last'].format(t=title))
            front = [
                '---',
                f'title: {q(title)}',
                f'description: {q(t["desc"].format(n=n, c=chapter, cn=cn))}',
                'date: 2026-12-04',
                'section: missions',
                f'order: {n}',
                f'chapter: {chapter}',
                f'chapterName: {q(cn)}',
                'people: [' + ', '.join(q(p) for p in people) + ']',
            ]
            if video:
                front.append(f'video: {q(video)}')
            if lang != 'en':
                front.append('manual: true')
            front += ['source: "GTA Bites"', 'sourceUrl: "https://www.gtabites.com/missions"', 'draft: false', '---', '']
            with open(path, 'w') as f:
                f.write('\n'.join(front) + '\n\n'.join(body) + '\n')
    print('91 missies x 6 talen geschreven')


if __name__ == '__main__':
    main()
