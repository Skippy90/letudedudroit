const tc = require("./topojson-client-3.1.0/package/dist/topojson-client.js");
const w = require("./sm/package/2026/ch-combined.json");
const m = tc.merge(w, w.objects.cantons.geometries);
const polys = (m.type === "Polygon" ? [m.coordinates] : m.coordinates).map(p => p[0]);
const d = JSON.parse(require("fs").readFileSync("cantons_ch.json")); d.pays = polys;
require("fs").writeFileSync("cantons_ch.json", JSON.stringify(d)); console.log(polys.map(p => p.length));
