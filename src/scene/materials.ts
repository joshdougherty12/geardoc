import { Color, type Material, MeshBasicMaterial, MeshStandardMaterial, ShaderMaterial } from 'three';

// Highlight colours read on both the light and the dark background, and stay
// distinct from the palette's metal greys, the cast-iron blue and the wire colours.
export const SELECTED = new MeshStandardMaterial({ color: '#ff9f1c', emissive: '#c25e00', emissiveIntensity: 0.55, metalness: 0.2, roughness: 0.45 });
export const GROUP = new MeshStandardMaterial({ color: '#35c2b3', emissive: '#0b6f66', emissiveIntensity: 0.5, metalness: 0.2, roughness: 0.45 });
export const TARGET = new MeshStandardMaterial({ color: '#ffd23f', emissive: '#a07800', emissiveIntensity: 0.45, metalness: 0.15, roughness: 0.5 });
export const NEXT = new MeshStandardMaterial({ color: '#ff3d6e', emissive: '#b0002f', emissiveIntensity: 0.7, metalness: 0.1, roughness: 0.4 });

/**
 * Surrounding parts under X-ray and the circuit tracer: present, but out of the way. A part is at
 * 10% where its surface turns edge-on and fainter where it faces the viewer, so a truck's worth of
 * parts behind one another reads as outlines instead of building up into fog.
 */
export const GHOST = new ShaderMaterial({
  uniforms: { color: { value: new Color('#8aa2b3') } },
  vertexShader: `
    varying vec3 vNormal;
    varying vec3 vToEye;
    void main() {
      vec4 seen = modelViewMatrix * vec4(position, 1.0);
      vNormal = normalMatrix * normal;
      vToEye = -seen.xyz;
      gl_Position = projectionMatrix * seen;
    }`,
  fragmentShader: `
    uniform vec3 color;
    varying vec3 vNormal;
    varying vec3 vToEye;
    void main() {
      float rim = 1.0 - abs(dot(normalize(vNormal), normalize(vToEye)));
      gl_FragColor = vec4(color, 0.015 + 0.085 * rim * rim);
      #include <colorspace_fragment>
    }`,
  transparent: true,
  depthWrite: false,
});
/** A part of a reassembly step that is still off, drawn where it goes. */
export const GHOST_TARGET = new MeshBasicMaterial({ color: '#ffb000', transparent: true, opacity: 0.4, depthWrite: false });
export const GHOST_NEXT = new MeshBasicMaterial({ color: '#ff3d6e', transparent: true, opacity: 0.75, depthWrite: false });
/** The own meshes of the assemblies above a part on the workbench: not drawn, children still are. */
export const HIDDEN = new MeshBasicMaterial({ visible: false });

const lit = new WeakMap<Material, Material>();

/** The same material, glowing in its own colour: a wire with power in it. */
export function liveOf(material: Material): Material {
  let glow = lit.get(material);
  if (!glow) {
    glow = material.clone();
    if (glow instanceof MeshStandardMaterial) {
      glow.emissive.copy(glow.color).lerp(AMBER, 0.6);
      glow.emissiveIntensity = 0.9;
    }
    lit.set(material, glow);
  }
  return glow;
}

const AMBER = new Color('#ff9f1c');

export type MeshLook = 'normal' | 'ghost' | 'hidden' | 'ghost-target';

/** How each mesh is drawn now; the pick handler skips ghosts and hidden meshes. */
export const meshLook = new WeakMap<object, MeshLook>();

export const originals = new WeakMap<object, Material | Material[]>();
