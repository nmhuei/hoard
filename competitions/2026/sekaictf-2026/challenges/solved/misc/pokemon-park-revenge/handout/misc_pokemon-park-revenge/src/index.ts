import { Elysia, t } from "elysia"
import { readdir, unlink } from "node:fs/promises"
import { resolve, join, normalize } from "node:path"
import { tmpdir } from "node:os"
import { randomUUID } from "node:crypto"
import convert from "fbx2gltf"
import { POKEDEX } from "./utils"

const ROOT = resolve(import.meta.dir, "..")
const MODELS_DIR = join(ROOT, "models")
const PUBLIC_DIR = join(ROOT, "public")
const THREE_DIR = join(ROOT, "node_modules", "three")

function dexOf(file: string) {
    return file.match(/pm(\d{4})/)?.[1]
}

function prettyName(file: string) {
    const dex = dexOf(file)
    return dex ? (POKEDEX[dex]?.name ?? `pokemon #${parseInt(dex, 10)}`) : file
}

async function listModels() {
    const files = (await readdir(MODELS_DIR)).filter((f) => f.endsWith(".glb") || f.endsWith(".fbx")).sort()
    return files.map((file) => ({ file, name: prettyName(file) }))
}

function safePath(baseDir: string, rel: string) {
    const target = normalize(join(baseDir, decodeURIComponent(rel)))
    // clueless.jpg
    if (target !== baseDir && !target.startsWith(baseDir + "/")) return null
    return target
}

async function loadModel(path: string) {
    let filename = decodeURIComponent(path).split("file://").pop()
    if (!filename) {
        throw new Error("invalid model name")
    }
    filename = normalize(filename)
    if (!filename.startsWith(MODELS_DIR) || !Bun.file(filename).exists()) {
        throw new Error("invalid model path")
    }
    try {
        let file = await fetch(path)
        return await file.bytes()
    } catch {
        throw new Error("failed to load model")
    }
}

async function serveFrom(baseDir: string, rel: string) {
    const target = safePath(baseDir, rel)
    if (!target) return new Response("forbidden", { status: 403 })
    const file = Bun.file(target)
    if (!(await file.exists())) return new Response("not found", { status: 404 })
    return file
}

async function toGlb(input: Buffer) {
    if (input.toString("utf8", 0, 4) === "glTF") return input
    // some of our models are still in an old legacy format
    // sadly they don't have any animations :(
    if (input.toString("utf8", 0, 18) === "Kaydara FBX Binary") {
        const id = randomUUID()
        const src = join(tmpdir(), `${id}.fbx`)
        const out = join(tmpdir(), `${id}.glb`)
        try {
            await Bun.write(src, input)
            await convert(src, out)
            return Buffer.from(await Bun.file(out).arrayBuffer())
        } finally {
            await unlink(src).catch(() => {})
            await unlink(out).catch(() => {})
        }
    }
    throw new Error("unsupported model format")
}

const app = new Elysia()
    .get("/", () => Bun.file(join(PUBLIC_DIR, "index.html")))
    .get("/api/models", () => listModels())
    .get(
        "/api/model",
        async ({ query, set }) => {
            try {
                const input = await loadModel(query.filename)
                const glb = (await toGlb(Buffer.from(input))).toString("base64")
                const height = POKEDEX[dexOf(query.filename) ?? ""]?.height
                return { glb, isShiny: Math.random() < 1 / 16, height }
            } catch (err) {
                console.error(`failed to load ${query.filename}:`, err)
                set.status = 500
                return "failed to load meowdel"
            }
        },
        { query: t.Object({ filename: t.String() }) },
    )
    .get("/vendor/*", ({ params }) => serveFrom(THREE_DIR, params["*"]))
    .get("/*", ({ params }) => serveFrom(PUBLIC_DIR, params["*"]))
    .listen(Number(process.env.PORT) || 3000)

console.log(`meowing on port ${app.server?.port}`)
