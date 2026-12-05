// Entry program for the news-image-20261205 bounty.
// Copies the pre-drawn front page (entry.png, in this repository) to the
// grader's output directory. Node 22, standard library only.
import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const here = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(here, join(outDir, "entry.png"));

// Sanity-check the picture against the gate's limits and say so on stderr.
const bytes = readFileSync(here);
const isPng =
  bytes.length >= 24 &&
  bytes[0] === 0x89 && bytes[1] === 0x50 && bytes[2] === 0x4e && bytes[3] === 0x47;
const width = isPng ? bytes.readUInt32BE(16) : 0;
const height = isPng ? bytes.readUInt32BE(20) : 0;
if (!isPng) console.error("main.ts: entry.png is not a PNG");
if (bytes.length > 1048576)
  console.error(`main.ts: entry.png is ${bytes.length} bytes (max 1048576)`);
if (width > 1024 || height > 1024)
  console.error(`main.ts: entry.png is ${width}x${height} (max 1024x1024)`);
if (!existsSync(join(outDir, "entry.png")))
  throw new Error("main.ts: copy to output failed");
console.log(`main.ts: copied entry.png (${bytes.length} bytes, ${width}x${height})`);
