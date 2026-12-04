const tc = require("./topojson-client-3.1.0/package/dist/topojson-client.js");
const w = require("./sm/package/2026/ch-combined.json");
console.log(Object.keys(w.objects), JSON.stringify(w.transform||null).slice(0,100), JSON.stringify(w.objects.cantons.geometries[0].properties||w.objects.cantons.geometries[0].id));
const g = tc.feature(w, w.objects.cantons); const out = {};
for (const f of g.features) {
  const polys = f.geometry.type === "Polygon" ? [f.geometry.coordinates] : f.geometry.coordinates;
  out[f.id] = {nom: (f.properties||{}).name, polys: polys.map(p => p[0])};
}
const lacs = w.objects.lakes ? tc.feature(w, w.objects.lakes).features.map(f => (f.geometry.type==="Polygon"?[f.geometry.coordinates]:f.geometry.coordinates).map(p=>p[0])).flat() : [];
require("fs").writeFileSync("cantons_ch.json", JSON.stringify({cantons: out, lacs}));
console.log(Object.entries(out).map(([k,v]) => k+":"+v.nom+":"+v.polys.map(p=>p.length).join(",")).join(" | ")); console.log("lacs", lacs.length, JSON.stringify(out[Object.keys(out)[0]].polys[0].slice(0,2)));
