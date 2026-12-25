// Shared by the house and the sections under it: loading a mascot and giving it the matte look. The files are never changed.
import * as T from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';
import { MeshoptDecoder } from './lib/meshopt_decoder.module.js';
import { RoomEnvironment } from './lib/RoomEnvironment.js';
export const SMALL = Math.min(screen.width, screen.height) < 600;   // phones get smaller pictures
export const mascot = id => `models/${SMALL ? 's' : 'l'}/${id}.glb`;
export const again = f => f().catch(() => new Promise(r => setTimeout(r, 400)).then(f));
export const gltf = new GLTFLoader().setDRACOLoader(new DRACOLoader().setDecoderPath('lib/draco/')).setMeshoptDecoder(MeshoptDecoder);
export const matte = m => { if (/_fx|_glow/.test(m.name)) return; const eye = /eye/i.test(m.name); m.roughness = eye ? .3 : 1; m.roughnessMap = null; m.metalness = 0; if (m.isMeshPhysicalMaterial) { m.clearcoat = eye ? .35 : 0; m.sheen = 0; m.specularIntensity = eye ? .8 : .25; } m.needsUpdate = true; };
export function light(gl, scene, blur = .05) {
  gl.toneMapping = T.NeutralToneMapping; const pm = new T.PMREMGenerator(gl); scene.environment = pm.fromScene(new RoomEnvironment(), blur).texture; scene.environmentIntensity = .5;
  const key = new T.DirectionalLight('#ffeedd', 2.0); key.position.set(-6, 9, 11); scene.add(key, new T.HemisphereLight('#ffffff', '#ffe6cf', 1.1));
}
