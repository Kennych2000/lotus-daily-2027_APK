// 由網站 repo（lotus-daily-2027）的 index.html 與 data.json 產生 APP 用的 www/：
// 改用 APP 內建的裁切字型（離線可用），並避開手機狀態列與手勢列。
import { readFileSync, writeFileSync, mkdirSync, cpSync, rmSync } from "node:fs";

// 網站原始檔：預設為 site/（CI 會把 Kennych2000/lotus-daily-2027 取到這裡），可用 SITE_DIR 指定
const site = new URL((process.env.SITE_DIR || "site").replace(/\/?$/, "/"), new URL("./", import.meta.url));
const www = new URL("./www/", import.meta.url);
rmSync(www, { recursive: true, force: true });
mkdirSync(new URL("fonts/", www), { recursive: true });

let html = readFileSync(new URL("index.html", site), "utf8");
const fontLinks = /<link rel="preconnect"[^>]*>\s*<link rel="preconnect"[^>]*>\s*<link href="https:\/\/fonts\.googleapis\.com[^>]*>/;
if (!fontLinks.test(html)) throw new Error("index.html 的 Google 字型連結格式已變，請更新 build-www.mjs");
const face = (fam, file, w) => `@font-face{font-family:"${fam}";src:url(fonts/${file}) format("woff2");font-weight:${w};font-display:swap}`;
html = html.replace(fontLinks, `<style>
${face("Noto Serif TC", "NotoSerifTC-400.woff2", 400)}
${face("Noto Serif TC", "NotoSerifTC-600.woff2", 600)}
${face("Noto Serif TC", "NotoSerifTC-900.woff2", 900)}
${face("LXGW WenKai TC", "LXGWWenKaiTC-Regular.woff2", 400)}
</style>`);
html = html.replace('content="width=device-width, initial-scale=1"', 'content="width=device-width, initial-scale=1, viewport-fit=cover"');
html = html.replace("</style>\n</head>", `body{padding-top:calc(clamp(16px,3vw,40px) + env(safe-area-inset-top,0px));padding-bottom:calc(32px + env(safe-area-inset-bottom,0px))}
.card{-webkit-tap-highlight-color:transparent}
</style>
</head>`);
if (!html.includes("safe-area-inset-top")) throw new Error("無法插入安全區樣式");

writeFileSync(new URL("index.html", www), html);
cpSync(new URL("data.json", site), new URL("data.json", www));
cpSync(new URL("./fonts/", import.meta.url), new URL("fonts/", www), { recursive: true });
console.log("www/ ready");
