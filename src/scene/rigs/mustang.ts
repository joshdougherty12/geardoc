// How the 1969 Mustang's models move.

import { Mesh, Quaternion, Vector3 } from 'three';
import { engineGeometry, valveAt } from '../../sim/drivetrains/mustang';
import { crankpin, DEG, type DriveState, pinHeight, rodLean, tappetLift, valveLift } from '../../sim/powertrain';
import { dim } from '../../state/powertrain';
import type { Rig, RigTools } from '../motion';
import { chain, flashes, IN, localTop, ORIGIN, X, Z } from '../pieces';
import { cabin } from './mustang/cabin';
import { chassis } from './mustang/chassis';
import { frontEnd } from './mustang/front-end';
import { induction } from './mustang/induction';
import { toploader } from './mustang/toploader';

const G = engineGeometry(dim);
const SIDES = ['rh', 'lh'] as const;

/** How far the rear brake shoes swing, and what that takes at the wheel cylinder's links, inches. */
const SHOE_SWING = 0.4 * DEG;
const BRAKE_GAP = 0.05;

/** The oil pump's shaft, upward: it leans from the pump to the distributor. */
const OIL_PUMP_SHAFT = new Vector3(-0.287, 0.958, 0).normalize();

const axisAngle = (axis: Vector3, angle: number, out: Quaternion) => out.setFromAxisAngle(axis, angle);
/** A direction in the engine's end view, `angle` from straight up, positive toward the car's left. */
const leaning = (angle: number) => new Vector3(Math.sin(angle), Math.cos(angle), 0);

/** Diameter of a pulley over the crank's: its speed is the crank's over this. */
const beltRatio = (pulley: string) => dim('eng.acc.crank_pulley.diameter') / dim(pulley);

function longBlock({ nodes, toAsset, at, add, spin, slide, extra }: RigTools) {
  // Crankshaft and what is bolted to it: clockwise seen from the front.
  spin(['eng.rot.crankshaft', 'eng.rot.flywheel', 'eng.rot.pilot_bearing', 'eng.front.crank_sprocket', 'eng.front.crank_key', 'eng.front.slinger', 'eng.front.damper'], Z, ORIGIN, (s) => -s.crank);
  // By chain: the camshaft turns the same way at half speed.
  spin(['eng.cam.camshaft', 'eng.front.cam_sprocket', 'eng.front.eccentric'], Z, 'self', (s) => -s.crank / 2);
  // Off the distributor's lower end: the oil pump's shaft, counterclockwise seen from above.
  spin(['eng.oil.pump_shaft'], OIL_PUMP_SHAFT, 'self', (s) => s.crank / 2);
  const links = nodes.get('eng.front.chain')?.object;
  const small = at('eng.front.crank_sprocket');
  const large = at('eng.front.cam_sprocket');
  if (links instanceof Mesh && small && large) extra(chain(links, toAsset, small.setZ(0), large.setZ(0), (s) => -s.crank));

  for (const c of G.firingOrder) {
    const bore = leaning(G.bank(c));
    const pin0 = pinHeight(G, c, 0);
    const id = `eng.rot.cyl_${c}`;
    slide([`${id}.piston`, `${id}.pin`, `${id}.rings`], bore, (s) => (pinHeight(G, c, s.crank) - pin0) * IN);
    const [x0, y0] = crankpin(G, c, 0);
    const lean0 = rodLean(G, c, 0);
    for (const part of ['rod', 'rod_cap', 'rod_bearing'])
      add(`${id}.${part}`, {
        pivot: new Vector3(x0 * IN, y0 * IN, at(`${id}.${part}`)?.z ?? 0),
        turn: (s, q) => axisAngle(Z, rodLean(G, c, s.crank) - lean0, q),
        offset: (s, v) => {
          const [x, y] = crankpin(G, c, s.crank);
          v.set((x - x0) * IN, (y - y0) * IN, 0);
        },
      });
  }

  for (const side of SIDES) {
    const out = side === 'rh' ? -1 : 1;
    const bank = G.bank(side === 'rh' ? 1 : 5);
    for (let i = 1; i <= 8; i++) {
      const { kind, cylinder } = valveAt(side, i);
      const tappet0 = tappetLift(G, kind, cylinder, 0);
      const valve0 = valveLift(G, kind, cylinder, 0);
      const follow = (s: DriveState) => (tappetLift(G, kind, cylinder, s.crank) - tappet0) * IN;
      const lift = (s: DriveState) => valveLift(G, kind, cylinder, s.crank) - valve0;
      // The tappets run along the bores' own line; the pushrods and the valves lean in toward the valley.
      slide([`eng.top_${side}.tappet_${i}`], leaning(bank), follow);
      slide([`eng.top_${side}.pushrod_${i}`], leaning(bank - out * G.pushrodLean), follow);
      spin([`eng.top_${side}.rocker_${i}`], Z, 'self', (s) => (-out * lift(s)) / G.valveArm);
      slide([`eng.head_${side}.valve_${i}`, `eng.head_${side}.retainer_${i}`], leaning(bank - out * G.valveLean), (s) => -lift(s) * IN);
      const spring = nodes.get(`eng.head_${side}.valve_spring_${i}`);
      const top = spring ? localTop(spring.object) : 0;
      if (top > 0) add(`eng.head_${side}.valve_spring_${i}`, { scaleY: (s) => 1 - (lift(s) * IN) / top });
    }
  }

  // Power-stroke flash in each combustion chamber.
  const rot = nodes.get('eng.rot');
  if (rot) {
    const up = (dim('eng.deck_height') + dim('eng.head_gasket_thickness') + 0.2) * IN;
    extra(
      flashes(rot.object, toAsset, G, { radius: 1.7 * IN, height: 0.4 * IN }, (n) => {
        const piston = at(`eng.rot.cyl_${n}.piston`);
        return piston && leaning(G.bank(n)).multiplyScalar(up).setZ(piston.z);
      }),
    );
  }
}

/** Every pulley sits inside its belt's loop, so they all turn the crankshaft's way. */
function accessories({ at, spin, slide, add }: RigTools) {
  spin(['eng.acc.crank_pulley'], Z, ORIGIN, (s) => -s.crank);
  const pump = beltRatio('eng.acc.layout.water_pump_pulley');
  spin(['eng.cool.pulley', 'eng.cool.water_pump_hub', 'eng.cool.fan_clutch', 'eng.cool.fan'], Z, 'self', (s) => -s.crank * pump);
  const alternator = beltRatio('eng.acc.layout.alternator_pulley');
  spin(['eng.acc.alternator_pulley', 'eng.acc.alternator_fan'], Z, 'self', (s) => -s.crank * alternator);
  const steering = beltRatio('eng.acc.ps_pulley.diameter');
  spin(['eng.acc.ps_pulley'], Z, 'self', (s) => -s.crank * steering);
  const idler = beltRatio('eng.acc.layout.idler_diameter');
  spin(['eng.acc.idler_pulley'], Z, 'self', (s) => -s.crank * idler);
  // The clutch's pulley turns with its belt; the plate and the compressor's insides only with the air conditioning on.
  const clutch = beltRatio('eng.acc.clutch_pulley.diameter');
  spin(['eng.acc.clutch_pulley'], Z, 'self', (s) => -s.crank * clutch);
  spin(['eng.acc.clutch_plate', 'eng.acc.compressor_crankshaft'], Z, 'self', (s) => -s.angles.compressor);
  const shaft = at('eng.acc.compressor_crankshaft');
  if (shaft) {
    const throwIn = dim('eng.acc.compressor.stroke_210') / 2;
    const rod = dim('eng.acc.layout.compressor_rod');
    for (const [n, start] of [[1, 0], [2, Math.PI]] as const) {
      const angle = (s: DriveState) => start + s.angles.compressor;
      const height = (a: number) => throwIn * Math.cos(a) + Math.sqrt(rod ** 2 - (throwIn * Math.sin(a)) ** 2);
      const lean = (a: number) => Math.asin((throwIn * Math.sin(a)) / rod);
      slide([`eng.acc.compressor_piston_${n}`], new Vector3(0, 1, 0), (s) => (height(angle(s)) - height(start)) * IN);
      const id = `eng.acc.compressor_rod_${n}`;
      const [x0, y0] = [throwIn * Math.sin(start), throwIn * Math.cos(start)];
      add(id, {
        pivot: new Vector3(shaft.x + x0 * IN, shaft.y + y0 * IN, at(id)?.z ?? 0),
        turn: (s, q) => axisAngle(Z, lean(angle(s)) - lean(start), q),
        offset: (s, v) => v.set((throwIn * Math.sin(angle(s)) - x0) * IN, (throwIn * Math.cos(angle(s)) - y0) * IN, 0),
      });
    }
  }
}

function rearAxle({ at, spin, slide }: RigTools) {
  const pinion = at('raxle.pinion.gear');
  const turning = ['flange', 'slinger', 'front_bearing', 'spacer', 'rear_bearing', 'gear', 'pilot_bearing'];
  if (pinion) spin(turning.map((part) => `raxle.pinion.${part}`), Z, pinion, (s) => -s.angles.tcRear);
  const carrier = ['case', 'case_cover', 'ring_gear', 'pinion_shaft', 'pinion_shaft_pin', 'pinion_gear_1', 'pinion_gear_2', 'pinion_gear_washer_1', 'pinion_gear_washer_2', 'side_gear_lh', 'side_gear_rh', 'side_gear_washer_lh', 'side_gear_washer_rh', 'bearing_lh', 'bearing_rh'];
  spin(carrier.map((part) => `raxle.diff.${part}`), X, ORIGIN, (s) => s.angles.rearCarrier);
  for (const side of SIDES) {
    spin(['axle_shaft', 'bearing_ring', 'drum', 'wheel'].map((part) => `raxle.${side}.${part}`), X, ORIGIN, (s) => s.angles.rearCarrier);
    // The shoes stand a little off the drum, and swing out on their anchor pin with the pedal.
    const swing = (s: DriveState) => s.shift.brake * SHOE_SWING;
    spin([`raxle.${side}.shoe_primary`], X, 'self', swing);
    spin([`raxle.${side}.shoe_secondary`], X, 'self', (s) => -swing(s));
    slide([`raxle.${side}.cylinder_link.1`], Z, (s) => s.shift.brake * BRAKE_GAP * IN);
    slide([`raxle.${side}.cylinder_link.2`], Z, (s) => -s.shift.brake * BRAKE_GAP * IN);
  }
}

export const mustangRig: Rig = {
  prepare() {},
  drive(tools) {
    const { models } = tools;
    if (models.includes('351w_v8')) longBlock(tools);
    if (models.includes('351w_accessories')) accessories(tools);
    if (models.includes('ford_9in_rear')) rearAxle(tools);
    if (models.includes('mustang_interior')) cabin(tools);
    if (models.includes('mustang_front_end')) frontEnd(tools);
    if (models.includes('ford_toploader_4spd')) toploader(tools);
    if (models.includes('mustang_chassis')) chassis(tools);
    if (models.includes('351w_induction') || models.includes('autolite_4300_4v')) induction(tools);
  },
};

