// Type Omega structure viewer: a megastructure from data/megas/<id>.{json,bin} with its real block textures,
// built layer by layer, moving parts turning on their tracks, and the star/fields/beams drawn as light.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const loader = new THREE.TextureLoader();
const texCache = new Map();

function texture(path) {
  if (!path) return null;
  if (!texCache.has(path)) {
    const t = loader.load(path);
    t.magFilter = THREE.NearestFilter;
    t.minFilter = THREE.NearestMipmapLinearFilter;
    t.colorSpace = THREE.SRGBColorSpace;
    texCache.set(path, t);
  }
  return texCache.get(path);
}

async function loadMega(base, id) {
  const meta = await (await fetch(`${base}data/megas/${id}.json`)).json();
  const res = await fetch(`${base}data/megas/${id}.bin`);
  const raw = await new Response(res.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  return { meta, grid: new Uint8Array(raw) };
}

function blackbody(k) {
  // Rough star colour by temperature (K).
  const t = Math.min(Math.max(k, 2000), 30000) / 100;
  const r = t <= 66 ? 255 : 329.7 * Math.pow(t - 60, -0.133);
  const g = t <= 66 ? 99.47 * Math.log(t) - 161.1 : 288.1 * Math.pow(t - 60, -0.0755);
  const b = t >= 66 ? 255 : t <= 19 ? 0 : 138.5 * Math.log(t - 10) - 305;
  return new THREE.Color(Math.min(r, 255) / 255, Math.min(Math.max(g, 0), 255) / 255, Math.min(Math.max(b, 0), 255) / 255);
}

const starMat = (col) => new THREE.ShaderMaterial({
  uniforms: { time: { value: 0 }, col: { value: col } },
  vertexShader: `varying vec3 n; varying vec3 p; void main(){ n = normalize(normalMatrix*normal); p = position;
    gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform float time; uniform vec3 col; varying vec3 n; varying vec3 p;
    float h(vec3 q){ return fract(sin(dot(q, vec3(12.9,78.2,37.7)))*43758.5); }
    float nz(vec3 q){ vec3 i=floor(q), f=fract(q); f=f*f*(3.-2.*f);
      return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),
                 mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z); }
    void main(){ float mu = abs(n.z); float limb = 1. - .6*(1.-mu) - .2*(1.-mu)*(1.-mu);
      vec3 q = normalize(p)*6.; float g = nz(q + vec3(time*.2)) * .6 + nz(q*2.3 - vec3(time*.35)) * .4;
      vec3 c = mix(col*vec3(1.,.55,.35), col, pow(mu,.3)) * limb * (.78 + .35*g);
      c = mix(c, vec3(1.,.97,.88), pow(mu,2.)*.45); gl_FragColor = vec4(c*1.25, 1.); }`,
});

const glowMat = (col, strength) => new THREE.ShaderMaterial({
  uniforms: { col: { value: col }, s: { value: strength } },
  transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  vertexShader: `varying vec2 v; void main(){ v = uv*2.-1.; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform vec3 col; uniform float s; varying vec2 v; void main(){ float r = length(v);
    float a = pow(max(1.-r,0.), 2.2) * s; gl_FragColor = vec4(col*a, a); }`,
});

const fieldMat = (col, hexes) => new THREE.ShaderMaterial({
  uniforms: { time: { value: 0 }, col: { value: col }, hx: { value: hexes } },
  transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  vertexShader: `varying vec3 n; varying vec3 p; void main(){ n = normalize(normalMatrix*normal); p = normalize(position);
    gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform float time; uniform vec3 col; uniform float hx; varying vec3 n; varying vec3 p;
    float hexEdge(vec2 q){ q = abs(q); return max(dot(q, normalize(vec2(1.,1.732))), q.x); }
    vec2 cell(vec2 q){ vec2 r = vec2(1.,1.732), h = r*.5; vec2 a = mod(q,r)-h, b = mod(q-h,r)-h;
      return dot(a,a) < dot(b,b) ? a : b; }
    void main(){ vec3 w = abs(p); w /= (w.x+w.y+w.z);
      float e = hexEdge(cell(p.yz*hx))*w.x + hexEdge(cell(p.zx*hx))*w.y + hexEdge(cell(p.xy*hx))*w.z;
      float line = smoothstep(.40,.49,e); float rim = pow(1.-abs(n.z), 2.5);
      float pulse = .5+.5*sin(time*1.3 + p.y*6.);
      float a = (line*(.35+.9*rim) + rim*.35 + .05) * (.75+.25*pulse);
      gl_FragColor = vec4(col*a, a); }`,
});

/** Mounts a viewer in `el`; returns { dispose }. Options: id, base, build (animate building), spin. */
export async function mountViewer(el, opts) {
  const base = opts.base ?? './';
  const { meta, grid } = await loadMega(base, opts.id);
  const [nx, ny, nz] = meta.size;
  const [px, py, pz] = meta.pivot;
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  el.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  const radius = Math.sqrt(nx * nx + ny * ny + nz * nz) / 2;
  const camera = new THREE.PerspectiveCamera(35, 1, 0.5, radius * 20);
  camera.position.set(radius * 1.6, radius * 0.9, radius * 1.9);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.autoRotate = opts.spin ?? true;
  controls.autoRotateSpeed = 0.35;
  controls.enablePan = false;
  controls.minDistance = radius * 0.5;
  controls.maxDistance = radius * 4;
  scene.add(new THREE.HemisphereLight(0xdfe8ff, 0x20242c, 1.4));
  const sun = new THREE.DirectionalLight(0xffffff, 1.6);
  sun.position.set(1, 2, 1.4);
  scene.add(sun);

  // Root: grid coordinates centred on the pivot.
  const root = new THREE.Group();
  scene.add(root);
  const groups = new Map(); // track -> group turning about the pivot
  const groupFor = (track) => {
    const key = track ?? '';
    if (!groups.has(key)) { const g = new THREE.Group(); root.add(g); groups.set(key, g); }
    return groups.get(key);
  };

  // Instances per palette entry; cells with all six neighbours filled are skipped.
  const at = (x, y, z) => (x < 0 || y < 0 || z < 0 || x >= nx || y >= ny || z >= nz) ? 0 : grid[(z * ny + y) * nx + x];
  const cells = meta.palette.map(() => []);
  for (let z = 0; z < nz; z++) for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) {
    const v = grid[(z * ny + y) * nx + x];
    if (!v) continue;
    if (at(x + 1, y, z) && at(x - 1, y, z) && at(x, y + 1, z) && at(x, y - 1, z) && at(x, y, z + 1) && at(x, y, z - 1)) continue;
    cells[v - 1].push(x, y, z);
  }
  const box = new THREE.BoxGeometry(1, 1, 1);
  const meshes = [];
  const m4 = new THREE.Matrix4();
  meta.palette.forEach((p, i) => {
    const list = cells[i];
    const n = list.length / 3;
    if (!n) return;
    const light = p.kind === 'light';
    const mat = new THREE.MeshStandardMaterial({
      map: texture(p.texture ? base + p.texture : null), color: p.tint ?? 0xffffff, roughness: 0.85, metalness: 0.15,
      emissive: light ? 0xffffff : 0x000000, emissiveMap: light ? texture(p.texture ? base + p.texture : null) : null,
      emissiveIntensity: light ? 0.9 : 0,
    });
    const mesh = new THREE.InstancedMesh(box, mat, n);
    // Sorted bottom-up so the build animation can grow the count.
    const order = [...Array(n).keys()].sort((a, b) => list[a * 3 + 1] - list[b * 3 + 1]);
    order.forEach((src, dst) => {
      m4.makeTranslation(list[src * 3] + 0.5 - px, list[src * 3 + 1] + 0.5 - py, list[src * 3 + 2] + 0.5 - pz);
      mesh.setMatrixAt(dst, m4);
    });
    mesh.userData.ys = order.map((src) => list[src * 3 + 1]);
    groupFor(p.track).add(mesh);
    meshes.push(mesh);
  });

  // Effects.
  const timed = [];
  for (const e of meta.effects ?? []) {
    const a = e.a ?? [px, py, pz];
    const pos = new THREE.Vector3(a[0] - px, a[1] - py, a[2] - pz);
    const r = e.r0 ?? 4;
    if (e.type === 'star') {
      const col = blackbody(e.temp ?? 5800);
      const star = new THREE.Mesh(new THREE.SphereGeometry(r, 64, 48), starMat(col));
      star.position.copy(pos);
      root.add(star);
      timed.push(star.material);
      for (const [k, s] of [[3.2, 0.9], [7, 0.35]]) {
        const g = new THREE.Mesh(new THREE.PlaneGeometry(r * k, r * k), glowMat(col, s));
        g.position.copy(pos);
        g.userData.billboard = true;
        root.add(g);
      }
      const lamp = new THREE.PointLight(col, 3, radius * 3, 1);
      lamp.position.copy(pos);
      root.add(lamp);
    } else if (e.type === 'field' || e.type === 'shield' || e.type === 'energy_shell') {
      const c = e.colourA ? new THREE.Color(e.colourA[0], e.colourA[1], e.colourA[2]) : new THREE.Color(0.35, 0.75, 1);
      const f = new THREE.Mesh(new THREE.SphereGeometry(r, 64, 48), fieldMat(c, e.type === 'field' ? 4 : 3));
      f.position.copy(pos);
      root.add(f);
      timed.push(f.material);
    } else if ((e.type === 'beam' || e.type === 'jet') && e.b) {
      const b = new THREE.Vector3(e.b[0] - px, e.b[1] - py, e.b[2] - pz);
      const len = pos.distanceTo(b);
      const c = e.colourA ? new THREE.Color(e.colourA[0], e.colourA[1], e.colourA[2]) : new THREE.Color(1, 0.85, 0.6);
      const beam = new THREE.Mesh(new THREE.CylinderGeometry(Math.max(0.3, (e.r1 ?? r) * 0.35), Math.max(0.3, r * 0.35), len, 12, 1, true),
        new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: 0.55, blending: THREE.AdditiveBlending, depthWrite: false }));
      beam.position.copy(pos).lerp(b, 0.5);
      beam.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(pos).normalize());
      root.add(beam);
    }
  }

  // Tracks: quaternion samples (x, y, z, w, ...) over one period, in grid space.
  const q = new THREE.Quaternion(), qa = new THREE.Quaternion(), qb = new THREE.Quaternion();
  const turn = (g, track, seconds) => {
    const t = meta.tracks?.[track];
    if (!t || !t.samples?.length) return;
    const s = t.samples, f = ((seconds % t.period) / t.period) * s.length;
    const i = Math.floor(f) % s.length, j = (i + 1) % s.length;
    qa.set(s[i][0], s[i][1], s[i][2], s[i][3]);
    qb.set(s[j][0], s[j][1], s[j][2], s[j][3]);
    g.quaternion.copy(q.slerpQuaternions(qa, qb, f - Math.floor(f)));
  };

  const buildSeconds = opts.build ? 6 : 0;
  const start = performance.now();
  let raf = 0;
  const resize = () => {
    const w = el.clientWidth, h = el.clientHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / Math.max(1, h);
    camera.updateProjectionMatrix();
  };
  const ro = new ResizeObserver(resize);
  ro.observe(el);
  resize();
  const frame = () => {
    const sec = (performance.now() - start) / 1000;
    if (buildSeconds) {
      const level = Math.min(1, sec / buildSeconds) * ny;
      for (const m of meshes) {
        const ys = m.userData.ys;
        let n = m.userData.shown ?? 0;
        while (n < ys.length && ys[n] <= level) n++;
        m.userData.shown = n;
        m.count = n;
      }
      root.children.forEach((c) => { if (!(c instanceof THREE.Group)) c.visible = sec > buildSeconds * 0.6; });
    }
    for (const [track, g] of groups) if (track) turn(g, track, sec);
    for (const m of timed) m.uniforms.time.value = sec;
    root.traverse((o) => { if (o.userData.billboard) o.quaternion.copy(camera.quaternion); });
    controls.update();
    renderer.render(scene, camera);
    raf = requestAnimationFrame(frame);
  };
  frame();
  return { meta, dispose() { cancelAnimationFrame(raf); ro.disconnect(); renderer.dispose(); el.innerHTML = ''; } };
}
