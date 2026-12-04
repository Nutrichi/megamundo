/*
 * /api/v1/<taal>/map.json: de plaatsen op de kaart (gta6map.io), met de namen
 * van groepen en categorieën in die taal. De kaart op de site haalt dit
 * bestand pas op als hij opent; de app ook, naast game.json.
 */
import type { APIRoute, GetStaticPaths } from 'astro';
import { mapPoi } from '../../../../lib/map-poi';
import { locales, type Locale } from '../../../../i18n/ui';
import { API_SCHEMA, jsonResponse } from '../../../../lib/api-feed';

export const getStaticPaths: GetStaticPaths = () => locales.map((lang) => ({ params: { lang } }));

export const GET: APIRoute = ({ params, site }) => {
  const base = site ?? new URL('https://megamundo.be');
  const lang = params.lang as Locale;
  return jsonResponse({
    schema: API_SCHEMA,
    lang,
    /* Het patroon voor de iconen, als volledige URL. */
    icons: `${base.origin}/map/icons/{icon}`,
    ...mapPoi(lang),
  });
};
