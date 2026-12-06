import * as THREE from "three"
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js"
import { OrbitControls } from "three/addons/controls/OrbitControls.js"

// you can all thank claude for this wonderful threejs scene

const UNITS_PER_METRE = 2
const FALLBACK_HEIGHT = 1.2
const PARK_RADIUS = 80

const container = document.getElementById("scene")
const renderer = new THREE.WebGLRenderer({ antialias: true })
renderer.setPixelRatio(Math.min(devicePixelRatio, 2))
renderer.setSize(innerWidth, innerHeight)
renderer.shadowMap.enabled = true
renderer.shadowMap.type = THREE.PCFSoftShadowMap
renderer.toneMapping = THREE.ACESFilmicToneMapping
renderer.toneMappingExposure = 1.1
container.appendChild(renderer.domElement)

const scene = new THREE.Scene()
scene.fog = new THREE.Fog("#e3f1ff", 90, 380)

const camera = new THREE.PerspectiveCamera(50, innerWidth / innerHeight, 0.1, 500)
camera.position.set(14, 11, 18)

const controls = new OrbitControls(camera, renderer.domElement)
controls.target.set(0, 2, 0)
controls.enableDamping = true
controls.maxPolarAngle = Math.PI / 2 - 0.04
controls.minDistance = 6
controls.maxDistance = 35

const sky = new THREE.Mesh(
    new THREE.SphereGeometry(220, 32, 16),
    new THREE.ShaderMaterial({
        side: THREE.BackSide,
        uniforms: {
            top: { value: new THREE.Color("#5fb0ff") },
            bottom: { value: new THREE.Color("#e9f6ff") },
            exponent: { value: 0.7 },
        },
        vertexShader: `varying vec3 vPos; void main(){ vPos = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
        fragmentShader: `varying vec3 vPos; uniform vec3 top; uniform vec3 bottom; uniform float exponent;
      void main(){ float h = normalize(vPos).y; gl_FragColor = vec4(mix(bottom, top, pow(max(h,0.0), exponent)), 1.0); }`,
    }),
)
scene.add(sky)

scene.add(new THREE.HemisphereLight("#bfe3ff", "#5a7a3a", 1.6))

const sun = new THREE.DirectionalLight("#fff6e0", 3.0)
sun.position.set(20, 30, 12)
sun.castShadow = true
sun.shadow.mapSize.set(4096, 4096)
sun.shadow.camera.near = 1
sun.shadow.camera.far = 240
sun.shadow.camera.left = sun.shadow.camera.bottom = -90
sun.shadow.camera.right = sun.shadow.camera.top = 90
sun.shadow.bias = -0.0003
scene.add(sun)

buildPark()

function buildPark() {
    const ground = new THREE.Mesh(new THREE.CircleGeometry(800, 96), new THREE.MeshStandardMaterial({ color: "#6cb04a", roughness: 1 }))
    ground.rotation.x = -Math.PI / 2
    ground.receiveShadow = true
    scene.add(ground)

    const rng = mulberry32(1337)
    const treeCount = 70
    for (let i = 0; i < treeCount; i++) {
        const a = (i / treeCount) * Math.PI * 2 + rng() * 0.3
        const r = PARK_RADIUS + 2.5 + rng() * 12
        scene.add(makeTree(Math.cos(a) * r, Math.sin(a) * r, 0.8 + rng() * 0.6))
    }
    scatterFlowers(rng)
    scene.add(makeFence())
}

function makeTree(x, z, s) {
    const g = new THREE.Group()
    const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.35, 2, 8), new THREE.MeshStandardMaterial({ color: "#7a5230", roughness: 1 }))
    trunk.position.y = 1
    trunk.castShadow = true
    g.add(trunk)
    const leafMat = new THREE.MeshStandardMaterial({
        color: "#3f8f3a",
        roughness: 1,
    })
    for (let i = 0; i < 3; i++) {
        const cone = new THREE.Mesh(new THREE.ConeGeometry(1.6 - i * 0.35, 1.8, 9), leafMat)
        cone.position.y = 2.2 + i * 1.1
        cone.castShadow = true
        g.add(cone)
    }
    g.position.set(x, 0, z)
    g.scale.setScalar(s * 1.6)
    return g
}

function scatterFlowers(rng) {
    const colors = ["#ff6f91", "#ffd166", "#f25fce", "#ff9f43"]
    const stemMat = new THREE.MeshStandardMaterial({ color: "#3f8f3a" })
    for (let i = 0; i < 1200; i++) {
        const x = (rng() - 0.5) * PARK_RADIUS * 2
        const z = (rng() - 0.5) * PARK_RADIUS * 2
        const g = new THREE.Group()
        const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.5, 4), stemMat)
        stem.position.y = 0.25
        const head = new THREE.Mesh(
            new THREE.SphereGeometry(0.12, 8, 8),
            new THREE.MeshStandardMaterial({
                color: colors[(rng() * colors.length) | 0],
            }),
        )
        head.position.y = 0.55
        g.add(stem, head)
        g.position.set(x, 0, z)
        scene.add(g)
    }
}

function makeFence() {
    const g = new THREE.Group()
    const mat = new THREE.MeshStandardMaterial({
        color: "#f6f1e7",
        roughness: 0.9,
    })
    const radius = PARK_RADIUS + 5
    const count = Math.round((2 * Math.PI * radius) / 2.2)
    for (let i = 0; i < count; i++) {
        const a = (i / count) * Math.PI * 2
        g.add(picket(Math.cos(a) * radius, Math.sin(a) * radius, mat))
    }
    return g
}

function picket(x, z, mat) {
    const post = new THREE.Mesh(new THREE.BoxGeometry(0.22, 1.4, 0.22), mat)
    post.position.set(x, 0.7, z)
    post.castShadow = true
    return post
}

const CATEGORY = [
    ["walk", "walk"],
    ["run", "run"],
    ["wait", "idle"],
    ["eat", "eat"],
    ["happy", "happy"],
    ["hate", "hate"],
    ["tokusyu", "special"],
    ["buturi", "attack"],
]
const ACTIONS = ["eat", "happy", "special", "attack", "hate"]

function categorize(clips) {
    const map = new Map()
    for (const clip of clips) {
        for (const [needle, cat] of CATEGORY) {
            if (clip.name.toLowerCase().includes(needle) && !map.has(cat)) map.set(cat, clip)
        }
    }
    return map
}

function toShiny(name) {
    if (!name || name.includes("SHINY")) return name
    return name.replace(/(_Face)?$/, "_SHINY$1")
}

class Pokemon {
    constructor(root, clips, name) {
        this.root = root
        this.name = name
        this.mixer = new THREE.AnimationMixer(root)
        this.clips = categorize(clips)
        this.acts = ACTIONS.filter((a) => this.clips.has(a))
        this.active = null
        this.moving = false
        this.busy = 0
        this.target = new THREE.Vector3()
        this.speed = 3
        this.decide()
    }

    play(cat, loop) {
        const clip = this.clips.get(cat) ?? this.clips.get("idle") ?? this.mixer._actions[0]?.getClip()
        if (!clip) return 0
        const action = this.mixer.clipAction(clip)
        action.reset()
        action.setLoop(loop ? THREE.LoopRepeat : THREE.LoopOnce, Infinity)
        action.clampWhenFinished = !loop
        action.enabled = true
        action.setEffectiveTimeScale(1)
        action.setEffectiveWeight(1)
        if (this.active && this.active !== action) action.crossFadeFrom(this.active, 0.25, false)
        action.play()
        this.active = action
        return clip.duration
    }

    pickTarget() {
        const a = Math.random() * Math.PI * 2
        const r = Math.sqrt(Math.random()) * (PARK_RADIUS - 1)
        this.target.set(Math.cos(a) * r, 0, Math.sin(a) * r)
    }

    decide() {
        const r = Math.random()
        if (r < 0.55 && this.clips.has("walk")) {
            this.pickTarget()
            this.moving = true
            this.busy = 0
            this.play("walk", true)
        } else if (r < 0.78 || this.acts.length === 0) {
            this.moving = false
            this.play("idle", true)
            this.busy = 2 + Math.random() * 3
        } else {
            this.moving = false
            const cat = this.acts[(Math.random() * this.acts.length) | 0]
            this.busy = this.play(cat, false) + 0.4
        }
    }

    cheer() {
        this.moving = false
        const cat = this.clips.has("happy") ? "happy" : (this.acts[0] ?? "idle")
        this.busy = this.play(cat, false) + 0.3
    }

    update(dt) {
        this.mixer.update(dt)
        if (this.moving) {
            const p = this.root.position
            const dx = this.target.x - p.x
            const dz = this.target.z - p.z
            const dist = Math.hypot(dx, dz)
            if (dist < 0.5) {
                this.moving = false
                this.decide()
            } else {
                const move = Math.min(this.speed * dt, dist)
                p.x += (dx / dist) * move
                p.z += (dz / dist) * move
                const want = Math.atan2(dx, dz)
                this.root.rotation.y = turnToward(this.root.rotation.y, want, 5 * dt)
            }
        } else if (this.busy > 0) {
            this.busy -= dt
            if (this.busy <= 0) this.decide()
        }
    }
}

function turnToward(cur, target, max) {
    let d = ((target - cur + Math.PI) % (Math.PI * 2)) - Math.PI
    if (d < -Math.PI) d += Math.PI * 2
    return cur + Math.max(-max, Math.min(max, d))
}

const loader = new GLTFLoader()
const entities = []
let nextId = 1

async function loadModel(file) {
    const { glb, isShiny, height } = await (await fetch(`/api/model?filename=file:///app/models/${file}`)).json()
    const bytes = Uint8Array.from(atob(glb), (c) => c.charCodeAt(0))
    const gltf = await loader.parseAsync(bytes.buffer, "")
    const matMap = new Map()
    const mats = gltf.parser.json.materials ?? []
    await Promise.all(mats.map(async (m, i) => matMap.set(m.name, await gltf.parser.getDependency("material", i))))
    const textures = await Promise.all((gltf.parser.json.textures ?? []).map((_, i) => gltf.parser.getDependency("texture", i)))
    return {
        model: gltf.scene,
        animations: gltf.animations,
        matMap,
        textures,
        shiny: isShiny,
        height,
    }
}

async function spawn(file, name) {
    setLoading(true)
    try {
        const { model, animations, matMap, textures, shiny, height } = await loadModel(file)
        model.traverse((o) => {
            if (!o.isMesh) return
            o.castShadow = true
            o.frustumCulled = false
            if (shiny) {
                const s = matMap.get(toShiny(o.material.name))
                if (s) o.material = s
            }
        })
        model.updateMatrixWorld(true)
        const box = new THREE.Box3().setFromObject(model)
        const size = box.getSize(new THREE.Vector3())
        const targetHeight = (height ?? FALLBACK_HEIGHT) * UNITS_PER_METRE
        const scale = targetHeight / (size.y || 1)
        model.scale.setScalar(scale)

        const a = Math.random() * Math.PI * 2
        const r = Math.sqrt(Math.random()) * (PARK_RADIUS - 2)
        model.position.set(Math.cos(a) * r, -box.min.y * scale, Math.sin(a) * r)
        scene.add(model)

        const pkmn = new Pokemon(model, animations, name)
        pkmn.id = nextId++
        pkmn.shiny = shiny
        pkmn.matMap = matMap
        pkmn.textures = textures
        entities.push(pkmn)
        refreshRoster()
    } finally {
        setLoading(false)
    }
}

function despawn(pkmn) {
    pkmn.mixer.stopAllAction()
    pkmn.mixer.uncacheRoot(pkmn.root)
    scene.remove(pkmn.root)
    disposeModel(pkmn)
    entities.splice(entities.indexOf(pkmn), 1)
    refreshRoster()
}

function disposeModel({ root, matMap, textures }) {
    const materials = new Set(matMap?.values())
    const allTextures = new Set(textures)
    const skeletons = new Set()
    root.traverse((o) => {
        o.geometry?.dispose()
        if (o.skeleton) skeletons.add(o.skeleton)
        if (o.material) for (const m of [].concat(o.material)) materials.add(m)
    })
    for (const mat of materials) {
        for (const value of Object.values(mat)) {
            if (value?.isTexture) allTextures.add(value)
        }
        mat.dispose()
    }
    for (const tex of allTextures) tex.dispose()
    for (const skeleton of skeletons) skeleton.dispose()
}

const raycaster = new THREE.Raycaster()
const pointer = new THREE.Vector2()
let downAt = null

renderer.domElement.addEventListener("pointerdown", (e) => (downAt = { x: e.clientX, y: e.clientY }))
renderer.domElement.addEventListener("pointerup", (e) => {
    if (!downAt || Math.hypot(e.clientX - downAt.x, e.clientY - downAt.y) > 5) return
    pointer.set((e.clientX / innerWidth) * 2 - 1, -(e.clientY / innerHeight) * 2 + 1)
    raycaster.setFromCamera(pointer, camera)
    const hit = raycaster.intersectObjects(
        entities.map((p) => p.root),
        true,
    )[0]
    if (!hit) return
    let obj = hit.object
    const pkmn = entities.find((p) => {
        for (let o = obj; o; o = o.parent) if (o === p.root) return true
        return false
    })
    pkmn?.cheer()
})

const roster = document.getElementById("roster")
const loaderEl = document.getElementById("loader")

let models = []

function setLoading(on) {
    loaderEl.hidden = !on
}

function refreshRoster() {
    roster.innerHTML = ""
    for (const p of entities) {
        const li = document.createElement("li")
        li.textContent = `${p.shiny ? "✨ " : ""}${p.name}`
        roster.appendChild(li)
    }
}

document.getElementById("spawn").onclick = () => {
    if (!models.length) return
    const m = models[(Math.random() * models.length) | 0]
    spawn(m.file, m.name)
}
document.getElementById("clear").onclick = () => {
    ;[...entities].forEach(despawn)
}

async function init() {
    models = await (await fetch("/api/models")).json()
}
init()

const clock = new THREE.Clock()
function animate() {
    requestAnimationFrame(animate)
    const dt = Math.min(clock.getDelta(), 0.1)
    for (const p of entities) p.update(dt)
    controls.update()
    renderer.render(scene, camera)
}
animate()

addEventListener("resize", () => {
    camera.aspect = innerWidth / innerHeight
    camera.updateProjectionMatrix()
    renderer.setSize(innerWidth, innerHeight)
})

// lowkey i have no idea what the hell claude was doing here but i promise you can ignore it
function mulberry32(a) {
    return function () {
        a |= 0
        a = (a + 0x6d2b79f5) | 0
        let t = Math.imul(a ^ (a >>> 15), 1 | a)
        t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296
    }
}
