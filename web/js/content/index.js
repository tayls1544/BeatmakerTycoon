// Gathers every content module into the one object the engine needs.

import * as core from './core.js';
import { jobs } from './commissions.js';
import { weeklyEvents, eventScenes } from './events.js';
import { endingScenes } from './endings.js';
import { act1Scenes, act1Extra, act1Jobs, laptopExtras as laptop1 } from './act1.js';

Object.assign(jobs, act1Jobs);

export const content = {
  scenes: { ...core.coreScenes, ...act1Scenes, ...act1Extra, ...eventScenes, ...endingScenes },
  weeklyEvents,
  jobs,
  genres: core.genres,
  items: core.items,
  chars: core.chars,
  cities: core.cities,
  locations: core.locations,
  failCheck: core.failCheck,
  homeHub: core.homeHub,
  weekHooks: core.weekHooks,
  refreshBoard: core.refreshBoard,
  laptopExtras: (s, g) => [...laptop1(s, g)],
};
