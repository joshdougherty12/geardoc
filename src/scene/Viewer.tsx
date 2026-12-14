import { AdaptiveDpr, Bounds, Grid, Html, OrbitControls, useBounds, useGLTF, useProgress } from '@react-three/drei';
import { Canvas, type ThreeEvent, useFrame, useThree } from '@react-three/fiber';
import { type RefObject, Suspense, use, useEffect, useMemo, useRef } from 'react';
import { type Group, type Mesh, NeutralToneMapping, type Object3D, MathUtils, PerspectiveCamera, Plane, PMREMGenerator, Raycaster, TOUCH, Vector2, Vector3 } from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { looseningOrder, memberId, tighteningOrder } from '../sim/model';
import { modelGroups, modelsFor, specIndex, vehicle } from '../spec';
import type { NodeExtras } from '../spec/types';
import { useMeter } from '../state/meter';
import { setWake } from '../state/powertrain';
import { useSim } from '../state/store';
import { AssetLayer, DRACO_PATH, modelUrl, type Placement } from './AssetLayer';
import { circuitNodes, type Look, useLook } from './look';
import { meshLook } from './materials';
import { atLeast, boxOf, registry, useRegistryVersion, visibleBox } from './registry';

const INCH = 0.0254;

// The neutral tone mapper keeps a part's colour close to its palette entry (the default one washes greys out).
const RENDERER = { toneMapping: NeutralToneMapping, antialias: true } as const;

/** How far above its part a component's name stands, clear of the test points on it (pixels). */
const NAME_RISE = 28;

// Every view is first seen from the front, the left side and a little above (glTF axes: +Z front, +X left).
const VIEW_FROM = new Vector3(0.62, 0.36, 0.7).normalize();

// The whole vehicle is the first thing shown, so its models start downloading with this chunk.
for (const models of modelGroups) useGLTF.preload(models.map(modelUrl), DRACO_PATH);

interface Placements {
  wheelbase: number;
  placements: Record<string, Placement>;
}

let placements: Promise<Placements> | null = null;
function loadPlacements(): Promise<Placements> {
  placements ??= fetch(`${import.meta.env.BASE_URL}models/placements.json`).then((response) => {
    if (!response.ok) throw new Error(`placements.json: ${response.status}`);
    return response.json() as Promise<{ vehicles: Record<string, Placements> }>;
  }).then(({ vehicles }) => {
    const mine = vehicles[vehicle.id];
    if (!mine) throw new Error(`placements.json has nothing for ${vehicle.id}`);
    return mine;
  });
  return placements;
}

/** Neutral studio reflections generated on the GPU: no HDR download, works offline. */
function StudioEnvironment() {
  const gl = useThree((state) => state.gl);
  const scene = useThree((state) => state.scene);
  const invalidate = useThree((state) => state.invalidate);
  useEffect(() => {
    const pmrem = new PMREMGenerator(gl);
    const target = pmrem.fromScene(new RoomEnvironment(), 0.04);
    scene.environment = target.texture;
    scene.environmentIntensity = 0.55;
    invalidate();
    return () => {
      scene.environment = null;
      target.dispose();
      pmrem.dispose();
    };
  }, [gl, scene, invalidate]);
  return null;
}

/** A flat shop floor with a painted bay, in the shop-manual palette. */
function ShopBay({ wheelbase }: { wheelbase: number }) {
  const length = wheelbase + 4.2;
  const middle = -wheelbase / 2;
  const line = 0.05;
  return (
    <group>
      <mesh rotation-x={-Math.PI / 2} position={[0, -0.003, middle]}>
        <planeGeometry args={[9, length + 4]} />
        <meshStandardMaterial color="#b9b4a6" roughness={0.95} metalness={0} />
      </mesh>
      {[-2.1, 2.1].map((x) => (
        <mesh key={x} rotation-x={-Math.PI / 2} position={[x, -0.001, middle]}>
          <planeGeometry args={[line, length]} />
          <meshBasicMaterial color="#1b3b2b" />
        </mesh>
      ))}
      {[middle - length / 2, middle + length / 2].map((z) => (
        <mesh key={z} rotation-x={-Math.PI / 2} position={[0, -0.001, z]}>
          <planeGeometry args={[4.2 + line, line]} />
          <meshBasicMaterial color="#1b3b2b" />
        </mesh>
      ))}
    </group>
  );
}

function VehicleScene({ look }: { look: Look }) {
  const data = use(loadPlacements());
  return (
    <>
      {modelGroups.map((models) => (
        <AssetLayer key={models[0]} models={models} placement={data.placements[models[0] ?? '']} look={look} />
      ))}
    </>
  );
}

/** The shop floor, taken away while the vehicle is seen through: ghosted parts do not show against it. */
function Floor() {
  const data = use(loadPlacements());
  const through = useSim((state) => state.xray || state.wiring);
  return through ? null : <ShopBay wheelbase={data.wheelbase} />;
}

/** Frames the view when it opens, and whatever the walkthrough or the panel asks to look at. */
function CameraDirector({ models, view }: { models: RefObject<Group | null>; view: string }) {
  const api = useBounds();
  const camera = useThree((state) => state.camera);
  const invalidate = useThree((state) => state.invalidate);
  // OrbitControls registers itself after the first render; framing before that leaves its target behind.
  const controls = useThree((state) => state.controls);
  const focus = useSim((state) => state.focus);

  // What was framed last, and whether the camera has been moved by hand since.
  const last = useRef<{ ids: string[] | null; moved: boolean }>({ ids: null, moved: false });
  const size = useThree((state) => state.size);

  const frame = (ids: string[] | null) => {
    const root = models.current;
    if (!root) return;
    last.current = { ids, moved: false };
    // Boxes read matrixWorld, which a moved layer (the bench offset) has not refreshed until the next render.
    root.updateWorldMatrix(true, true);
    const objects = (ids ?? []).map((id) => registry.get(id)).filter((object): object is Object3D => !!object);
    const box = objects.length > 0 ? boxOf(objects) : visibleBox(root);
    if (box.isEmpty()) return;
    // Some of its surroundings too: less on the bench, where the whole of a thing may be small.
    atLeast(box, useSim.getState().workspace.kind === 'bench' ? 0.3 : 0.6);
    const radius = box.getSize(new Vector3()).length();
    if (camera instanceof PerspectiveCamera) {
      camera.near = Math.max(radius / 300, 0.002);
      camera.far = Math.max(radius * 60, 80);
      camera.updateProjectionMatrix();
    }
    api.refresh(box).reset();
    invalidate();
  };

  // A new view: start from the front-left corner, then frame everything drawn. Not a layout effect:
  // Bounds clears what it was asked to frame in its own layout effect, which runs after this one would.
  const home = () => {
    const root = models.current;
    if (!root || !controls) return;
    root.updateWorldMatrix(true, true);
    const box = visibleBox(root);
    if (box.isEmpty()) return;
    const centre = box.getCenter(new Vector3());
    camera.position.copy(centre).addScaledVector(VIEW_FROM, box.getSize(new Vector3()).length() * 1.3);
    camera.lookAt(centre);
    frame(null);
  };
  useEffect(home, [view, controls]);

  useEffect(() => {
    if (!focus) return;
    if (focus.ids) frame(focus.ids);
    else home();
  }, [focus]);

  useEffect(() => {
    if (!controls) return;
    const moved = () => {
      last.current.moved = true;
    };
    // OrbitControls fires 'start' when a hand (mouse, finger, wheel) begins to move the camera.
    const target = controls as unknown as { addEventListener(type: 'start', fn: () => void): void; removeEventListener(type: 'start', fn: () => void): void };
    target.addEventListener('start', moved);
    return () => target.removeEventListener('start', moved);
  }, [controls]);

  // A new canvas shape (the phone's panel opened or closed, a rotated phone): fit again, unless moved by hand.
  const shape = `${size.width}x${size.height}`;
  const firstShape = useRef(shape);
  useEffect(() => {
    if (shape === firstShape.current) return;
    firstShape.current = shape;
    if (!last.current.moved) frame(last.current.ids && last.current.ids.length > 0 ? last.current.ids : null);
  }, [shape]);

  // Turning the wiring overlay on, or changing its circuits, frames what it draws.
  const wiring = useSim((state) => state.wiring);
  const circuits = useSim((state) => state.circuits);
  const traced = useRef(false);
  useEffect(() => {
    const before = traced.current;
    traced.current = wiring;
    // A walkthrough frames its own steps.
    if (!controls || useSim.getState().run) return;
    if (wiring) frame(circuitNodes(circuits));
    else if (before && !useSim.getState().selectedId) home();
  }, [wiring, circuits, controls]);
  return null;
}

/** The part of OrbitControls the pivot uses. */
interface Pivoting {
  target: Vector3;
  minDistance: number;
  maxDistance: number;
  panSpeed: number;
  domElement?: HTMLElement | null;
  addEventListener(type: 'start' | 'end', fn: () => void): void;
  removeEventListener(type: 'start' | 'end', fn: () => void): void;
}

/**
 * How long the view keeps drawing after a hand lets go (ms). The camera coasts to a stop, but OrbitControls
 * stops asking for frames once a step falls under a millimetre, which close in is still several pixels:
 * without this the rest of the coast would show as a jump at the next redraw.
 */
const COAST = 1200;

/** A wheel spins many times a second: between turns that leave the pivot where it was put, look again only this often (ms). */
const PICK_AGAIN = 400;

/**
 * How far a pan may run ahead of the pivot's own rate or fall behind it, for a grab on something much
 * nearer or farther than the pivot (the floor near the horizon, say): grabbing it should not fling the view.
 */
const GRAB_LIMITS = [0.2, 4] as const;

/** Whether this pointer, alone on the view, pans: one finger, the right button, or the left with a modifier key. */
function pans(pointer: PointerEvent): boolean {
  if (pointer.pointerType === 'touch') return true;
  const modified = pointer.ctrlKey || pointer.metaKey || pointer.shiftKey;
  return (pointer.button === 2 && !modified) || (pointer.button === 0 && modified);
}

/**
 * How the camera follows a hand, on top of OrbitControls.
 *
 * Turning and zooming go about whatever is at the middle of the view, not the middle of the model: as each
 * gesture starts, the pivot slides along the line of sight onto the first part drawn there (or the floor),
 * so nothing on screen jumps. With nothing there it keeps its distance.
 *
 * Panning grabs: the point under the finger or pointer stays under it. Close in on a small part, a drag moves
 * the view a little; zoomed out over the whole vehicle, the same drag moves it a long way.
 */
function CameraGestures({ models }: { models: RefObject<Group | null> }) {
  const camera = useThree((state) => state.camera);
  const canvas = useThree((state) => state.gl.domElement);
  const controls = useThree((state) => state.controls) as unknown as Pivoting | null;
  const invalidate = useThree((state) => state.invalidate);
  const coasting = useRef(0);
  useFrame(() => {
    if (performance.now() < coasting.current) invalidate();
  });
  useEffect(() => {
    if (!controls) return;
    const ray = new Raycaster();
    const middle = new Vector2(0, 0);
    const at = new Vector2();
    const floor = new Plane(new Vector3(0, 1, 0), 0);
    const onFloor = new Vector3();
    const forward = new Vector3();
    const placed = new Vector3(Number.NaN, 0, 0);
    let placedAt = 0;

    /** How far along the ray through a point of the view (-1 to 1 each way) the first part drawn there, or the floor, is. */
    const reach = (point: Vector2): number | undefined => {
      ray.setFromCamera(point, camera);
      // Nearer than this is cut from the picture, so it is not what the eye sees there.
      ray.near = camera instanceof PerspectiveCamera ? camera.near : 0;
      const root = models.current;
      const hit = root ? ray.intersectObject(root, true).find((each) => drawn(each.object) && !seeThrough(each.object)) : undefined;
      if (hit) return hit.distance;
      return ray.ray.intersectPlane(floor, onFloor) ? onFloor.distanceTo(ray.ray.origin) : undefined;
    };

    const pivot = () => {
      // Turning about the pivot and zooming toward it leave it on its part; only a pan (or a new framing) moves it off.
      const now = performance.now();
      if (controls.target.equals(placed) && now - placedAt < PICK_AGAIN) return;
      const distance = reach(middle);
      if (distance === undefined || distance > controls.maxDistance) return;
      controls.target.copy(ray.ray.origin).addScaledVector(ray.ray.direction, Math.max(distance, controls.minDistance));
      placed.copy(controls.target);
      placedAt = now;
    };

    // OrbitControls moves the view by the pivot's depth; scaling that by the grabbed point's depth keeps the point under the hand.
    const grab = (pointer: PointerEvent) => {
      const box = canvas.getBoundingClientRect();
      at.set(((pointer.clientX - box.left) / box.width) * 2 - 1, -((pointer.clientY - box.top) / box.height) * 2 + 1);
      const toPivot = camera.position.distanceTo(controls.target);
      const distance = reach(at);
      if (distance === undefined || toPivot <= 0) {
        controls.panSpeed = 1;
        return;
      }
      camera.getWorldDirection(forward);
      const depth = distance * ray.ray.direction.dot(forward);
      controls.panSpeed = MathUtils.clamp(depth / toPivot, GRAB_LIMITS[0], GRAB_LIMITS[1]);
    };

    // The pointers down on the view, seen before OrbitControls starts its gesture on the same event.
    const down = new Map<number, PointerEvent>();
    const area = controls.domElement ?? canvas;
    const press = (event: PointerEvent) => {
      if (!(event.target instanceof Node) || !area.contains(event.target)) return;
      if (event.isPrimary) down.clear();
      down.set(event.pointerId, event);
    };
    const release = (event: PointerEvent) => down.delete(event.pointerId);

    const start = () => {
      camera.updateMatrixWorld();
      pivot();
      const [only, ...others] = down.values();
      if (only && others.length === 0 && pans(only)) grab(only);
    };
    const end = () => {
      coasting.current = performance.now() + COAST;
      invalidate();
    };
    window.addEventListener('pointerdown', press, true);
    window.addEventListener('pointerup', release, true);
    window.addEventListener('pointercancel', release, true);
    controls.addEventListener('start', start);
    controls.addEventListener('end', end);
    return () => {
      window.removeEventListener('pointerdown', press, true);
      window.removeEventListener('pointerup', release, true);
      window.removeEventListener('pointercancel', release, true);
      controls.removeEventListener('start', start);
      controls.removeEventListener('end', end);
    };
  }, [controls, camera, canvas, models, invalidate]);
  return null;
}

/** Working-order numbers on an order-dependent group, and names on the wiring overlay's components. */
function Labels({ look }: { look: Look }) {
  const registered = useRegistryVersion();
  const labels = useMemo(() => {
    const out: { key: string; text: string; at: Vector3; tone: 'seq' | 'next' | 'part' }[] = [];
    const centre = (id: string) => {
      const object = registry.get(id);
      if (!object) return null;
      if (!look.ghosts.has(id)) for (let up: Object3D | null = object; up; up = up.parent) if (!up.visible) return null;
      const box = boxOf([object]);
      return box.isEmpty() ? null : box.getCenter(new Vector3());
    };
    if (look.sequence) {
      const { group, tighten } = look.sequence;
      (tighten ? tighteningOrder(specIndex, group) : looseningOrder(specIndex, group)).forEach((seq, i) => {
        const id = memberId(group.id, seq);
        const at = centre(id);
        if (at) out.push({ key: id, text: String(i + 1), at, tone: id === look.next ? 'next' : 'seq' });
      });
    }
    for (const component of look.labels) {
      const at = centre(component.id);
      if (at) out.push({ key: component.id, text: component.name, at, tone: 'part' });
    }
    // Placed first, kept when labels collide: the next fastener, then numbers, then components before connectors.
    const rank = (item: (typeof out)[number]) => (item.tone === 'next' ? 0 : item.tone === 'seq' ? 1 : /^C\d/.test(item.text) ? 3 : 2);
    return out.sort((a, b) => rank(a) - rank(b));
  }, [look, registered]);

  // Hide a component name that would cover a label already placed, so a crowded view stays
  // readable; zooming in spreads them out and brings the hidden ones back.
  const spans = useRef(new Map<string, HTMLSpanElement>());
  const size = useThree((state) => state.size);
  const projected = useMemo(() => new Vector3(), []);
  useFrame(({ camera }) => {
    const placed: { x0: number; y0: number; x1: number; y1: number }[] = [];
    const shown: [HTMLSpanElement, boolean][] = [];
    for (const item of labels) {
      const span = spans.current.get(item.key);
      if (!span) continue;
      projected.copy(item.at).project(camera);
      const x = ((projected.x + 1) / 2) * size.width;
      const y = ((1 - projected.y) / 2) * size.height - (item.tone === 'part' ? NAME_RISE : 0);
      const w = span.offsetWidth / 2 + 2;
      const h = span.offsetHeight / 2 + 1;
      const box = { x0: x - w, y0: y - h, x1: x + w, y1: y + h };
      // Order numbers are always shown: a missing number would read as a missing fastener.
      const clear =
        item.tone !== 'part' ||
        (projected.z < 1 && !placed.some((other) => box.x0 < other.x1 && box.x1 > other.x0 && box.y0 < other.y1 && box.y1 > other.y0));
      if (clear) placed.push(box);
      shown.push([span, clear]);
    }
    for (const [span, clear] of shown) {
      const visibility = clear ? 'visible' : 'hidden';
      if (span.style.visibility !== visibility) span.style.visibility = visibility;
    }
  });

  return (
    <>
      {labels.map((item) => (
        <Html key={item.key} position={item.at} center zIndexRange={[20, 0]} className={`label label-${item.tone}`}>
          <span
            aria-hidden="true"
            style={item.tone === 'part' ? { translate: `0 ${-NAME_RISE}px` } : undefined}
            ref={(span) => {
              if (span) spans.current.set(item.key, span);
              else spans.current.delete(item.key);
            }}
          >
            {item.text}
          </span>
        </Html>
      ))}
    </>
  );
}

/** The chosen circuits' test points: tap one (or drop a probe on it) to take a reading there. */
function TestPoints({ look }: { look: Look }) {
  const registered = useRegistryVersion();
  const wiring = useSim((state) => state.wiring);
  const circuits = useSim((state) => state.circuits);
  const red = useMeter((state) => state.red);
  const black = useMeter((state) => state.black);
  const vac = useMeter((state) => state.vac);
  const mode = useMeter((state) => state.mode);
  const touch = useMeter((state) => state.touch);
  const points = useMemo(() => {
    if (!wiring) return [];
    return vehicle.testPoints.flatMap((point) => {
      if (!point.circuits.some((each) => circuits.has(each))) return [];
      const object = registry.get(point.part);
      if (!object) return [];
      for (let up: Object3D | null = object; up; up = up.parent) if (!up.visible) return [];
      const box = boxOf([object]);
      if (box.isEmpty()) return [];
      const size = box.getSize(new Vector3());
      return [{ point, at: box.min.clone().add(size.multiply(new Vector3(...point.at))) }];
    });
  }, [wiring, circuits, registered, look]);
  return (
    <>
      {points.map(({ point, at }) => {
        const lead = mode === 'vac' ? (vac === point.id ? 'vac' : undefined) : red === point.id ? 'red' : black === point.id ? 'black' : undefined;
        return (
          <Html key={point.id} position={at} center zIndexRange={[40, 21]}>
            <button type="button" className="test-point" data-point={point.id} data-lead={lead} aria-label={point.label} onClick={() => touch(point.id)}>
              <span className="test-dot" aria-hidden="true" />
              <span className="test-name" aria-hidden="true">
                {point.label}
              </span>
            </button>
          </Html>
        );
      })}
    </>
  );
}

/** Whether a part a ray met is drawn: hidden parts still meet rays, and ghosts are see-through. */
function drawn(object: Object3D): boolean {
  const state = meshLook.get(object);
  if (state === 'ghost' || state === 'hidden') return false;
  for (let up: Object3D | null = object; up; up = up.parent) if (!up.visible) return false;
  return true;
}

/** Glass and the like: the eye goes on to what is behind it. */
function seeThrough(object: Object3D): boolean {
  const material = (object as Mesh).material;
  return (Array.isArray(material) ? material : [material]).every((each) => !!each && each.transparent && each.opacity < 0.6);
}

function Scene() {
  const look = useLook();
  const workspace = useSim((state) => state.workspace);
  const pick = useSim((state) => state.pick);
  const models = useRef<Group>(null);
  const view = workspace.kind === 'truck' ? 'truck' : `bench:${workspace.root}`;
  const benchModels = workspace.kind === 'bench' ? modelsFor(workspace.root) : undefined;

  const onClick = (event: ThreeEvent<MouseEvent>) => {
    event.stopPropagation();
    if (event.delta > 6) return; // the pointer travelled: that was an orbit, not a tap
    // Take the first part actually drawn.
    for (const hit of event.intersections) {
      if (!drawn(hit.object)) continue;
      for (let up: Object3D | null = hit.object; up; up = up.parent) {
        const extras = up.userData as Partial<NodeExtras>;
        if (typeof extras.id === 'string') {
          pick(extras.id);
          return;
        }
      }
    }
    pick(null);
  };

  return (
    <Bounds key={view} margin={1.15} maxDuration={0.7}>
      <group ref={models} onClick={onClick}>
        {workspace.kind === 'truck' ? (
          <VehicleScene look={look} />
        ) : benchModels ? (
          <AssetLayer models={benchModels} bench={workspace.root} look={look} />
        ) : null}
      </group>
      {workspace.kind === 'truck' && <Floor />}
      <Labels look={look} />
      <TestPoints look={look} />
      <CameraDirector models={models} view={view} />
      <CameraGestures models={models} />
    </Bounds>
  );
}

if (window.geardoc) window.geardoc.registry = registry;

/** Lets the live simulation's controls ask this on-demand canvas for frames. */
function LiveClock() {
  const invalidate = useThree((state) => state.invalidate);
  const get = useThree((state) => state.get);
  useEffect(() => {
    // For checking the view from the console.
    if (window.geardoc) window.geardoc.view = get;
    setWake(() => invalidate());
    invalidate();
    return () => setWake(() => {});
  }, [invalidate, get]);
  return null;
}

const TOUCHES = { ONE: TOUCH.PAN, TWO: TOUCH.DOLLY_ROTATE };

/** Download progress of the models, while there is any. */
function LoadProgress() {
  const { active, progress } = useProgress();
  if (!active) return null;
  return (
    <div className="loading">
      <label htmlFor="model-progress">Loading the 3D models</label>
      <progress id="model-progress" max={100} value={Math.round(progress)} />
    </div>
  );
}

export function Viewer({ label }: { label: string }) {
  const pick = useSim((state) => state.pick);
  return (
    <>
    <div className="viewer" role="img" aria-label={label}>
      <Canvas
        // Render only when something changes: orbiting, a pick, an animation.
        frameloop="demand"
        dpr={[1, 2]}
        performance={{ min: 0.5 }}
        gl={RENDERER}
        camera={{ fov: 38, near: 0.01, far: 200, position: [6, 3, 6] }}
        onPointerMissed={(event) => {
          if (event.type === 'click') pick(null);
        }}
      >
        <StudioEnvironment />
        <hemisphereLight args={['#ffffff', '#5b6470', 0.3]} />
        <directionalLight position={[3, 6, 4]} intensity={1.3} />
        <LiveClock />
        <Suspense fallback={null}>
          <Scene />
        </Suspense>
        <Grid
          position={[0, -0.0005, 0]}
          infiniteGrid
          cellSize={INCH * 6}
          sectionSize={INCH * 36}
          cellThickness={0.4}
          sectionThickness={0.8}
          cellColor="#6b7178"
          sectionColor="#1b3b2b"
          fadeDistance={14}
          fadeStrength={2}
        />
        {/* Lower resolution while the view moves keeps orbiting smooth on phones. */}
        <AdaptiveDpr pixelated />
        <OrbitControls
          makeDefault
          regress
          enableDamping
          dampingFactor={0.12}
          minDistance={0.05}
          maxDistance={40}
          rotateSpeed={0.75}
          // One finger pans; two pinch to zoom and drag together to turn the view.
          touches={TOUCHES}
        />
      </Canvas>
    </div>
    <LoadProgress />
    </>
  );
}
