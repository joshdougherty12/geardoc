// Job and part search. Matches whole words and word starts, so "diff serv"
// finds "Rear 8.8 differential service"; a few shop words are treated as the
// same word ("motor" and "engine", "tranny" and "transmission").

import type { Job, PartNode } from '../spec/types.ts';

const SAME: Record<string, string[]> = {
  motor: ['engine'],
  engine: ['motor'],
  tranny: ['transmission'],
  trans: ['transmission'],
  gearbox: ['transmission'],
  diff: ['differential'],
  differential: ['diff'],
  carb: ['carburetor'],
  carburetor: ['carb'],
  carburettor: ['carburetor'],
  tcase: ['transfer'],
  gas: ['fuel'],
  rad: ['radiator'],
  bearings: ['bearing'],
  bearing: ['bearings'],
  pull: ['remove', 'removal'],
  remove: ['pull', 'removal'],
  removal: ['remove'],
  drop: ['remove'],
  replace: ['replacement'],
  replacement: ['replace'],
  rear: ['aft'],
  duraspark: ['ignition'],
};

const IGNORE = new Set(['the', 'a', 'an', 'of', 'to', 'and', 'on', 'my', 'how', 'do', 'i', 'for', 'in', 'ii']);

export function words(text: string): string[] {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9.]+/g, ' ')
    .split(' ')
    .map((word) => word.replace(/^\.+|\.+$/g, ''))
    .filter(Boolean);
}

function queryWords(query: string): string[] {
  return words(query).filter((word) => !IGNORE.has(word));
}

function matches(word: string, target: string): boolean {
  return target === word || (word.length >= 3 && target.startsWith(word));
}

/** Share of the query's words found in a phrase, counting shop synonyms. */
function phraseScore(query: string[], phrase: string): number {
  const target = words(phrase);
  if (query.length === 0 || target.length === 0) return 0;
  let found = 0;
  for (const word of query) {
    const options = [word, ...(SAME[word] ?? [])];
    if (options.some((option) => target.some((each) => matches(option, each)))) found += 1;
  }
  // Prefer the phrase that is mostly the query over a long one that merely contains it.
  return found / query.length + (found / target.length) * 0.25;
}

export interface JobHit {
  job: Job;
  score: number;
}

export function searchJobs(jobs: readonly Job[], query: string): JobHit[] {
  const q = queryWords(query);
  if (q.length === 0) return [];
  const hits: JobHit[] = [];
  for (const job of jobs) {
    const phrases = [job.title, ...job.search];
    let score = Math.max(...phrases.map((phrase) => phraseScore(q, phrase)));
    if (phrases.some((phrase) => words(phrase).join(' ') === q.join(' '))) score += 0.5;
    if (score >= 0.6) hits.push({ job, score });
  }
  return hits.sort((a, b) => b.score - a.score || a.job.title.localeCompare(b.job.title));
}

export interface PartHit {
  part: PartNode;
  score: number;
}

/** Parts whose label (or id) has every word of the query. */
export function searchParts(parts: Iterable<PartNode>, query: string, limit = 8): PartHit[] {
  const q = queryWords(query);
  if (q.length === 0) return [];
  const hits: PartHit[] = [];
  for (const part of parts) {
    const score = Math.max(phraseScore(q, part.label), phraseScore(q, part.id.replace(/[._]/g, ' ')));
    if (score >= 1) hits.push({ part, score });
  }
  return hits.sort((a, b) => b.score - a.score || a.part.label.length - b.part.label.length).slice(0, limit);
}
