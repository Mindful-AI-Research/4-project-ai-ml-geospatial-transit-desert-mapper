"""Interactive map as a single HTML file plus a local MapLibre copy (no network needed).

The map has no basemap tiles and calls no external service. It shows, per sector, the
registered-population status, the radial distance to the nearest eligible stop and the
binary service of the representative point. It never shows minutes. Geometries are
simplified for display only; analysis uses the original geometries.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np

CLASS_COLORS = {
    "served": "#2a9d8f",
    "unserved": "#e76f51",
    "undetermined": "#e9c46a",
    "registered_zero": "#6b7280",
    "missing": "#a78bfa",
}


def build_map(
    metrics_gpkg: str | Path,
    layer: str,
    out_html: str | Path,
    default_lang: str = "en",
    simplify_m: float = 20.0,
    parameters_used: dict[str, Any] | None = None,
) -> Path:
    import geopandas as gpd
    import shapely

    gdf = gpd.read_file(metrics_gpkg, layer=layer)
    keep = [
        "CD_SETOR", "v0001", "population_status", "dist_nearest_eligible_stop_m",
        "served_representative_point", "coverage_fraction", "n_eligible_stops_radius", "geometry",
    ]
    gdf = gdf[keep].copy()
    if simplify_m and simplify_m > 0:
        gdf["geometry"] = gdf.geometry.simplify(simplify_m, preserve_topology=True)
    gdf = gdf.to_crs(4326)
    gdf["geometry"] = shapely.set_precision(shapely.make_valid(gdf.geometry.to_numpy()), 1e-6)

    def klass(row) -> str:
        if row["population_status"] == "registered_zero":
            return "registered_zero"
        if row["population_status"] == "missing":
            return "missing"
        return {"true": "served", "false": "unserved"}.get(str(row["served_representative_point"]), "undetermined")

    gdf["klass"] = gdf.apply(klass, axis=1)
    gdf["dist_nearest_eligible_stop_m"] = (
        gdf["dist_nearest_eligible_stop_m"].replace([np.inf, -np.inf], np.nan).round(1)
    )
    gdf["coverage_fraction"] = gdf["coverage_fraction"].round(4)
    gdf = gdf.drop(columns=["served_representative_point"])
    minx, miny, maxx, maxy = (float(v) for v in gdf.total_bounds)
    payload = {
        "data": json.loads(gdf.to_json(drop_id=True)),
        "bounds": [[minx, miny], [maxx, maxy]],
        "colors": CLASS_COLORS,
        "params": parameters_used or {},
        "lang": default_lang if default_lang in ("en", "pt") else "en",
    }
    text = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    out = Path(out_html)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEMPLATE.replace("__PAYLOAD__", text), encoding="utf-8")
    return out


TEMPLATE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>FabiWay - São Paulo Transit Desert Mapper</title>
<link rel="stylesheet" href="vendor/maplibre-gl/maplibre-gl.css">
<style>
:root{--bg:#0b1118;--panel:#101923;--ink:#e3eaf1;--muted:#9fb0bf;--line:#2a3846}
@media (prefers-color-scheme: light){:root{--bg:#eef2f5;--panel:#ffffff;--ink:#14202b;--muted:#4b5d6c;--line:#c9d3dc}}
html,body{margin:0;height:100%;background:var(--bg);color:var(--ink);font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
#map{position:absolute;inset:0}
.panel{position:absolute;z-index:2;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 12px;max-width:min(380px,92vw)}
#top{top:10px;left:10px}#legend{bottom:28px;left:10px}
h1{font-size:15px;margin:0 0 4px}.note{color:var(--muted);font-size:12px;margin:6px 0 0}
.sw{display:inline-block;width:12px;height:12px;border-radius:2px;margin-right:6px;vertical-align:-1px}
button{background:transparent;color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:3px 9px;cursor:pointer}
button[aria-pressed=true]{background:var(--line)}
.maplibregl-popup-content{background:var(--panel);color:var(--ink);border:1px solid var(--line);font-size:12px}
</style></head><body>
<div id="map" role="application" aria-label="map"></div>
<div id="top" class="panel">
  <h1 id="t_title"></h1>
  <div><button id="b_en" aria-pressed="false">EN</button> <button id="b_pt" aria-pressed="false">PT</button></div>
  <p class="note" id="t_notice"></p>
  <p class="note" id="t_params"></p>
</div>
<div id="legend" class="panel"><div id="t_legend_title"></div><div id="legend_items"></div></div>
<script src="vendor/maplibre-gl/maplibre-gl.js"></script>
<script>
var P = __PAYLOAD__;
var TR = {
  en: {
    title: "São Paulo Transit Desert Mapper (FabiWay)",
    notice: "Results calculated with open data and with the parameters approved by the group, listed explicitly. Changing these parameters can change the results. This does not measure service quality and does not replace field assessment. Distances are radial (straight line), not walking routes. No minutes are shown.",
    noparams: "Parameters used: none recorded in this file.",
    params: "Parameters used",
    legend: "Binary service of the representative point",
    served: "Served", unserved: "Not served", undetermined: "Undetermined",
    registered_zero: "Registered population equal to zero", missing: "Population missing",
    sector: "Sector", pop: "Registered population (v0001)", zero: "registered population equal to zero",
    dist: "Radial distance to nearest eligible stop (m, straight line)", cov: "Territorial coverage fraction (union of influence areas)",
    nstops: "Eligible stops within the radius", na: "not available", state: "Status"
  },
  pt: {
    title: "São Paulo Transit Desert Mapper (FabiWay)",
    notice: "Resultados calculados com dados abertos e com os parâmetros aprovados pelo grupo, listados explicitamente. Mudar esses parâmetros pode mudar os resultados. Não mede a qualidade do serviço nem substitui diagnóstico de campo. As distâncias são radiais (linha reta), não rotas de caminhada. Nenhum minuto é exibido.",
    noparams: "Parâmetros usados: nenhum registrado neste arquivo.",
    params: "Parâmetros usados",
    legend: "Atendimento binário do ponto representativo",
    served: "Atendido", unserved: "Não atendido", undetermined: "Indeterminado",
    registered_zero: "População registrada igual a zero", missing: "População ausente",
    sector: "Setor", pop: "População registrada (v0001)", zero: "população registrada igual a zero",
    dist: "Distância radial até a parada elegível mais próxima (m, linha reta)", cov: "Fração de cobertura territorial (união das áreas de influência)",
    nstops: "Paradas elegíveis dentro do raio", na: "não disponível", state: "Situação"
  }
};
var lang = P.lang;
var ORDER = ["served", "unserved", "undetermined", "registered_zero", "missing"];
function t(k){ return TR[lang][k]; }
function fmt(v, digits){ return (v === null || v === undefined) ? t("na") : Number(v).toLocaleString(lang === "pt" ? "pt-BR" : "en-US", {maximumFractionDigits: digits}); }
function render(){
  document.documentElement.lang = lang === "pt" ? "pt-BR" : "en";
  document.getElementById("t_title").textContent = t("title");
  document.getElementById("t_notice").textContent = t("notice");
  var keys = Object.keys(P.params || {});
  document.getElementById("t_params").textContent = keys.length
    ? t("params") + ": " + keys.map(function(k){ return k + " = " + JSON.stringify(P.params[k]); }).join("; ")
    : t("noparams");
  document.getElementById("t_legend_title").textContent = t("legend");
  var box = document.getElementById("legend_items"); box.textContent = "";
  ORDER.forEach(function(k){
    var row = document.createElement("div");
    var sw = document.createElement("span"); sw.className = "sw"; sw.style.background = P.colors[k];
    row.appendChild(sw); row.appendChild(document.createTextNode(t(k))); box.appendChild(row);
  });
  document.getElementById("b_en").setAttribute("aria-pressed", lang === "en");
  document.getElementById("b_pt").setAttribute("aria-pressed", lang === "pt");
}
document.getElementById("b_en").onclick = function(){ lang = "en"; render(); };
document.getElementById("b_pt").onclick = function(){ lang = "pt"; render(); };
render();

var map = new maplibregl.Map({
  container: "map",
  style: {version: 8, sources: {}, layers: [{id: "bg", type: "background", paint: {"background-color": "#0b1118"}}]},
  bounds: P.bounds, fitBoundsOptions: {padding: 30}, attributionControl: false
});
map.addControl(new maplibregl.NavigationControl({showCompass: false}), "top-right");
map.on("load", function(){
  map.addSource("sectors", {type: "geojson", data: P.data});
  var match = ["match", ["get", "klass"]];
  ORDER.forEach(function(k){ match.push(k, P.colors[k]); });
  match.push("#888888");
  map.addLayer({id: "fill", type: "fill", source: "sectors", paint: {"fill-color": match, "fill-opacity": 0.8}});
  map.addLayer({id: "line", type: "line", source: "sectors", paint: {"line-color": "#0b1118", "line-width": 0.3}});
  map.on("click", "fill", function(e){
    var p = e.features[0].properties;
    var box = document.createElement("div");
    function add(label, value){
      var row = document.createElement("div"); var b = document.createElement("b");
      b.textContent = label + ": "; row.appendChild(b); row.appendChild(document.createTextNode(value)); box.appendChild(row);
    }
    add(t("sector"), String(p.CD_SETOR));
    add(t("state"), t(p.klass));
    add(t("pop"), Number(p.v0001) === 0 ? t("zero") : fmt(p.v0001, 0));
    add(t("dist"), fmt(p.dist_nearest_eligible_stop_m, 1));
    add(t("nstops"), fmt(p.n_eligible_stops_radius, 0));
    add(t("cov"), p.coverage_fraction === null || p.coverage_fraction === undefined ? t("na") : fmt(Number(p.coverage_fraction) * 100, 1) + " %");
    new maplibregl.Popup().setLngLat(e.lngLat).setDOMContent(box).addTo(map);
  });
  map.on("mouseenter", "fill", function(){ map.getCanvas().style.cursor = "pointer"; });
  map.on("mouseleave", "fill", function(){ map.getCanvas().style.cursor = ""; });
});
</script></body></html>
"""
