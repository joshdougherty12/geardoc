// How the 1986 F-150's models move. Axes and pivots come from the audit of the models' own origins.

import { Mesh, Matrix4, Quaternion, Vector3 } from 'three';
import { crankpin, DEG, type DriveState, pinHeight, rodLean, tappetLift, valveLift } from '../../sim/powertrain';
import { beltRatio, carb, f150Drivetrain, tcForks, TRAVEL, valveAt } from '../../sim/drivetrains/f150';
import { kingpin, steeringGeometry, type SteeringPose, steeringPose, type Vec } from '../../sim/steering';
import { dim } from '../../state/powertrain';
import type { Rig } from '../motion';
import { bend, chain, flashes, IN, localTop, ORIGIN, pieceOf, split, splitSolids, X, Y, Z } from '../pieces';

const drivetrain = f150Drivetrain(dim);
const G = drivetrain.engine;
const steering = steeringGeometry(dim, drivetrain.steering.ratio);

/** How far each pedal swings (degrees) and how far it pushes its rod (inches). Drawing estimates. */
const PEDAL = { clutch: 18, brake: 10, gas: 12, clutchRod: 1.7, brakeRod: 0.65 };
/** How far the front pads and rear shoes stand off when the brake is released, inches. Drawn larger than life so it shows. */
const BRAKE_GAP = 0.06;

/** A point given in inches, in metres. */
const inches = (v: Vec) => new Vector3(v[0], v[1], v[2]).multiplyScalar(IN);
const axisAngle = (axis: Vector3, angle: number, out: Quaternion) => out.setFromAxisAngle(axis, angle);

export const f150Rig: Rig = {
  prepare(models, find) {
    if (models.includes('300_i6')) {
      // Alternator: its fan, pulley, nut and shaft are one mesh with the stator band and a terminal stud.
      const steel = find('eng.alt.alternator');
      const mesh = steel && pieceOf(steel, 'steel_machined');
      if (mesh) split(mesh, (_x, _y, z) => z > 0.05, 'eng.alt.alternator:rotor');
    }
    if (models.includes('bw1345_tcase')) {
      // Planetary: the reduction sleeve the fork moves is drawn with the ring, planets and carrier.
      const planetary = find('tcase.planetary');
      if (planetary instanceof Mesh) split(planetary, (_x, _y, z) => z < -0.05, 'tcase.planetary:sleeve');
    }
    if (models.includes('np435_4spd')) {
      // Clutch master cylinder: the push rod, between its two mounting studs.
      const master = find('trans.clutch.master');
      const steel = master && pieceOf(master, 'steel_machined');
      if (steel) splitSolids(steel, (m) => Math.abs(m.x) < 0.2 * IN, 'trans.clutch.master:rod');
    }
    if (models.includes('dana44_ttb')) {
      // Axle shafts: drawn as one with the universal joint at the king pin and the outer shaft that steers.
      for (const [side, out] of [['lh', 1], ['rh', -1]] as const) {
        const shaft = find(`faxle.${side}.axle_shaft`);
        if (!(shaft instanceof Mesh)) continue;
        splitSolids(shaft, (m) => m.x * out > 0.1 * IN, `faxle.${side}.axle_shaft:outer`);
        splitSolids(shaft, (m) => Math.abs(m.x) <= 0.1 * IN, `faxle.${side}.axle_shaft:cross`);
      }
    }
    if (models.includes('chassis_body')) {
      const booster = find('brakes.booster');
      if (booster instanceof Mesh) splitSolids(booster, (m) => m.z < -1 * IN, 'brakes.booster:rod');
      // Intermediate shaft: the yoke on the column, the shaft, and the pot joint on the gear each turn on their own line.
      const shaft = find('steering.intermediate_shaft');
      if (shaft instanceof Mesh) {
        splitSolids(shaft, (m) => Math.hypot(m.x, m.y) < 0.12 * IN, 'steering.intermediate_shaft:pot');
        splitSolids(shaft, (m) => m.z > -27.43 * IN, 'steering.intermediate_shaft:shaft');
      }
    }
  },

  drive({ models, nodes, toAsset, at, add, addPiece, spin, slide, extra }) {
    if (models.includes('300_i6')) {
      // Crankshaft and what is bolted to it: clockwise seen from the front.
      spin(['eng.rot.crankshaft', 'eng.rot.flywheel', 'eng.front.crank_gear', 'eng.front.damper', 'eng.front.pulley'], Z, ORIGIN, (s) => -s.crank);
      // Gear to gear: the camshaft turns the other way at half speed.
      spin(['eng.cam.camshaft', 'eng.front.cam_gear'], Z, 'self', (s) => s.crank / 2);
      for (let c = 1; c <= 6; c++) {
        const pin0 = pinHeight(G, c, 0);
        slide([`eng.rot.cyl_${c}.piston`, `eng.rot.cyl_${c}.pin`, `eng.rot.cyl_${c}.rings`], Y, (s) => (pinHeight(G, c, s.crank) - pin0) * IN);
        const [x0, y0] = crankpin(G, c, 0);
        const lean0 = rodLean(G, c, 0);
        for (const id of [`eng.rot.cyl_${c}.rod`, `eng.rot.cyl_${c}.rod_cap`, `eng.rot.cyl_${c}.rod_bearing`]) {
          const z = at(id)?.z ?? 0;
          add(id, {
            pivot: new Vector3(x0 * IN, y0 * IN, z),
            turn: (s, q) => axisAngle(Z, rodLean(G, c, s.crank) - lean0, q),
            offset: (s, v) => {
              const [x, y] = crankpin(G, c, s.crank);
              v.set((x - x0) * IN, (y - y0) * IN, 0);
            },
          });
        }
      }
      const lean = new Vector3(-Math.sin(G.pushrodLean), Math.cos(G.pushrodLean), 0);
      for (let i = 1; i <= 12; i++) {
        const { kind, cylinder } = valveAt(i);
        const tappet0 = tappetLift(G, kind, cylinder, 0);
        const valve0 = valveLift(G, kind, cylinder, 0);
        const lift = (s: DriveState) => valveLift(G, kind, cylinder, s.crank) - valve0;
        slide([`eng.top.tappet.${i}`, `eng.top.pushrod.${i}`], lean, (s) => (tappetLift(G, kind, cylinder, s.crank) - tappet0) * IN);
        spin([`eng.top.rocker_${i}`], Z, 'self', (s) => lift(s) / G.valveArm);
        slide([`eng.head.${kind}_valve.${cylinder}`], Y, (s) => -lift(s) * IN);
        const spring = nodes.get(`eng.head.valve_spring.${i}`);
        const top = spring ? localTop(spring.object) : 0;
        if (top > 0) add(`eng.head.valve_spring.${i}`, { scaleY: (s) => 1 - (lift(s) * IN) / top });
      }
      // Distributor (and the intermediate shaft that drives the oil pump): half crank speed, clockwise seen from above.
      const tilt = dim('eng.layout.distributor_tilt') * DEG;
      const up = new Vector3(Math.sin(tilt), Math.cos(tilt), 0);
      const onAxis = at('eng.oil.pump_shaft');
      if (onAxis) {
        const turn = (s: DriveState, q: Quaternion) => axisAngle(up, -s.crank / 2, q);
        spin(['eng.ign.rotor', 'eng.ign.armature', 'eng.oil.pump_shaft'], up, onAxis, (s) => -s.crank / 2);
        for (const id of ['eng.ign.distributor', 'eng.tfi.distributor']) {
          const housing = nodes.get(id);
          addPiece(housing && pieceOf(housing.object, 'steel_machined'), { pivot: onAxis, turn });
        }
      }
      // Power-stroke flash in each combustion chamber.
      const rot = nodes.get('eng.rot');
      if (rot) {
        const chamber = (dim('eng.deck_height') + dim('eng.head_gasket_thickness') + 0.28) * IN;
        extra(
          flashes(rot.object, toAsset, G, { radius: 1.7 * IN, height: 0.51 * IN }, (n) => {
            const piston = at(`eng.rot.cyl_${n}.piston`);
            return piston && new Vector3(-0.3 * IN, chamber, piston.z);
          }),
        );
      }
      // Belt drive, at the drawn pulley ratios.
      const pump = at('eng.cool.pulley');
      if (pump) spin(['eng.cool.pulley', 'eng.cool.fan', 'eng.cool.fan_clutch'], Z, pump, (s) => -s.crank * beltRatio.waterPump);
      spin(['eng.ps.pulley'], Z, 'self', (s) => -s.crank * beltRatio.powerSteering);
      spin(['eng.smog.pulley'], Z, 'self', (s) => -s.crank * beltRatio.airPump);
      const alternator = nodes.get('eng.alt.alternator');
      const altAxis = at('eng.alt.alternator');
      const rotor = alternator?.object.getObjectByName('eng.alt.alternator:rotor');
      if (altAxis) addPiece(rotor, { pivot: altAxis, turn: (s, q) => axisAngle(Z, -s.crank * beltRatio.alternator, q) });
    }

    if (models.includes('carter_yfa_1bbl')) {
      // Carburetor: the plate turns on the throttle shaft's axis; the pump lifter, diaphragm and metering rod ride down together.
      const plate = at('eng.carb.throttle_plate');
      if (plate) spin(['eng.carb.throttle_plate', 'eng.carb.throttle_shaft'], X, plate, (s) => carb(s.shift.throttle).plate);
      slide(['eng.carb.pump_link', 'eng.carb.pump_diaphragm', 'eng.carb.metering_rod'], Y, (s) => -carb(s.shift.throttle).pump * IN);
    }

    if (models.includes('np435_4spd')) {
      // Clutch: the pressure plate turns with the flywheel; the disc with the input shaft.
      spin(['trans.clutch.pressure_plate'], Z, ORIGIN, (s) => -s.crank);
      spin(['trans.clutch.disc', 'trans.case.input_shaft'], Z, ORIGIN, (s) => -s.angles.input);
      // Pedal down: the slave pushes the lever's outer end back, the lever rocks on its ball stud and
      // pushes the release bearing forward. Lever arms from the model: ball 3.1 in out, slave 8.75 in out.
      const bearing = TRAVEL.releaseBearing;
      slide(['trans.clutch.release_bearing'], Z, (s) => s.shift.clutch * bearing * IN);
      const lever = at('trans.clutch.release_lever');
      if (lever) {
        const ball = lever.clone().add(new Vector3(0, 0, -0.34 * IN));
        spin(['trans.clutch.release_lever'], Y, ball, (s) => Math.atan((s.shift.clutch * bearing) / 3.1));
      }
      const slave = nodes.get('trans.clutch.slave');
      addPiece(slave && pieceOf(slave.object, 'steel_machined'), {
        offset: (s, v) => v.set(0, 0, -s.shift.clutch * bearing * ((8.75 - 3.1) / 3.1) * IN),
      });
      const master = nodes.get('trans.clutch.master');
      addPiece(master?.object.getObjectByName('trans.clutch.master:rod'), { offset: (s, v) => v.set(0, 0, s.shift.clutch * PEDAL.clutchRod * IN) });
      // Gearbox: the cluster turns the other way; the free gears turn whenever the cluster does.
      spin(['trans.case.countershaft'], Z, 'self', (s) => -s.angles.counter);
      spin(['trans.case.gear_3rd'], Z, ORIGIN, (s) => -s.angles.third);
      spin(['trans.case.gear_2nd', 'trans.case.sync_2nd'], Z, ORIGIN, (s) => -s.angles.second);
      spin(['trans.case.output_shaft'], Z, ORIGIN, (s) => -s.angles.output);
      spin(['trans.case.sync_34'], Z, ORIGIN, (s) => -s.angles.output, (s, v) => v.set(0, 0, s.shift.s34 * IN));
      spin(['trans.case.gear_1st'], Z, ORIGIN, (s) => -s.angles.output, (s, v) => v.set(0, 0, s.shift.s12 * IN));
      spin(['trans.case.idler_gear'], Z, 'self', (s) => -s.angles.idler, (s, v) => v.set(0, 0, s.shift.rev * IN));
      slide(['trans.top.fork_12', 'trans.top.rail_12', 'trans.top.gate_12', 'trans.top.fork_insert_12.1', 'trans.top.fork_insert_12.2'], Z, (s) => s.shift.s12 * IN);
      slide(['trans.top.fork_34', 'trans.top.rail_34', 'trans.top.fork_insert_34.1', 'trans.top.fork_insert_34.2'], Z, (s) => s.shift.s34 * IN);
      slide(['trans.top.rail_rev', 'trans.top.gate_rev', 'trans.top.reverse_arm'], Z, (s) => s.shift.rev * IN);
      // Shift lever: its lower end (2.30 in below the ball, as drawn) crosses to the gate, then moves the rail.
      const reach = 2.3;
      const pitch = new Quaternion();
      add('trans.shifter.lever', {
        pivot: at('trans.shifter.lever'),
        turn: (s, q) => {
          const across = Math.asin(Math.max(-1, Math.min(1, s.shift.gate / reach)));
          const along = s.shift.s12 + s.shift.s34 + s.shift.rev;
          q.setFromAxisAngle(Z, across).premultiply(pitch.setFromAxisAngle(X, -Math.asin(along / (reach * Math.cos(across)))));
        },
      });
    }

    if (models.includes('bw1345_tcase')) {
      spin(['tcase.input_shaft'], Z, ORIGIN, (s) => -s.angles.output);
      spin(['tcase.planetary'], Z, ORIGIN, (s) => -s.angles.tcCarrier);
      const planetary = nodes.get('tcase.planetary');
      addPiece(planetary?.object.getObjectByName('tcase.planetary:sleeve'), {
        pivot: ORIGIN,
        // On the planetary's own frame, which turns with the carrier: only the difference.
        turn: (s, q) => axisAngle(Z, -(s.angles.tcSleeve - s.angles.tcCarrier), q),
        offset: (s, v) => v.set(0, 0, tcForks(s.shift.tc).range * IN),
      });
      spin(['tcase.oil_pump', 'tcase.lockup_hub', 'tcase.upper_output', 'tcase.rear_yoke'], Z, ORIGIN, (s) => -s.angles.tcRear);
      spin(['tcase.lockup_collar'], Z, ORIGIN, (s) => -s.angles.tcRear, (s, v) => v.set(0, 0, tcForks(s.shift.tc).lockup * IN));
      spin(['tcase.drive_sprocket'], Z, ORIGIN, (s) => -s.angles.tcFront);
      const front = at('tcase.driven_sprocket');
      if (front) spin(['tcase.driven_sprocket', 'tcase.lower_output', 'tcase.front_yoke'], Z, front, (s) => -s.angles.tcFront);
      slide(['tcase.reduction_fork'], Z, (s) => tcForks(s.shift.tc).range * IN);
      slide(['tcase.lockup_fork'], Z, (s) => tcForks(s.shift.tc).lockup * IN);
      // Floor lever → link → shift cam. Lever swing per position is a drawing estimate.
      const leverAngle = (s: DriveState) => -s.shift.tc * 7 * DEG;
      const linkTravel = (s: DriveState) => -1.6 * Math.sin(leverAngle(s)); // the link's end, 1.6 in below the lever's pivot
      spin(['tcase.shift_lever'], X, 'self', leverAngle);
      slide(['tcase.shift_link'], Z, (s) => linkTravel(s) * IN);
      spin(['tcase.shift_cam'], X, 'self', (s) => Math.asin(linkTravel(s) / 2.4)); // the cam's pin, 2.4 in above its shaft
      const chainNode = nodes.get('tcase.chain');
      const driveCentre = at('tcase.drive_sprocket');
      if (chainNode?.object instanceof Mesh && driveCentre && front) {
        // The drive sprocket turns clockwise seen from the front.
        extra(chain(chainNode.object, toAsset, driveCentre, front, (s) => -s.angles.tcFront));
      }

    }

    if (models.includes('f150_driveshafts')) {
      // Driveshafts turn about the line through their joints.
      const shaft = (ids: string[], from: string, to: string, angle: (s: DriveState) => number) => {
        const a = at(from);
        const b = at(to);
        if (a && b) spin(ids, b.clone().sub(a).normalize(), a, angle);
      };
      shaft(['driveline.front_shaft', 'driveline.front_joint_case', 'driveline.front_joint_axle'], 'driveline.front_joint_case', 'driveline.front_joint_axle', (s) => -s.angles.tcFront);
      shaft(['driveline.rear_shaft', 'driveline.rear_joint_case', 'driveline.rear_joint_axle'], 'driveline.rear_joint_axle', 'driveline.rear_joint_case', (s) => -s.angles.tcRear);
    }

    if (models.includes('dana44_ttb')) {
      const pinion = at('faxle.diff.pinion');
      if (pinion) spin(['faxle.diff.pinion', 'faxle.diff.yoke'], Z, pinion, (s) => -s.angles.tcFront);
      const inner = ['faxle.diff.case', 'faxle.diff.ring_gear', 'faxle.diff.gear_set', 'faxle.diff.stub_shaft', 'faxle.diff.stub_snap_ring', 'faxle.lh.axle_shaft', 'faxle.rh.axle_shaft'];
      spin(inner, X, ORIGIN, (s) => s.angles.frontCarrier);

      // Steering. Everything outboard of a king pin turns with its knuckle; the wheel's own spin comes first.
      let posedFor = NaN;
      let pose = steeringPose(steering, 0);
      const poseAt = (s: DriveState) => {
        if (s.shift.steer !== posedFor) pose = steeringPose(steering, (posedFor = s.shift.steer));
        return pose;
      };
      const rolled = new Quaternion();
      for (const [side, word, out] of [['lh', 'left', 1], ['rh', 'right', -1]] as const) {
        const pre = `faxle.${side}`;
        const pin = inches(kingpin(steering, word)).divideScalar(IN);
        const centre = new Vector3(out * steering.kingpinX * IN, 0, 0);
        const steer = (s: DriveState, q: Quaternion) => axisAngle(pin, poseAt(s)[word], q);
        const carry = (names: string[], roll?: (s: DriveState) => number, push?: (s: DriveState) => number) => {
          for (const name of names)
            add(`${pre}.${name}`, {
              pivot: centre,
              turn: (s, q) => {
                steer(s, q);
                if (roll) q.multiply(rolled.setFromAxisAngle(X, roll(s)));
              },
              offset: push && ((s, v) => v.copy(X).multiplyScalar(push(s)).applyQuaternion(steer(s, rolled))),
            });
        };
        carry(['knuckle', 'spindle', 'caliper', 'bleeder_screw', 'splash_shield', 'steering_stop', 'inner_bearing', 'outer_bearing', 'grease_seal', 'shaft_seal_stack', 'upper_ball_joint', 'lower_ball_joint', 'lower_ball_joint_snap_ring']);
        const roll = side === 'lh' ? (s: DriveState) => s.angles.frontWheelLeft : (s: DriveState) => s.angles.frontWheel;
        carry(['wheel', 'hub_rotor', 'hub_body', 'lock_ring'], roll);
        // The hub dial turns a quarter turn between FREE and LOCK.
        carry(['hub_cap'], (s) => roll(s) + (s.shift.hubs * Math.PI) / 2);
        carry(['shaft_snap_ring'], (s) => s.angles.frontCarrier);
        // The brake pads stand a little off the rotor, and close on it with the pedal.
        carry(['pad_inner'], undefined, (s) => -out * (1 - s.shift.brake) * BRAKE_GAP * IN);
        carry(['pad_outer'], undefined, (s) => out * (1 - s.shift.brake) * BRAKE_GAP * IN);

        // The outer shaft's universal joint: the cross keeps its pins in both yokes.
        const shaft = nodes.get(`${pre}.axle_shaft`)?.object;
        const basis = new Matrix4();
        const [d, o, p, third] = [new Vector3(), new Vector3(), new Vector3(), new Vector3()];
        const joint = (s: DriveState) => {
          d.copy(X).applyQuaternion(steer(s, rolled)); // the outer shaft's line
          p.copy(Z).applyAxisAngle(X, s.angles.frontCarrier); // the inner yoke's pins
          o.crossVectors(p, d).normalize(); // the outer yoke's pins
        };
        addPiece(shaft?.getObjectByName(`${pre}.axle_shaft:outer`), {
          under: `${pre}.axle_shaft`,
          pivot: centre,
          turn: (s, q) => {
            joint(s);
            q.setFromRotationMatrix(basis.makeBasis(d, o, third.crossVectors(d, o)));
          },
        });
        addPiece(shaft?.getObjectByName(`${pre}.axle_shaft:cross`), {
          under: `${pre}.axle_shaft`,
          pivot: centre,
          turn: (s, q) => {
            joint(s);
            q.setFromRotationMatrix(basis.makeBasis(third.crossVectors(o, p), o, p));
          },
        });

        // The brake hose bends: its frame end stays, its caliper end goes with the knuckle.
        const hose = nodes.get(`${pre}.brake_hose`);
        if (hose) extra(bend(hose.object, toAsset, centre, (s, q) => void steer(s, q), (x) => (x * out - 18.0 * IN) / (8.0 * IN)));
        for (const id of nodes.keys()) if (id.startsWith(`${pre}.brake_hose.`) && Math.abs(at(id)?.x ?? 0) > 24 * IN) add(id, { pivot: centre, turn: steer });
      }
      // Drag link and tie rod, each held at both ends.
      const link = (ids: string[], from: (pose: SteeringPose) => Vec, to: (pose: SteeringPose) => Vec) => {
        const straight = steeringPose(steering, 0);
        const a0 = inches(from(straight));
        const line0 = inches(to(straight)).sub(a0).normalize();
        for (const id of ids)
          add(id, {
            pivot: a0,
            turn: (s, q) => q.setFromUnitVectors(line0, inches(to(poseAt(s))).sub(inches(from(poseAt(s)))).normalize()),
            offset: (s, v) => v.copy(inches(from(poseAt(s)))).sub(a0),
          });
      };
      link(['faxle.steering.drag_link', 'faxle.steering.sleeve_drag'], (each) => each.pitmanStud, (each) => each.studRight);
      link(['faxle.steering.tie_rod', 'faxle.steering.sleeve_tie'], (each) => each.tieInner, (each) => each.studLeft);
    }

    if (models.includes('ford_88_rear')) {
      const pinion = at('raxle.pinion.gear');
      if (pinion) spin(['raxle.pinion'], Z, pinion, (s) => -s.angles.tcRear);
      const carrier = ['case', 'ring_gear', 'pinion_shaft', 'pinion_gear.1', 'pinion_gear.2', 'side_gear.1', 'side_gear.2'].map((id) => `raxle.diff.${id}`);
      const ends = ['lh', 'rh'].flatMap((side) => [`raxle.${side}.axle_shaft`, `raxle.${side}.drum`, `raxle.${side}.wheel`]);
      spin([...carrier, ...ends], X, ORIGIN, (s) => s.angles.rearCarrier);
      // The shoes stand a little off the drums, and spread with the pedal.
      const spread = (s: DriveState) => (s.shift.brake * (BRAKE_GAP + 0.015) - BRAKE_GAP) * IN;
      for (const side of ['lh', 'rh']) {
        slide([`raxle.${side}.shoe_primary`, `raxle.${side}.cylinder_link.1`], Z, spread);
        slide([`raxle.${side}.shoe_secondary`, `raxle.${side}.cylinder_link.2`], Z, (s) => -spread(s));
      }
    }

    if (models.includes('chassis_body')) {
      // Pedals swing forward about their own pivots.
      spin(['brakes.clutch_pedal'], X, 'self', (s) => -s.shift.clutch * PEDAL.clutch * DEG);
      spin(['brakes.pedal'], X, 'self', (s) => -s.shift.brake * PEDAL.brake * DEG);
      spin(['brakes.accelerator_pedal'], X, 'self', (s) => -s.shift.throttle * PEDAL.gas * DEG);
      const booster = nodes.get('brakes.booster');
      addPiece(booster?.object.getObjectByName('brakes.booster:rod'), { offset: (s, v) => v.set(0, 0, s.shift.brake * PEDAL.brakeRod * IN) });

      // Steering wheel to Pitman arm. Seen from the driver's seat, everything on the way turns the way the wheel does.
      const columnAt = at('steering.column');
      const wheelAt = at('steering.wheel');
      const potAt = at('steering.intermediate_shaft');
      const right = (s: DriveState) => -s.shift.steer;
      if (columnAt && wheelAt && potAt) {
        const column = wheelAt.clone().sub(columnAt).normalize();
        const bore = new Vector3(0, 0, -1);
        const jointAt = columnAt.clone().addScaledVector(column, -3 * IN);
        const line = jointAt.clone().sub(potAt).normalize();
        spin(['steering.wheel', 'steering.horn_pad'], column, wheelAt, right);
        spin(['steering.flex_coupling'], bore, potAt, right);
        spin(['steering.intermediate_shaft'], column, jointAt, right);
        const shaft = nodes.get('steering.intermediate_shaft')?.object;
        const under = 'steering.intermediate_shaft';
        addPiece(shaft?.getObjectByName(`${under}:shaft`), { under, pivot: jointAt, turn: (s, q) => axisAngle(line, right(s), q) });
        addPiece(shaft?.getObjectByName(`${under}:pot`), { under, pivot: potAt, turn: (s, q) => axisAngle(bore, right(s), q) });
      }
      spin(['steering.pitman_arm'], Y, 'self', (s) => steeringPose(steering, s.shift.steer).pitman);
    }
  },
};
