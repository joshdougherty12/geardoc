// How the 1969 Mustang's front end moves: the steering from its gear to the wheels, and the front brakes.
// The wheels do not roll: the car is on stands.

import { Matrix4, Mesh, type Object3D, Quaternion, Vector3 } from 'three';
import { mustangSteering, mustangSteeringPose, onSide, type Side, steeringAxis, type Vec } from '../../../sim/mustang-steering';
import type { DriveState } from '../../../sim/powertrain';
import { dim } from '../../../state/powertrain';
import type { RigTools } from '../../motion';
import { type Extra, IN, X } from '../../pieces';

const G = mustangSteering(dim);
const SIDES: readonly Side[] = ['lh', 'rh'];

/** How far each lining stands off the rotor in the model with the brake released, inches: larger than life, so that it shows. */
const PAD_GAP = 0.06;

/** Everything that turns with a spindle and is not carried in the scene by something that does. */
const ON_SPINDLE = ['spindle', 'splash_shield', 'shield_gasket', 'caliper', 'hub_rotor', 'wheel', 'grease_cap', 'grease_seal', 'inner_bearing', 'inner_cup', 'outer_bearing', 'outer_cup', 'spindle_washer', 'nut_lock', 'spindle_cotter'];
/** Where the brake hose's slack begins and ends, inches from the car's middle: the block on the apron, the eye on the caliper. */
const BRAKE_HOSE = [18.0, 23.5] as const;
/** The pump hoses lie still from the clip on the rail forward, and go with the valve at its end: inches behind the wheels' centers. */
const PUMP_HOSE = [4.3, 7.0] as const;
/** The short hoses, from the cylinder's end to the valve's: inches from the car's middle. */
const CYLINDER_HOSE = [8.4, 12.6] as const;

const metres = (v: Vec) => new Vector3(...v).multiplyScalar(IN);
const unit = (v: Vec) => new Vector3(...v);

/** The steering as it stands: worked out once for each angle of the wheel. */
let posed = NaN;
let pose = mustangSteeringPose(G, 0);
function poseOf(s: DriveState) {
  if (s.shift.steer !== posed) pose = mustangSteeringPose(G, (posed = s.shift.steer));
  return pose;
}

/** Share of the way a point has gone from `a` to `b`, eased at both ends. */
function eased(x: number, [a, b]: readonly [number, number]): number {
  const t = Math.min(Math.max((x - a) / (b - a), 0), 1);
  return t * t * (3 - 2 * t);
}

type Place = (s: DriveState, out: Matrix4) => void;

/** A hose whose two ends move apart: each vertex goes part of the way from where the one end's movement takes it to where the other's does. */
function flex(object: Object3D, toAsset: Matrix4, near: Place | null, far: Place, share: (rest: Vector3) => number): Extra {
  const p = new Vector3();
  const meshes = (object instanceof Mesh ? [object] : object.children.filter((child): child is Mesh => child instanceof Mesh && typeof child.userData.id !== 'string')).map((mesh) => {
    const fromLocal = new Matrix4().multiplyMatrices(toAsset, mesh.matrixWorld);
    const position = mesh.geometry.getAttribute('position');
    const rest = new Float32Array(position.count * 3);
    const weight = new Float32Array(position.count);
    for (let i = 0; i < position.count; i++) {
      p.fromBufferAttribute(position, i).applyMatrix4(fromLocal).toArray(rest, i * 3);
      weight[i] = share(p);
    }
    return { mesh, rest, weight, toLocal: fromLocal.invert() };
  });
  const a = new Matrix4();
  const b = new Matrix4();
  const lastA = new Matrix4();
  const lastB = new Matrix4();
  const moved = new Vector3();
  const pose = () => {
    if (a.equals(lastA) && b.equals(lastB)) return;
    lastA.copy(a);
    lastB.copy(b);
    for (const { mesh, rest, weight, toLocal } of meshes) {
      const position = mesh.geometry.getAttribute('position');
      for (let i = 0; i < position.count; i++) {
        p.fromArray(rest, i * 3);
        moved.copy(p).applyMatrix4(b);
        p.applyMatrix4(a).lerp(moved, weight[i] ?? 0).applyMatrix4(toLocal);
        position.setXYZ(i, p.x, p.y, p.z);
      }
      position.needsUpdate = true;
    }
  };
  return {
    update(s) {
      near?.(s, a);
      far(s, b);
      pose();
    },
    reset() {
      a.identity();
      b.identity();
      pose();
    },
  };
}

/** A turn about a point and a shift, as one matrix. */
function placing(pivot: Vector3, turn: (s: DriveState, q: Quaternion) => void, shift?: (s: DriveState, out: Vector3) => void): Place {
  const q = new Quaternion();
  const v = new Vector3();
  const w = new Vector3();
  const one = new Vector3(1, 1, 1);
  return (s, out) => {
    turn(s, q);
    v.copy(pivot).sub(w.copy(pivot).applyQuaternion(q));
    if (shift) {
      shift(s, w);
      v.add(w);
    }
    out.compose(v, q, one);
  };
}

function steeringGear({ spin, slide }: RigTools) {
  const column = unit(G.column);
  const sector = unit(G.sector);
  spin(['steering.flex_coupling', 'steering.gear.worm'], column, 'self', (s) => poseOf(s).worm);
  slide(['ball_nut', 'balls', 'ball_guide.1', 'ball_guide.2', 'ball_guide_clamp'].map((part) => `steering.gear.${part}`), column, (s) => poseOf(s).nut * IN);
  spin(['steering.gear.sector_shaft', 'steering.pitman_arm', 'steering.idler.arm'], sector, 'self', (s) => poseOf(s).arm);
}

/** The studs held in the arms' tapers turn with the arms: the valve's ball stud, and the nut under the idler arm's eye. */
function armStuds({ add }: RigTools) {
  const sector = unit(G.sector);
  const turn = (s: DriveState, q: Quaternion) => void q.setFromAxisAngle(sector, poseOf(s).arm);
  const under = 'steering.control_valve';
  for (const part of ['ball_stud', 'stud_nut.01']) add(`${under}.${part}`, { under, pivot: metres(G.pitmanPivot), turn });
  add('steering.idler.link_nut.01', { pivot: metres(G.idlerPivot), turn });
}

function linkage({ nodes, toAsset, add, extra }: RigTools) {
  const shift = (s: DriveState, out: Vector3) => out.set(...poseOf(s).link).multiplyScalar(IN);
  for (const id of ['steering.center_link', 'steering.control_valve']) add(id, { offset: (s, v) => void shift(s, v) });

  // Tie rods: the inner ball goes with the link, the outer one with the spindle.
  for (const side of SIDES) {
    const pivot = metres(onSide(G.tieInner, side));
    const line0 = metres(onSide(G.tieOuter, side)).sub(pivot).normalize();
    const line = new Vector3();
    const turn = (s: DriveState, q: Quaternion) => {
      const at = poseOf(s);
      line.copy(unit(at.tieOuter[side])).sub(unit(at.tieInner[side])).normalize();
      q.setFromUnitVectors(line0, line);
    };
    const under = `steering.tie_rod_${side}`;
    add(under, { pivot, turn, offset: (s, v) => void shift(s, v) });
    // The inner stud's nut stays square to the link; the outer one goes with the spindle (see corner).
    add(`${under}.inner_nut.01`, { under, offset: (s, v) => void shift(s, v) });
  }

  // Assist cylinder: its ball goes with the link, and it swings so that its rod stays in the bracket.
  const ball = metres(G.cylinderBall);
  const end = metres(G.rodEnd);
  const axis = end.clone().sub(ball).normalize();
  const line = new Vector3();
  const swing = (s: DriveState, q: Quaternion) => {
    line.copy(end).sub(metres(poseOf(s).cylinderBall)).normalize();
    q.setFromUnitVectors(axis, line);
  };
  add('steering.assist_cylinder', { pivot: ball, turn: swing, offset: (s, v) => void shift(s, v) });
  for (const part of ['rod', 'rod_nut.01', 'rod_lock_nut.01']) add(`steering.assist_cylinder.${part}`, { offset: (s, v) => v.copy(axis).multiplyScalar(poseOf(s).rodOut * IN) });
  for (const id of ['steering.cylinder_insulator_inner', 'steering.cylinder_insulator_outer']) add(id, { pivot: end, turn: swing });
  add('steering.assist_cylinder.stud_nut.01', { under: 'steering.assist_cylinder', offset: (s, v) => void shift(s, v) });

  // Hoses.
  const still = (_: DriveState, q: Quaternion) => void q.identity();
  const withLink = placing(new Vector3(), still, (s, v) => void shift(s, v));
  const withCylinder = placing(ball, swing, (s, v) => void shift(s, v));
  for (const hose of ['cylinder_hose_lower', 'cylinder_hose_upper']) {
    const id = `steering.${hose}`;
    const node = nodes.get(id);
    if (node) extra(flex(node.object, toAsset, withCylinder, withLink, (p) => eased(p.x / IN, CYLINDER_HOSE)));
    add(`${id}.valve_nut.01`, { offset: (s, v) => void shift(s, v) });
    add(`${id}.cylinder_nut.01`, { pivot: ball, turn: swing, offset: (s, v) => void shift(s, v) });
  }
  const follow = (p: Vector3) => eased(-p.z / IN, PUMP_HOSE);
  for (const hose of ['pressure_hose', 'return_hose']) {
    const id = `steering.${hose}`;
    const node = nodes.get(id);
    if (node) extra(flex(node.object, toAsset, null, withLink, follow));
    add(`${id}.valve_nut.01`, { offset: (s, v) => void shift(s, v) });
  }
}

/** The clamp that ties the two pump hoses together, part way along their slack. */
function hoseClamp({ at, add }: RigTools) {
  const id = 'steering.hose_clamp';
  const where = at(id);
  if (!where) return;
  const share = eased(-where.z / IN, PUMP_HOSE);
  add(id, { offset: (s, v) => v.set(...poseOf(s).link).multiplyScalar(IN * share) });
}

function corner({ nodes, toAsset, add, slide, extra }: RigTools, side: Side) {
  const pre = `faxle.${side}`;
  const out = side === 'lh' ? 1 : -1;
  const axis = unit(steeringAxis(G, side));
  const pivot = metres(onSide(G.lowerBall, side));
  const steer = (s: DriveState, q: Quaternion) => void q.setFromAxisAngle(axis, poseOf(s).spindle[side]);
  for (const part of ON_SPINDLE) add(`${pre}.${part}`, { pivot, turn: steer });
  add(`steering.tie_rod_${side}.outer_nut.01`, { under: `steering.tie_rod_${side}`, pivot, turn: steer });

  // Brake: the piston pushes the inner shoe out against the rotor, and the caliper slides in on its pins
  // until the outer one meets it too. The caliper is carried by the spindle, so these are along the axle.
  const outward = X.clone().multiplyScalar(out);
  const travel = (s: DriveState) => s.shift.brake * PAD_GAP * IN;
  const cal = `${pre}.caliper`;
  slide([`${pre}.pad_inner`, `${cal}.piston`], outward, travel);
  slide(
    [`${pre}.pad_outer`, `${pre}.bleeder_screw`, ...['housing', 'piston_seal', 'piston_boot', 'shoe_pin.1', 'shoe_pin.2', 'shoe_pin_clip.1', 'shoe_pin_clip.2', 'anchor_plate.locating_pin.01', 'anchor_plate.locating_pin.02'].map((part) => `${cal}.${part}`)],
    outward,
    (s) => -travel(s),
  );

  // Brake hose: one end stays on the apron, the other goes with the caliper.
  const q = new Quaternion();
  const inward = (s: DriveState, v: Vector3) => {
    steer(s, q);
    v.copy(outward).multiplyScalar(-travel(s)).applyQuaternion(q);
  };
  const hose = nodes.get(`${pre}.brake_hose`);
  if (hose) extra(flex(hose.object, toAsset, null, placing(pivot, steer, inward), (p) => eased((p.x * out) / IN, BRAKE_HOSE)));
  for (const part of ['brake_hose.bolt.01', 'brake_hose_washer.1', 'brake_hose_washer.2']) add(`${pre}.${part}`, { pivot, turn: steer, offset: inward });
}

export function frontEnd(tools: RigTools) {
  steeringGear(tools);
  armStuds(tools);
  linkage(tools);
  hoseClamp(tools);
  for (const side of SIDES) corner(tools, side);
}
