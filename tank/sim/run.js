// Round-robin self-test on the local engine.
// Usage: node tank/sim/run.js --hero tank/runscript.js --opps controller,rusher,ambusher [--matches 16] [--seed 1]
// Opponent names resolve to tank/baselines/<name>.js; anything with a '/' is read as a path.
'use strict';
const fs = require('fs');
const path = require('path');
const {Engine} = require('./engine');

function arg(name, dflt) {
  const i = process.argv.indexOf('--' + name);
  return i >= 0 ? process.argv[i + 1] : dflt;
}

function resolve(name) {
  if (name.includes('/')) return {name: path.basename(name, '.js'), src: fs.readFileSync(name, 'utf8')};
  return {name, src: fs.readFileSync(path.join(__dirname, '..', 'baselines', name + '.js'), 'utf8')};
}

function median(a) {
  const s = a.slice().sort((x, y) => x - y);
  return s.length ? (s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2) : NaN;
}

function main() {
  const heroPath = arg('hero', path.join(__dirname, '..', 'runscript.js'));
  const opps = arg('opps', 'controller,rusher,ambusher').split(',').map(resolve);
  const matches = Number(arg('matches', '16'));
  const seed0 = Number(arg('seed', '1'));
  const maps = JSON.parse(fs.readFileSync(path.join(__dirname, 'maps.json'), 'utf8'));
  const hero = {name: 'hero', src: fs.readFileSync(heroPath, 'utf8')};
  const rows = [];
  for (let m = 0; m < matches; m++) {
    const heroSeat = m % 4;
    const bots = [];
    let k = 0;
    for (let s = 0; s < 4; s++) bots.push(s === heroSeat ? hero : opps[(k++ + m) % opps.length]);
    const eng = new Engine({map: maps[(m + seed0) % maps.length].tiles, seed: seed0 * 1000 + m, bots, spawnRot: m % 4});
    const res = eng.run();
    const h = res[heroSeat];
    rows.push(h);
    if (arg('verbose', '0') === '1') {
      console.log(`m${m} seat${heroSeat}`, res.map(r => `${r.name}:${r.place}/${r.score}(k${r.kills} s${r.stars} d${r.deaths})`).join('  '));
    }
  }
  const places = rows.map(r => r.place);
  const out = {
    hero: heroPath, opps: opps.map(o => o.name).join(','), matches,
    placeMedian: median(places), placeMean: +(places.reduce((a, b) => a + b, 0) / rows.length).toFixed(2),
    wins: rows.filter(r => r.place === 1).length,
    starsMedian: median(rows.map(r => r.stars)), starsMean: +(rows.reduce((a, r) => a + r.stars, 0) / rows.length).toFixed(2),
    killsMean: +(rows.reduce((a, r) => a + r.kills, 0) / rows.length).toFixed(2),
    deathsMean: +(rows.reduce((a, r) => a + r.deaths, 0) / rows.length).toFixed(2),
    scoreMedian: median(rows.map(r => r.score)), scoreMean: +(rows.reduce((a, r) => a + r.score, 0) / rows.length).toFixed(2),
    hp1PctMedian: +median(rows.map(r => 100 * r.hp1Ticks / Math.max(1, r.aliveTicks))).toFixed(1),
    hp1PctMean: +(rows.reduce((a, r) => a + 100 * r.hp1Ticks / Math.max(1, r.aliveTicks), 0) / rows.length).toFixed(1),
    earlyDeathMatches: rows.filter(r => r.early > 0).length, waitPctMedian: +median(rows.map(r => r.waitPct)).toFixed(1),
    idleMax: Math.max(...rows.map(r => r.idle)), idleOver50: rows.filter(r => r.idle >= 50).length,
    fireDecisionsMin: Math.min(...rows.map(r => r.fires)), shotsMean: +(rows.reduce((a, r) => a + r.shots, 0) / rows.length).toFixed(1),
    hitPct: +(100 * rows.reduce((a, r) => a + r.hits, 0) / Math.max(1, rows.reduce((a, r) => a + r.shots, 0))).toFixed(1),
    faults: rows.reduce((a, r) => a + r.faults, 0), errors: rows.filter(r => r.error).map(r => r.error),
    cpuMsMax: +Math.max(...rows.map(r => r.cpuMs)).toFixed(1), callMsMax: +Math.max(...rows.map(r => r.maxCallMs)).toFixed(2),
    callMsSteadyMax: +Math.max(...rows.map(r => r.maxSteadyMs)).toFixed(2),
    callMsP99: (() => { const all = rows.flatMap(r => r.callMs).sort((x, y) => x - y); return all.length ? +all[Math.floor(0.99 * (all.length - 1))].toFixed(3) : 0; })(),
  };
  console.log(JSON.stringify(out));
}

main();
