"""
Schrijft de pagina's van de bijpersonages van GTA VI (sinds 4 december 2026,
Nutri: "even less important people should be on there").

Bronnen: de lijst van personages op GTA Bites (wie iemand is) en de credits
van Rockstar zoals VGC ze overnam (wie hen speelt). Per personage: één zin
over wie het is, in zes talen met de hand, plus wie het speelt en in welke
missies (uit gen_missions.py) het voorkomt. Niets verzonnen: wie geen rol heeft
in de bron, staat er niet in. Pagina's met een eigen hand (jason-duval enz.)
raakt dit script niet aan.

    python3 scripts/gen_characters.py
"""
import ast
import os

ROOT = os.path.join(os.path.dirname(__file__), '..')
LANGS = ['en', 'nl', 'fr', 'es', 'it', 'de']

# (slug, naam, acteur of None, {taal: rol})
C = [
 ('donnie', 'Donnie', 'Brad Carter', {
  'en': "Brian Heder's pilot, who flies the drug drops into the Leonida Keys.",
  'nl': "De piloot van Brian Heder, die de drugsdroppings boven de Leonida Keys vliegt.",
  'fr': "Le pilote de Brian Heder, qui assure les largages de drogue sur les Leonida Keys.",
  'es': "El piloto de Brian Heder, que hace los lanzamientos de droga sobre los Leonida Keys.",
  'it': "Il pilota di Brian Heder, che vola i lanci di droga sulle Leonida Keys.",
  'de': "Der Pilot von Brian Heder, der die Drogenabwürfe über den Leonida Keys fliegt."}),
 ('lori-heder', 'Lori Heder', 'Orlagh Cassidy', {
  'en': "Brian Heder's third wife, who runs the boat yard in the Keys together with him.",
  'nl': "De derde vrouw van Brian Heder, die samen met hem de bootwerf in de Keys runt.",
  'fr': "La troisième femme de Brian Heder, qui tient avec lui le chantier naval des Keys.",
  'es': "La tercera esposa de Brian Heder, que lleva con él el astillero de los Keys.",
  'it': "La terza moglie di Brian Heder, che gestisce con lui il cantiere nelle Keys.",
  'de': "Die dritte Frau von Brian Heder, die mit ihm die Bootswerft in den Keys führt."}),
 ('mia-caminos', 'Mia Caminos', 'Roselyn Sanchez', {
  'en': "Lucia's mother, who has just started her own real estate business.",
  'nl': "De moeder van Lucia, die net haar eigen vastgoedzaak is begonnen.",
  'fr': "La mère de Lucia, qui vient de lancer sa propre agence immobilière.",
  'es': "La madre de Lucia, que acaba de abrir su propio negocio inmobiliario.",
  'it': "La madre di Lucia, che ha appena avviato la sua agenzia immobiliare.",
  'de': "Lucias Mutter, die gerade ihr eigenes Immobiliengeschäft gegründet hat."}),
 ('kat-rosselli', 'Kat Rosselli', 'Edwina Rai', {
  'en': "Katerina Rosselli, a friend Lucia made in prison, released around the same time as her.",
  'nl': "Katerina Rosselli, een vriendin van Lucia uit de gevangenis, rond dezelfde tijd vrijgelaten.",
  'fr': "Katerina Rosselli, une amie de Lucia rencontrée en prison et libérée à peu près en même temps.",
  'es': "Katerina Rosselli, una amiga de Lucia de la cárcel, liberada más o menos a la vez que ella.",
  'it': "Katerina Rosselli, un'amica di Lucia conosciuta in carcere, uscita più o meno insieme a lei.",
  'de': "Katerina Rosselli, eine Freundin Lucias aus dem Gefängnis, etwa zur selben Zeit entlassen."}),
 ('mattia-tauro', 'Mattia Tauro', 'Massi Pregoni', {
  'en': "Kat's wealthy Italian boyfriend, who throws a party on his yacht.",
  'nl': "Het rijke Italiaanse vriendje van Kat, dat een feest geeft op zijn jacht.",
  'fr': "Le riche petit ami italien de Kat, qui organise une fête sur son yacht.",
  'es': "El rico novio italiano de Kat, que da una fiesta en su yate.",
  'it': "Il ricco fidanzato italiano di Kat, che dà una festa sul suo yacht.",
  'de': "Kats reicher italienischer Freund, der auf seiner Jacht eine Party feiert."}),
 ('kenton-rees', 'Kenton Rees', 'Machel Montano', {
  'en': "Runs treasure dives around the Leonida Keys.",
  'nl': "Organiseert schatduiken rond de Leonida Keys.",
  'fr': "Organise des plongées au trésor autour des Leonida Keys.",
  'es': "Organiza inmersiones en busca de tesoros por los Leonida Keys.",
  'it': "Organizza immersioni a caccia di tesori intorno alle Leonida Keys.",
  'de': "Veranstaltet Schatztauchgänge rund um die Leonida Keys."}),
 ('mandy', 'Mandy', 'Lexie Shoaibi', {
  'en': "Brian's tenant in the Keys, with a clogged kitchen sink and a crush on Jason.",
  'nl': "Een huurster van Brian in de Keys, met een verstopte gootsteen en een oogje op Jason.",
  'fr': "Une locataire de Brian dans les Keys, avec un évier bouché et un faible pour Jason.",
  'es': "Inquilina de Brian en los Keys, con el fregadero atascado y un flechazo por Jason.",
  'it': "Un'inquilina di Brian nelle Keys, con il lavello intasato e una cotta per Jason.",
  'de': "Brians Mieterin in den Keys, mit verstopfter Spüle und einem Faible für Jason."}),
 ('vicki', 'Vicki', 'Taryn Manning', {
  'en': "Lucia's motel neighbour in Port Gellhorn, who works at the Delights strip club.",
  'nl': "De motelbuurvrouw van Lucia in Port Gellhorn, die in stripclub Delights werkt.",
  'fr': "La voisine de motel de Lucia à Port Gellhorn, qui travaille au club de strip-tease Delights.",
  'es': "La vecina de motel de Lucia en Port Gellhorn, que trabaja en el club de striptease Delights.",
  'it': "La vicina di motel di Lucia a Port Gellhorn, che lavora allo strip club Delights.",
  'de': "Lucias Motelnachbarin in Port Gellhorn, die im Stripclub Delights arbeitet."}),
 ('dunk', 'Dunk', 'Brad Fleischer', {
  'en': "A dealer and fence in Port Gellhorn and a friend of Vicki.",
  'nl': "Een dealer en heler in Port Gellhorn, en een vriend van Vicki.",
  'fr': "Un dealer et receleur de Port Gellhorn, ami de Vicki.",
  'es': "Un camello y perista de Port Gellhorn, amigo de Vicki.",
  'it': "Uno spacciatore e ricettatore di Port Gellhorn, amico di Vicki.",
  'de': "Ein Dealer und Hehler in Port Gellhorn und ein Freund von Vicki."}),
 ('frankie-delight', 'Frankie Delight', None, {
  'en': "Owner of the Delights strip club in Port Gellhorn.",
  'nl': "Eigenaar van stripclub Delights in Port Gellhorn.",
  'fr': "Propriétaire du club de strip-tease Delights à Port Gellhorn.",
  'es': "Dueño del club de striptease Delights en Port Gellhorn.",
  'it': "Proprietario dello strip club Delights a Port Gellhorn.",
  'de': "Besitzer des Stripclubs Delights in Port Gellhorn."}),
 ('doctor-bill', 'Doctor Bill', None, {
  'en': "The doctor Lucia visits in Port Gellhorn for painkillers.",
  'nl': "De dokter bij wie Lucia in Port Gellhorn pijnstillers haalt.",
  'fr': "Le médecin chez qui Lucia va chercher des antidouleurs à Port Gellhorn.",
  'es': "El médico al que Lucia acude en Port Gellhorn por analgésicos.",
  'it': "Il medico da cui Lucia va a Port Gellhorn per gli antidolorifici.",
  'de': "Der Arzt, bei dem Lucia sich in Port Gellhorn Schmerzmittel holt."}),
 ('stefanie', 'Stefanie', None, {
  'en': "Lucia's counsellor in prison, named in the very first trailer.",
  'nl': "De begeleidster van Lucia in de gevangenis, met naam genoemd in de allereerste trailer.",
  'fr': "La conseillère de Lucia en prison, citée dès la toute première bande-annonce.",
  'es': "La consejera de Lucia en la cárcel, nombrada ya en el primer tráiler.",
  'it': "La consulente di Lucia in carcere, nominata già nel primo trailer.",
  'de': "Lucias Betreuerin im Gefängnis, schon im allerersten Trailer namentlich erwähnt."}),
 ('shayna', 'Shayna', None, {
  'en': "An old friend of Lucia from her time in prison.",
  'nl': "Een oude vriendin van Lucia uit haar tijd in de gevangenis.",
  'fr': "Une vieille amie de Lucia, de l'époque de la prison.",
  'es': "Una vieja amiga de Lucia de su época en la cárcel.",
  'it': "Una vecchia amica di Lucia dei tempi del carcere.",
  'de': "Eine alte Freundin Lucias aus ihrer Zeit im Gefängnis."}),
 ('arnold', 'Arnold', None, {
  'en': "Brian Heder's broker of many years in the Keys.",
  'nl': "Al jaren de tussenpersoon van Brian Heder in de Keys.",
  'fr': "Le courtier de longue date de Brian Heder dans les Keys.",
  'es': "El intermediario de toda la vida de Brian Heder en los Keys.",
  'it': "Da anni l'intermediario di Brian Heder nelle Keys.",
  'de': "Seit Jahren der Mittelsmann von Brian Heder in den Keys."}),
 ('joey', 'Joey', None, {
  'en': "Runs Coastal Auto Care in Key Lento and fixes up Jason's car.",
  'nl': "Runt Coastal Auto Care in Key Lento en lapt de auto van Jason op.",
  'fr': "Tient Coastal Auto Care à Key Lento et retape la voiture de Jason.",
  'es': "Lleva Coastal Auto Care en Key Lento y arregla el coche de Jason.",
  'it': "Gestisce Coastal Auto Care a Key Lento e rimette in sesto l'auto di Jason.",
  'de': "Führt Coastal Auto Care in Key Lento und richtet Jasons Wagen her."}),
 ('shirley', 'Shirley', None, {
  'en': "Jason's neighbour in Key Lento, who needs a bottle of rum for her Mai Tai.",
  'nl': "De buurvrouw van Jason in Key Lento, die een fles rum nodig heeft voor haar Mai Tai.",
  'fr': "La voisine de Jason à Key Lento, à qui il manque une bouteille de rhum pour son Mai Tai.",
  'es': "La vecina de Jason en Key Lento, que necesita una botella de ron para su Mai Tai.",
  'it': "La vicina di Jason a Key Lento, che ha bisogno di una bottiglia di rum per il suo Mai Tai.",
  'de': "Jasons Nachbarin in Key Lento, die eine Flasche Rum für ihren Mai Tai braucht."}),
 ('kirk', 'Kirk', None, {
  'en': "Has spent years hunting the Skunk Ape in the swamps of the Keys.",
  'nl': "Jaagt al jaren op de Skunk Ape in de moerassen van de Keys.",
  'fr': "Traque depuis des années le Skunk Ape dans les marais des Keys.",
  'es': "Lleva años cazando al Skunk Ape en los pantanos de los Keys.",
  'it': "Da anni dà la caccia allo Skunk Ape nelle paludi delle Keys.",
  'de': "Jagt seit Jahren den Skunk Ape in den Sümpfen der Keys."}),
 ('pilot-pete', 'Pilot Pete', 'Carl Palmer', {
  'en': "Flies deliveries out of airfields all over Leonida.",
  'nl': "Vliegt leveringen vanaf vliegveldjes overal in Leonida.",
  'fr': "Assure des livraisons depuis des aérodromes partout en Leonida.",
  'es': "Hace entregas en avión desde aeródromos de todo Leonida.",
  'it': "Fa consegne in aereo da piste di atterraggio in tutta Leonida.",
  'de': "Fliegt Lieferungen von Flugplätzen in ganz Leonida aus."}),
 ('aldo-mendez', 'Captain Aldo Méndez', 'Chris McKinney', {
  'en': "A Vice City police officer who leads a special task force.",
  'nl': "Een politieman uit Vice City die een speciale eenheid leidt.",
  'fr': "Un policier de Vice City à la tête d'une unité spéciale.",
  'es': "Un policía de Vice City al mando de una unidad especial.",
  'it': "Un poliziotto di Vice City a capo di una task force speciale.",
  'de': "Ein Polizist aus Vice City, der eine Sondereinheit leitet."}),
 ('raymond', 'Raymond', 'Jaime Lincoln Smith', {
  'en': "A member of the San4San gang who runs a drug lab in a Vice City apartment block.",
  'nl': "Lid van de bende San4San, met een drugslabo in een flatgebouw in Vice City.",
  'fr': "Membre du gang San4San qui fait tourner un labo de drogue dans un immeuble de Vice City.",
  'es': "Miembro de la banda San4San que dirige un laboratorio de droga en un bloque de pisos de Vice City.",
  'it': "Membro della gang San4San che gestisce un laboratorio di droga in un condominio di Vice City.",
  'de': "Mitglied der Gang San4San, das in einem Wohnblock in Vice City ein Drogenlabor betreibt."}),
 ('ernesto', 'Ernesto', None, {
  'en': "Runs the drug lab at Venture Apartments together with Raymond.",
  'nl': "Runt samen met Raymond het drugslabo in Venture Apartments.",
  'fr': "Fait tourner avec Raymond le labo de drogue de Venture Apartments.",
  'es': "Lleva con Raymond el laboratorio de droga de Venture Apartments.",
  'it': "Gestisce con Raymond il laboratorio di droga di Venture Apartments.",
  'de': "Betreibt mit Raymond das Drogenlabor in den Venture Apartments."}),
 ('karim', 'Karim', 'Rafi Silver', {
  'en': "Takes care of the gear and the tech for Raul Bautista's crew.",
  'nl': "Zorgt voor de uitrusting en de techniek van de bende van Raul Bautista.",
  'fr': "S'occupe du matériel et de la technique pour l'équipe de Raul Bautista.",
  'es': "Se encarga del equipo y la tecnología de la banda de Raul Bautista.",
  'it': "Si occupa di attrezzatura e tecnologia per la banda di Raul Bautista.",
  'de': "Kümmert sich um Ausrüstung und Technik für die Crew von Raul Bautista."}),
 ('felipe', 'Felipe', 'Alfredo Diaz', {
  'en': "A member of Raul Bautista's crew.",
  'nl': "Lid van de bende van Raul Bautista.",
  'fr': "Membre de l'équipe de Raul Bautista.",
  'es': "Miembro de la banda de Raul Bautista.",
  'it': "Membro della banda di Raul Bautista.",
  'de': "Mitglied der Crew von Raul Bautista."}),
 ('nicole-park', 'Nicole Park', 'Sierra Katow', {
  'en': "A security specialist Raul Bautista wants on his crew for the Sinfrontera National Bank job.",
  'nl': "Een beveiligingsspecialist die Raul Bautista in zijn bende wil voor de klus bij Sinfrontera National Bank.",
  'fr': "Une spécialiste de la sécurité que Raul Bautista veut dans son équipe pour le coup de la Sinfrontera National Bank.",
  'es': "Una experta en seguridad que Raul Bautista quiere en su banda para el golpe al Sinfrontera National Bank.",
  'it': "Un'esperta di sicurezza che Raul Bautista vuole nella sua banda per il colpo alla Sinfrontera National Bank.",
  'de': "Eine Sicherheitsexpertin, die Raul Bautista für den Coup bei der Sinfrontera National Bank in seiner Crew will."}),
 ('kordell-grant', 'Kordell Grant', 'Michael Jai White', {
  'en': "A bodybuilder who runs a crew out of the Ajax Gym in Washington Beach.",
  'nl': "Een bodybuilder met een eigen bende, vanuit de Ajax Gym in Washington Beach.",
  'fr': "Un culturiste qui dirige une équipe depuis l'Ajax Gym de Washington Beach.",
  'es': "Un culturista que dirige una banda desde el Ajax Gym de Washington Beach.",
  'it': "Un culturista che guida una banda dall'Ajax Gym di Washington Beach.",
  'de': "Ein Bodybuilder, der vom Ajax Gym in Washington Beach aus eine Crew führt."}),
 ('cisco-delgado', 'Cisco Delgado', "Mario D'Leon", {
  'en': "Francisco Delgado, a bodybuilder in Kordell Grant's crew.",
  'nl': "Francisco Delgado, een bodybuilder uit de bende van Kordell Grant.",
  'fr': "Francisco Delgado, un culturiste de l'équipe de Kordell Grant.",
  'es': "Francisco Delgado, un culturista de la banda de Kordell Grant.",
  'it': "Francisco Delgado, un culturista della banda di Kordell Grant.",
  'de': "Francisco Delgado, ein Bodybuilder aus der Crew von Kordell Grant."}),
 ('nate-bozer', 'Nate Bozer', 'Brendan Sagalow', {
  'en': "Another member of Kordell Grant's crew at the Ajax Gym.",
  'nl': "Nog een lid van de bende van Kordell Grant in de Ajax Gym.",
  'fr': "Un autre membre de l'équipe de Kordell Grant à l'Ajax Gym.",
  'es': "Otro miembro de la banda de Kordell Grant en el Ajax Gym.",
  'it': "Un altro membro della banda di Kordell Grant all'Ajax Gym.",
  'de': "Ein weiteres Mitglied der Crew von Kordell Grant im Ajax Gym."}),
 ('valentina', 'Valentina', 'Josephine Phoenix', {
  'en': "Hires Jason and Lucia as security for Andrés de León.",
  'nl': "Huurt Jason en Lucia in als beveiliging voor Andrés de León.",
  'fr': "Engage Jason et Lucia pour assurer la sécurité d'Andrés de León.",
  'es': "Contrata a Jason y Lucia como seguridad de Andrés de León.",
  'it': "Assume Jason e Lucia come sicurezza per Andrés de León.",
  'de': "Heuert Jason und Lucia als Sicherheitsleute für Andrés de León an."}),
 ('andres-de-leon', 'Andrés de León', 'J. Eddie Martinez', {
  'en': "A star of the entertainment world whom Jason and Lucia are hired to protect.",
  'nl': "Een ster uit de entertainmentwereld die Jason en Lucia moeten beschermen.",
  'fr': "Une star du monde du spectacle que Jason et Lucia sont engagés pour protéger.",
  'es': "Una estrella del mundo del espectáculo a la que Jason y Lucia deben proteger.",
  'it': "Una star dello spettacolo che Jason e Lucia vengono assunti per proteggere.",
  'de': "Ein Star der Unterhaltungsbranche, den Jason und Lucia beschützen sollen."}),
 ('petra-navarro', 'Petra Navarro', 'Elaine Del Valle', {
  'en': "Chief operating officer of Megamundo, a Spanish-language media company opening its first American headquarters in Vice City.",
  'nl': "Operationeel directeur van Megamundo, een Spaanstalig mediabedrijf dat zijn eerste Amerikaanse hoofdkantoor opent in Vice City.",
  'fr': "Directrice des opérations de Megamundo, un groupe de médias hispanophone qui ouvre son premier siège américain à Vice City.",
  'es': "Directora de operaciones de Megamundo, una empresa de medios en español que abre su primera sede estadounidense en Vice City.",
  'it': "Direttrice operativa di Megamundo, un gruppo mediatico in lingua spagnola che apre la sua prima sede americana a Vice City.",
  'de': "Geschäftsführerin von Megamundo, einem spanischsprachigen Medienkonzern, der in Vice City seine erste US-Zentrale eröffnet."}),
 ('abe-gonzalez', 'Abe Gonzalez', 'Nick Pupo', {
  'en': "A Vice City lawyer who runs the Lucretia Law Group.",
  'nl': "Een advocaat uit Vice City die de Lucretia Law Group leidt.",
  'fr': "Un avocat de Vice City à la tête du Lucretia Law Group.",
  'es': "Un abogado de Vice City que dirige el Lucretia Law Group.",
  'it': "Un avvocato di Vice City che guida il Lucretia Law Group.",
  'de': "Ein Anwalt aus Vice City, der die Lucretia Law Group leitet."}),
 ('dwnply', 'DWNPLY', 'Denzel Curry', {
  'en': "The rapper featured on the early hit single of Real Dimez.",
  'nl': "De rapper op de eerste hitsingle van Real Dimez.",
  'fr': "Le rappeur invité sur le premier tube de Real Dimez.",
  'es': "El rapero que aparece en el primer éxito de Real Dimez.",
  'it': "Il rapper ospite nel primo singolo di successo delle Real Dimez.",
  'de': "Der Rapper auf der frühen Hitsingle von Real Dimez."}),
 ('moses-watkins', 'Moses Watkins', 'Aaron Morton', {
  'en': "Mo pays good money for stolen vehicles.",
  'nl': "Mo betaalt goed geld voor gestolen voertuigen.",
  'fr': "Mo paie bien pour des véhicules volés.",
  'es': "Mo paga bien por vehículos robados.",
  'it': "Mo paga bene per i veicoli rubati.",
  'de': "Mo zahlt gutes Geld für gestohlene Fahrzeuge."}),
 ('randy-kozlov', 'Randy Kozlov', 'Serge Didenko', {
  'en': "Has a wish list of cars he wants stolen.",
  'nl': "Heeft een verlanglijstje met auto's die hij gestolen wil zien.",
  'fr': "A une liste de voitures qu'il veut voir volées.",
  'es': "Tiene una lista de coches que quiere que le roben.",
  'it': "Ha una lista di auto che vuole far rubare.",
  'de': "Hat eine Wunschliste mit Autos, die er gestohlen haben will."}),
 ('yasmani-cabrera', 'Yasmani Cabrera', 'Hiram Delgado', {
  'en': "Sets up robberies of jewellery stores, cash machines and payday loan shops.",
  'nl': "Zet overvallen op juweliers, geldautomaten en flitskredietzaken op touw.",
  'fr': "Monte des braquages de bijouteries, de distributeurs et d'officines de prêts.",
  'es': "Organiza atracos a joyerías, cajeros y tiendas de préstamos rápidos.",
  'it': "Organizza rapine a gioiellerie, bancomat e negozi di prestiti rapidi.",
  'de': "Plant Überfälle auf Juweliere, Geldautomaten und Kreditbuden."}),
 ('yago-jimenez', 'Yago Jiménez', 'Victor Almanzar', {
  'en': "Brings Jason into the street racing scene of Vice City.",
  'nl': "Haalt Jason binnen in de straatracewereld van Vice City.",
  'fr': "Fait entrer Jason dans le milieu des courses de rue de Vice City.",
  'es': "Mete a Jason en el mundo de las carreras callejeras de Vice City.",
  'it': "Porta Jason nel giro delle corse clandestine di Vice City.",
  'de': "Bringt Jason in die Straßenrennszene von Vice City."}),
 ('tyrone-russo', 'Tyrone Russo', 'Taylor Novak', {
  'en': "A Vice City contact with a few odd jobs.",
  'nl': "Een contact in Vice City met een paar losse klusjes.",
  'fr': "Un contact de Vice City qui propose quelques petits boulots.",
  'es': "Un contacto de Vice City con algunos encargos sueltos.",
  'it': "Un contatto di Vice City con qualche lavoretto.",
  'de': "Ein Kontakt in Vice City mit ein paar Gelegenheitsjobs."}),
 ('wyman', 'Wyman', 'David Stishan', {
  'en': "An eccentric collector and local fixer, behind a job with classic cars.",
  'nl': "Een excentrieke verzamelaar en lokale regelaar, achter een klus met klassieke auto's.",
  'fr': "Un collectionneur excentrique et intermédiaire local, derrière un coup de voitures anciennes.",
  'es': "Un coleccionista excéntrico y conseguidor local, detrás de un encargo con coches clásicos.",
  'it': "Un collezionista eccentrico e faccendiere locale, dietro un lavoro con auto d'epoca.",
  'de': "Ein exzentrischer Sammler und Strippenzieher, hinter einem Job mit Oldtimern."}),
 ('billy', 'Billy', 'Spenser Granese', {
  'en': "Hands out jobs from the Thrillbilly Mud Club.",
  'nl': "Deelt klussen uit vanuit de Thrillbilly Mud Club.",
  'fr': "Distribue des boulots depuis le Thrillbilly Mud Club.",
  'es': "Reparte encargos desde el Thrillbilly Mud Club.",
  'it': "Distribuisce lavori dal Thrillbilly Mud Club.",
  'de': "Vergibt Jobs aus dem Thrillbilly Mud Club."}),
 ('bret-vogel', 'Bret Vogel', 'Jariko Denman', {
  'en': "A hunter Jason meets in chapter 2.",
  'nl': "Een jager die Jason in hoofdstuk 2 ontmoet.",
  'fr': "Un chasseur que Jason rencontre au chapitre 2.",
  'es': "Un cazador al que Jason conoce en el capítulo 2.",
  'it': "Un cacciatore che Jason incontra nel capitolo 2.",
  'de': "Ein Jäger, den Jason in Kapitel 2 trifft."}),
 ('andy', 'Andy', 'Mallory Wu', {
  'en': "One of the Strangers and Freaks Lucia meets in chapter 3.",
  'nl': "Een van de Strangers and Freaks die Lucia in hoofdstuk 3 tegenkomt.",
  'fr': "L'un des Strangers and Freaks que Lucia croise au chapitre 3.",
  'es': "Uno de los Strangers and Freaks que Lucia conoce en el capítulo 3.",
  'it': "Uno degli Strangers and Freaks che Lucia incontra nel capitolo 3.",
  'de': "Eine der Strangers and Freaks, denen Lucia in Kapitel 3 begegnet."}),
 ('benedict-halifax', 'Benedict Halifax', 'Ian Scott McGregor', {
  'en': "A British antiques dealer in Capri who works with Evelyn Andrews.",
  'nl': "Een Britse antiquair in Capri die samenwerkt met Evelyn Andrews.",
  'fr': "Un antiquaire britannique de Capri qui travaille avec Evelyn Andrews.",
  'es': "Un anticuario británico de Capri que trabaja con Evelyn Andrews.",
  'it': "Un antiquario britannico di Capri che lavora con Evelyn Andrews.",
  'de': "Ein britischer Antiquitätenhändler in Capri, der mit Evelyn Andrews arbeitet."}),
 ('evelyn-andrews', 'Evelyn Andrews', None, {
  'en': "Owner of Evelyn Andrews Antiques in Capri.",
  'nl': "Eigenares van Evelyn Andrews Antiques in Capri.",
  'fr': "Propriétaire d'Evelyn Andrews Antiques à Capri.",
  'es': "Dueña de Evelyn Andrews Antiques en Capri.",
  'it': "Proprietaria di Evelyn Andrews Antiques a Capri.",
  'de': "Inhaberin von Evelyn Andrews Antiques in Capri."}),
 ('giorgio-gallo', 'Giorgio Gallo', 'Sergio Castellitto', {
  'en': "Gigi, a loud and rich shipping magnate who does business with a Balkan crime family.",
  'nl': "Gigi, een luidruchtige en rijke rederijbaas die zaken doet met een Balkanmaffia.",
  'fr': "Gigi, un armateur riche et bruyant qui traite avec une famille mafieuse des Balkans.",
  'es': "Gigi, un magnate naviero rico y ruidoso que hace negocios con una familia criminal de los Balcanes.",
  'it': "Gigi, un armatore ricco e chiassoso che fa affari con una famiglia criminale balcanica.",
  'de': "Gigi, ein lauter, reicher Reeder, der mit einem Balkan-Clan Geschäfte macht."}),
 ('vinny-capsik', 'Vinny Capsik', 'Roger Wayne', {
  'en': "A contact Jason meets in chapter 5.",
  'nl': "Een contact dat Jason in hoofdstuk 5 ontmoet.",
  'fr': "Un contact que Jason rencontre au chapitre 5.",
  'es': "Un contacto al que Jason conoce en el capítulo 5.",
  'it': "Un contatto che Jason incontra nel capitolo 5.",
  'de': "Ein Kontakt, den Jason in Kapitel 5 trifft."}),
 ('eddie-acosta', 'Eddie Acosta', None, {
  'en': "A crypto fan who hangs out at the Y Hotel in Ocean Beach.",
  'nl': "Een cryptofan die rondhangt in het Y Hotel in Ocean Beach.",
  'fr': "Un fan de crypto qui traîne au Y Hotel d'Ocean Beach.",
  'es': "Un fan de las cripto que se deja ver por el Y Hotel de Ocean Beach.",
  'it': "Un appassionato di cripto che bazzica lo Y Hotel di Ocean Beach.",
  'de': "Ein Kryptofan, der im Y Hotel in Ocean Beach abhängt."}),
 ('jimmy-de-santa', 'Jimmy De Santa', 'Danny Tamberelli', {
  'en': "The son of Michael De Santa from GTA V, now a crypto influencer in Vice City.",
  'nl': "De zoon van Michael De Santa uit GTA V, nu crypto-influencer in Vice City.",
  'fr': "Le fils de Michael De Santa de GTA V, devenu influenceur crypto à Vice City.",
  'es': "El hijo de Michael De Santa de GTA V, ahora influencer de cripto en Vice City.",
  'it': "Il figlio di Michael De Santa di GTA V, ora influencer di cripto a Vice City.",
  'de': "Der Sohn von Michael De Santa aus GTA V, inzwischen Krypto-Influencer in Vice City."}),
 ('camilo', 'Camilo', None, {
  'en': "A livestreamer who films a police chase from the open boot of a car.",
  'nl': "Een livestreamer die een politieachtervolging filmt vanuit de open koffer van een auto.",
  'fr': "Un streamer qui filme une course-poursuite depuis le coffre ouvert d'une voiture.",
  'es': "Un streamer que graba una persecución policial desde el maletero abierto de un coche.",
  'it': "Uno streamer che riprende un inseguimento dal bagagliaio aperto di un'auto.",
  'de': "Ein Livestreamer, der aus dem offenen Kofferraum eines Autos eine Verfolgungsjagd filmt."}),
 ('phil', 'Phil', None, {
  'en': "Owner and face of Phil's Ammu-Nation, known from the television ads.",
  'nl': "Eigenaar en gezicht van Phil's Ammu-Nation, bekend van de tv-reclames.",
  'fr': "Patron et visage de Phil's Ammu-Nation, connu pour ses pubs télé.",
  'es': "Dueño y cara de Phil's Ammu-Nation, conocido por sus anuncios de televisión.",
  'it': "Proprietario e volto di Phil's Ammu-Nation, noto per gli spot in tv.",
  'de': "Inhaber und Gesicht von Phil's Ammu-Nation, bekannt aus der TV-Werbung."}),
 ('dr-merle', 'Dr. Merle', None, {
  'en': "One of the Strangers and Freaks, the man behind the No Flushers posters.",
  'nl': "Een van de Strangers and Freaks, de man achter de affiches van No Flushers.",
  'fr': "L'un des Strangers and Freaks, l'homme derrière les affiches No Flushers.",
  'es': "Uno de los Strangers and Freaks, el hombre detrás de los carteles de No Flushers.",
  'it': "Uno degli Strangers and Freaks, l'uomo dietro i manifesti di No Flushers.",
  'de': "Einer der Strangers and Freaks, der Mann hinter den Plakaten von No Flushers."}),
 ('rosebud', 'Rosebud', None, {
  'en': "A marine rights activist of the animal group Dodos Rising, found at the Vice City Oceanarium.",
  'nl': "Een activiste voor zeedieren van de dierengroep Dodos Rising, te vinden bij het Vice City Oceanarium.",
  'fr': "Une militante de la cause marine du groupe Dodos Rising, à l'Oceanarium de Vice City.",
  'es': "Una activista por la vida marina del grupo Dodos Rising, en el Oceanario de Vice City.",
  'it': "Un'attivista per gli animali marini del gruppo Dodos Rising, all'Oceanarium di Vice City.",
  'de': "Eine Meerestier-Aktivistin der Gruppe Dodos Rising, zu finden im Vice City Oceanarium."}),
]

# Personages zonder rol in de bron, maar met naam, acteur en missies.
NO_ROLE = [
 ('andrea', 'Andrea', 'Christine Spang'),
 ('raina-koleva', 'Raina Koleva', 'Oksana Grishina'),
 ('rafa-de-leon-navarro', 'Rafa de León Navarro', 'Sebastian Montañez'),
]

T = {
 'actor': {'en': "In the credits of GTA VI, {n} is played by {a}.",
           'nl': "In de aftiteling van GTA VI wordt {n} gespeeld door {a}.",
           'fr': "Au générique de GTA VI, {a} tient le rôle de {n}.",
           'es': "En los créditos de GTA VI, {a} da vida a {n}.",
           'it': "Nei titoli di coda di GTA VI, il ruolo di {n} è affidato a {a}.",
           'de': "Im Abspann von GTA VI wird {n} von {a} gespielt."},
 'one':   {'en': "{n} appears in the story mission {m}.",
           'nl': "{n} komt voor in de verhaalmissie {m}.",
           'fr': "{n} apparaît dans la mission {m}.",
           'es': "{n} aparece en la misión {m}.",
           'it': "{n} compare nella missione {m}.",
           'de': "{n} kommt in der Storymission {m} vor."},
 'many':  {'en': "{n} appears in the story missions {m}.",
           'nl': "{n} komt voor in de verhaalmissies {m}.",
           'fr': "{n} apparaît dans les missions {m}.",
           'es': "{n} aparece en las misiones {m}.",
           'it': "{n} compare nelle missioni {m}.",
           'de': "{n} kommt in den Storymissionen {m} vor."},
 'and':   {'en': 'and', 'nl': 'en', 'fr': 'et', 'es': 'y', 'it': 'e', 'de': 'und'},
 'norole': {'en': "A character in the story of GTA VI.",
            'nl': "Een personage uit het verhaal van GTA VI.",
            'fr': "Un personnage de l'histoire de GTA VI.",
            'es': "Un personaje de la historia de GTA VI.",
            'it': "Un personaggio della storia di GTA VI.",
            'de': "Eine Figur aus der Geschichte von GTA VI."},
}


def missions_by_person():
    src = open(os.path.join(ROOT, 'scripts', 'gen_missions.py')).read()
    i = src.index('MISSIONS = [')
    j = src.index('\n]\n', i) + 2
    out = {}
    for title, _chapter, people in ast.literal_eval(src[i + len('MISSIONS = '):j]):
        for p in people:
            out.setdefault(p, []).append(title)
    return out


def q(text):
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"') + '"'


def main():
    by_person = missions_by_person()
    rows = [(s, n, a, r) for s, n, a, r in C] + [(s, n, a, None) for s, n, a in NO_ROLE]
    for order, (slug, name, actor, role) in enumerate(rows, start=20):
        for lang in LANGS:
            desc = role[lang] if role else T['norole'][lang]
            paras = [desc]
            if actor:
                paras.append(T['actor'][lang].format(n=name, a=actor))
            ms = by_person.get(name, [])
            if ms:
                listed = ms[0] if len(ms) == 1 else ', '.join(ms[:-1]) + f" {T['and'][lang]} " + ms[-1]
                paras.append(T['one' if len(ms) == 1 else 'many'][lang].format(n=name, m=listed))
            front = ['---', f'title: {q(name)}', f'description: {q(desc)}', 'date: 2026-12-04']
            if lang != 'en':
                front.append(f'lang: {lang}')
            front += ['section: characters', f'order: {order}', 'source: "GTA Bites"',
                      'sourceUrl: "https://www.gtabites.com/characters"', 'draft: false']
            if lang != 'en':
                front.append('manual: true')
            front.append('---')
            path = os.path.join(ROOT, 'src', 'content', 'game', lang, slug + '.md')
            with open(path, 'w') as f:
                f.write('\n'.join(front) + '\n\n' + '\n\n'.join(paras) + '\n')
    print(len(rows), 'personages x', len(LANGS), 'talen')


if __name__ == '__main__':
    main()
