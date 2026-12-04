/*
 * De plaatsen op de kaart, in één taal: voor de kaart op de site en voor de
 * app (/api/v1/<taal>/map.json).
 *
 * De bron is src/data/map-poi.json (gta6map.io, via
 * scripts/update_gta6map.py). Een plaats is een rij [id, categorie, x, y,
 * naam]: kort, want het zijn er vierduizend. De namen van de plaatsen blijven
 * Engels (het zijn namen uit de game); groepen en categorieën komen uit
 * src/data/map-poi-names.ts.
 */
import poi from '../data/map-poi.json';
import { categoryNames, groupNames, nameIn } from '../data/map-poi-names';
import type { Locale } from '../i18n/ui';

export type PoiCategory = {
  id: string;
  group: string;
  name: string;
  /** Bestandsnaam onder /map/icons/, of null: dan tekent de kaart een stip. */
  icon: string | null;
  /** Pas vanaf dit zoomniveau zichtbaar (drukke categorieën). */
  minZoom: number | null;
  /** Geen icoon maar een naam op de kaart (steden, bezienswaardigheden). */
  label: boolean;
  count: number;
};

export function mapPoi(locale: Locale) {
  const counts = new Map<string, number>();
  for (const m of poi.markers) counts.set(m[1] as string, (counts.get(m[1] as string) ?? 0) + 1);
  return {
    tiles: poi.tiles,
    groups: poi.groups.map((g) => ({ id: g.id, name: nameIn(groupNames, g.id, locale, g.name) })),
    categories: poi.categories.map((c): PoiCategory => ({
      id: c.id,
      group: c.group,
      name: nameIn(categoryNames, c.id, locale, c.name),
      icon: c.icon ?? null,
      /* gta6map.io telt zijn niveaus één lager dan wij (data/map.ts). */
      minZoom: c.minZoom == null ? null : c.minZoom + 1,
      label: !!c.label,
      count: counts.get(c.id) ?? 0,
    })),
    markers: poi.markers as [string, string, number, number, string][],
  };
}
