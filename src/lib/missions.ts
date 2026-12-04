/*
 * De missies van GTA VI (`section: missions`, sinds 4 december 2026). Eén
 * Markdown-bestand per missie per taal, geschreven door
 * scripts/gen_missions.py; `order` is het nummer in het verhaal.
 *
 * Personages in `people` worden een link als er een personagepagina met die
 * naam is (lib/characters.ts); anders blijven ze gewone tekst.
 */
import { defaultLocale, type Locale } from '../i18n/ui';
import { localizePath } from '../i18n/utils';
import { getSectionEntries } from './regions';
import { getCharacters } from './characters';

export type MissionPerson = { name: string; href?: string };

export type Mission = {
  slug: string;
  href: string;
  title: string;
  description: string;
  number: number;
  chapter: number;
  chapterName: string;
  people: MissionPerson[];
  video?: string;
  lang: Locale;
  isFallback: boolean;
  entry: Awaited<ReturnType<typeof getSectionEntries>>[number]['entry'];
};

export async function getMissions(locale: Locale): Promise<Mission[]> {
  const entries = await getSectionEntries('missions', locale);
  const characters = await getCharacters(locale);
  const byName = new Map(characters.map((c) => [c.title.toLowerCase(), c.href]));

  return entries
    .map(({ slug, lang, entry }) => {
      const data = entry.data;
      return {
        slug,
        href: localizePath(`game/missions/${slug}`, locale),
        title: data.title,
        description: data.description,
        number: data.order,
        chapter: data.chapter ?? 1,
        chapterName: data.chapterName ?? '',
        people: data.people.map((name) => ({ name, href: byName.get(name.toLowerCase()) })),
        video: data.video,
        lang,
        isFallback: lang !== locale,
        entry,
      };
    })
    .sort((a, b) => a.number - b.number);
}

/** De missies per hoofdstuk, in volgorde. */
export function byChapter(missions: Mission[]) {
  const chapters = new Map<number, { number: number; name: string; missions: Mission[] }>();
  for (const mission of missions) {
    if (!chapters.has(mission.chapter)) {
      chapters.set(mission.chapter, { number: mission.chapter, name: mission.chapterName, missions: [] });
    }
    chapters.get(mission.chapter)!.missions.push(mission);
  }
  return [...chapters.values()].sort((a, b) => a.number - b.number);
}

export async function getMissionSlugs(): Promise<string[]> {
  return (await getMissions(defaultLocale)).map((mission) => mission.slug);
}

/** De YouTube-id uit een link, voor de insluiting zonder cookies. */
export function youtubeId(url?: string): string | undefined {
  if (!url) return undefined;
  const m = url.match(/(?:youtu\.be\/|v=|\/shorts\/|\/embed\/|\/live\/)([A-Za-z0-9_-]{11})/);
  return m?.[1];
}
