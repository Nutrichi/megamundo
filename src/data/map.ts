/*
 * De kaart van Leonida (§9 en fase 3 uit §19).
 *
 * Sinds 4 december 2026 is de basiskaart die van gta6map.io: de kaart uit de
 * game, met de plaatsen (ATM's, winkels, verzamelobjecten, ...) die zij erop
 * zetten. Nutri koos daarvoor na de release, zonder toestemming van die site,
 * en neemt het risico dat ze vragen om het weg te halen (PROJECT_SPEC §2.4).
 * Tot dan was het de gemeenschapskaart YANIS van map.stateofleonida.net.
 *
 * De tegels staan in dit repo, in public/map/tiles, opgehaald met
 * scripts/fetch_gta6map_tiles.py; de plaatsen in src/data/map-poi.json, met
 * scripts/update_gta6map.py. Zo breekt onze kaart niet als zij iets
 * veranderen en kost hij hun geen bandbreedte. Nakijken hoort bij de
 * dagelijkse check (STATUS.md).
 *
 * HET RASTER. gta6map.io gebruikt het raster van OpenLayers: linksboven ligt
 * op (-16384, 16384), y omhoog, tegels van 256 px, en op hun niveau z is één
 * pixel 32 / 2^z kaarteenheden. Wij nummeren één hoger: hun niveau z staat
 * in public/map/tiles/<z + 1>, en ons niveau 0 maakt het ophaalscript zelf.
 * Zo is op ons niveau 6 één eenheid één pixel, wat de site en de app altijd
 * al aannamen voor `maxNativeZoom`, en werkt de app 1.3 in de winkel gewoon
 * door met de nieuwe tegels. Ons niveau 7 (hun 6) is een extra niveau met
 * dubbel zoveel detail: `maxTileZoom`. Met hun eigen nummering was de wereld
 * van MapKit in de app maar 16384 eenheden breed en viel het oosten eraf.
 *
 * De eenheden zijn dezelfde als die van YANIS: op 4 december 2026 nagemeten
 * door de kustlijnen van beide kaarten over elkaar te leggen (verschil
 * kleiner dan 4 eenheden). De gebieden in src/content/game hielden dus hun
 * omtrek.
 */
import poi from './map-poi.json';

/** Welke versie van gta6map.io er in public/map/tiles staat. */
export const version = poi.tiles;
/** De datum uit die versie: "day-20261119" wordt 2026-11-19. */
export const versionDate = poi.tiles.replace(/^day-(\d{4})(\d{2})(\d{2})$/, '$1-$2-$3');

/** Waar de tegels staan, in het patroon dat Leaflet verwacht. */
export const tileUrl = '/map/tiles/{z}/{x}/{y}.jpg';

/**
 * Het raster, [[minY, minX], [maxY, maxX]] zoals Leaflet een punt noteert
 * ([y, x]). Alleen de hoek linksboven telt voor de rekensom: (-16384, 16384).
 */
export const fullBounds: [[number, number], [number, number]] = [
  [-10112, -16384],
  [16384, 5120],
];

/**
 * Hoe ver je mag slepen: waar tegels van zijn. Daarbuiten is het open zee,
 * en die tekenen we als achtergrondkleur.
 */
export const sheetBounds: [[number, number], [number, number]] = [
  [-8650, -10250],
  [10100, 3100],
];

/** Waar de kaart op opent: het eiland vult het kader (hun binnenkader). */
export const islandBounds: [[number, number], [number, number]] = [
  [-8050, -9650],
  [9500, 2500],
];

/** Niveau 6 is één eenheid per pixel; 7 is het diepste echte niveau; 8 rekt op. */
export const minZoom = 0;
export const maxZoom = 8;
export const maxNativeZoom = 6;
export const maxTileZoom = 7;

/** De kleur van de zee op hun kaart, voor alles buiten de tegels. */
export const seaColor = '#2f90b0';

/**
 * Wat apps tot en met 1.3 onder de kaart tonen. Sinds 5 december 2026 noemen
 * site en app geen andere kaartsites meer (Nutri), dus hier staat onze eigen
 * naam. Het veld blijft bestaan: oudere apps lezen het nog.
 */
export const credit = {
  mapName: 'Map of Leonida',
  siteName: 'megamundo.be',
  siteUrl: 'https://megamundo.be',
};
