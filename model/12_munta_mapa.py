"""12 · Mapa v6 (model v4.7). Parteix de la versió publicada del mapa (mapa/base.html),
hi posa les dades de 09_dades_mapa.py i hi afegeix: capítols per triar (portada, índex, barra de progrés), consum per habitant,
cascada de fluxos i diagrama de flux (mapa/live_add.js). Sortida: docs/index.html"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
M = os.path.join(ROOT, "mapa"); W = os.path.join(M, "intermedis")
s = open(os.path.join(M, "base.html"), encoding="utf-8").read()
data = open(os.path.join(W, "data.json"), encoding="utf-8").read()
add = open(os.path.join(M, "live_add.js"), encoding="utf-8").read()
add = add.replace("/*REFINERIA*/null", open(os.path.join(W, "refineria.json"), encoding="utf-8").read())
a = s.find("const DATA=") + len("const DATA="); _, end = json.JSONDecoder().raw_decode(s[a:]); s = s[:a] + data + s[a + end:]
def rep(old, new, count=1):
    global s
    n = s.count(old); assert n == count, (n, old[:90]); s = s.replace(old, new)
# HTML
rep('<div class="seg" id="c-metric" aria-labelledby="l-me"><button data-v="aut">Generació / consum</button><button data-v="bal">Balanç en GWh</button><button data-v="pc">Per habitant</button></div></div>',
    '<div class="seg" id="c-metric" aria-labelledby="l-me"><button data-v="aut">Generació / consum</button><button data-v="bal">Balanç en GWh</button><button data-v="pc">Balanç per habitant</button><button data-v="cpc">Consum per habitant</button></div></div>\n    <div class="ctl"><label id="l-et">Habitants</label>\n     <div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><div class="seg" id="c-etca" aria-labelledby="l-et"><button data-v="0">Residents</button><button data-v="1">Amb turistes (ETCA)</button></div><span class="hint">Només per al consum per habitant.</span></div></div>')
rep('<div class="seg" id="c-fl" aria-labelledby="l-fl"><button data-v="sel">Només de la comarca triada</button><button data-v="all">Tots</button></div>',
    '<div class="seg" id="c-fl" aria-labelledby="l-fl"><button data-v="sel">Només de la comarca triada</button><button data-v="all">Tots</button><button data-v="casc">En cascada (2050)</button></div>')
rep('<span>Índex</span>', '<span>Capítols</span>')
rep('<div class="cv-acts"><span>dependència</span><span>sortida</span><span>interdependència</span><span>emancipació</span></div>', '${coverChaps()}')
rep("Versió 4.4 (25 de novembre de 2026), sobre la 4.1 auditada; revisió de l'auditoria el 2 de desembre.", "Versió 4.7 (30 de desembre de 2026), sobre la 4.1 auditada.")
rep("Al gas industrial es resta el de cogeneració, que el Balanç compta com a transformació.", "Al gas industrial es resta el de cogeneració, que el Balanç compta com a transformació; també el de les dues plantes de purins amb cogeneració de Juneda, que es declarava com a serveis.")
rep("Tanca: Tarragonès −9,6 TWh; Catalunya +13,3 TWh", "Tanca: Tarragonès −9,5 TWh; Catalunya +13,3 TWh")
rep("Tarragonès −18,5 TWh; Catalunya uns +4 TWh", "Tarragonès −18,4 TWh; Catalunya uns +4 TWh")
rep("{l:'1',v:8.5},{l:'2',v:24.7},{l:'3',v:33.7},{l:'4 o més',v:33.1}", "{l:'1',v:N.H.bydist['1']*100},{l:'2',v:N.H.bydist['2']*100},{l:'3',v:N.H.bydist['3']*100},{l:'4 o més',v:N.H.bydist['4']*100}", 2)
rep('<script src="https://cdnjs.cloudflare.com', '<div id="skdlg" class="dlg" hidden role="dialog" aria-modal="true" aria-labelledby="sk-t"><div class="dlg-in"><div class="dlg-h"><h3 id="sk-t"></h3><button class="btn" id="sk-x"><svg class="ico"><use href="#i-tancar"/></svg>Tanca</button></div><div class="dlg-b" id="sk-b"></div><p class="dlg-n" id="sk-n"></p></div></div>\n<script src="https://cdnjs.cloudflare.com')
css = """
/* v6 · capítols */
.cv-ch{margin:22px 0 4px;max-width:640px}
.cv-ch-h{font-family:var(--futurs-font-mono);font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:rgba(255,255,255,.65);margin-bottom:8px}
.cv-ch-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0;border-top:1px solid rgba(255,255,255,.3)}
.cv-ch-g button{display:grid;grid-template-columns:34px 1fr;gap:8px;align-items:start;text-align:left;background:transparent;border:0;border-bottom:1px solid rgba(255,255,255,.2);color:var(--futurs-paper);padding:10px 10px 10px 0;cursor:pointer;min-height:56px}
.cv-ch-g button b{font-family:var(--futurs-font-display);font-weight:400;font-style:italic;font-size:26px;line-height:1;color:var(--futurs-transitar)}
.cv-ch-g button span{font-size:16px;line-height:1.25}
.cv-ch-g button i{display:block;font-style:normal;font-family:var(--futurs-font-mono);font-size:10.5px;letter-spacing:.04em;text-transform:uppercase;color:rgba(255,255,255,.55);margin-top:3px}
.cv-ch-g button.x b{color:rgba(255,255,255,.6)}
.cv-ch-g button:hover span{text-decoration:underline}
.st-prog{align-items:center}
.st-chn{background:none!important;border:0;color:var(--futurs-paper);font-family:var(--futurs-font-mono);font-size:11.5px;letter-spacing:.04em;text-transform:uppercase;white-space:nowrap;cursor:pointer;padding:4px 10px 4px 0;height:auto!important;opacity:.85}
.st-chn:hover{opacity:1;text-decoration:underline}
span.st-chn{cursor:default}
.ix-ch{border-bottom:1px solid var(--futurs-gridline);padding:4px 0 8px}
.ix-ch.on{background:linear-gradient(90deg,var(--futurs-cream),transparent)}
.ix-t{display:grid;grid-template-columns:34px 1fr;gap:6px;width:100%;text-align:left;background:none;border:0;padding:8px 0 4px;cursor:pointer;color:var(--futurs-ink)}
.ix-t b{font-family:var(--futurs-font-display);font-style:italic;font-weight:400;font-size:24px;line-height:1}
.ix-t span{font-size:17px;font-weight:600}
.ix-t i{display:block;font-style:normal;font-weight:400;font-size:13.5px;color:var(--futurs-muted)}
.ix-t:hover span{text-decoration:underline}
.ix-ch a{border-bottom:0!important;padding:4px 0!important;font-size:15px!important}
.ix-soon{display:flex;justify-content:space-between;padding:8px 0 8px 40px;color:var(--futurs-muted);border-bottom:1px solid var(--futurs-gridline);font-size:15px}
.ix-soon i{font-style:normal;font-family:var(--futurs-font-mono);font-size:11px;text-transform:uppercase;letter-spacing:.04em}
.story.nomap.light .st-body{background:var(--futurs-paper)}
.story.nomap.light .st-panel{color:var(--futurs-ink)}
.story.nomap.light .st-nav{background:var(--futurs-paper)!important}

/* v6 · catàleg de capítols */
.cat{position:fixed;inset:0;z-index:75;background:var(--futurs-ink-dark);color:var(--futurs-paper);overflow-y:auto;display:none;padding:22px var(--futurs-content-padding) 40px}
.cat.on{display:block}
.cat-top{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;max-width:1320px;margin:0 auto}
.cat-k{font-family:var(--futurs-font-mono);font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:rgba(255,255,255,.6)}
.cat-top h2{font-family:var(--futurs-font-display);font-style:italic;font-weight:400;font-size:clamp(38px,4.6vw,68px);line-height:1;margin-top:6px}
.cat .btn{border-color:rgba(255,255,255,.6);color:var(--futurs-paper);background:transparent}
.cat .btn.primary{background:var(--futurs-transitar);border-color:var(--futurs-transitar);color:var(--futurs-ink-dark)}
.cat-cont{max-width:1320px;margin:18px auto 6px;display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.cat-cont span{font-family:var(--futurs-font-mono);font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:rgba(255,255,255,.6)}
.cat-row{max-width:1320px;margin:26px auto 0}
.cat-row h3{font-family:var(--futurs-font-sans);font-size:20px;font-weight:700;margin:0 0 10px}
.cat-row h3 span{font-weight:400;font-size:14px;color:rgba(255,255,255,.55);margin-left:12px}
.cat-sc{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 4px 14px}
.cat-links{display:flex;flex-wrap:wrap;gap:8px}
.pst{flex:none;scroll-snap-align:start;width:clamp(156px,17vw,236px);display:flex;flex-direction:column;position:relative;border:0;padding:0;background:#24211c;cursor:pointer;overflow:hidden;text-align:left;color:var(--futurs-paper);transition:transform .22s,box-shadow .22s;font:inherit}
.pst:not(:disabled):hover,.pst:not(:disabled):focus-visible{transform:scale(1.045);box-shadow:0 10px 30px rgba(0,0,0,.5);z-index:2}
.pst-art{display:block;width:100%;aspect-ratio:1;flex:none;overflow:hidden}
.pst-art svg{width:100%;height:100%;display:block}

.pst-txt{padding:13px 12px 20px 14px;flex:1;display:flex;flex-direction:column;gap:4px}
.pst-n{font-family:var(--futurs-font-mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--futurs-transitar)}
.st-src .sup-ref{background:none;border:0;padding:0;margin:0;font:inherit;color:var(--futurs-ink);text-decoration:underline dotted;text-underline-offset:3px;cursor:pointer}
.st-src .sup-ref:hover,.st-src .sup-ref:focus-visible{text-decoration-style:solid}
.pst[data-pst=int]:not(.sm) .pst-t{letter-spacing:-.02em;font-size:clamp(22px,2.05vw,29px)!important}
.pst-t{font-family:var(--futurs-font-display);font-style:italic;font-size:clamp(24px,2.3vw,32px);line-height:1.02}
.pst-m{font-size:12.5px;line-height:1.35;color:rgba(255,255,255,.75);display:block;margin-top:4px;min-height:2.7em}
.pst-new{position:absolute;top:10px;left:10px;z-index:1;background:var(--futurs-transitar);color:var(--futurs-ink-dark);font-family:var(--futurs-font-mono);font-size:10.5px;letter-spacing:.04em;text-transform:uppercase;padding:3px 7px}
.pst-bar{position:absolute;left:0;right:0;bottom:0;height:4px;background:rgba(255,255,255,.2);z-index:1}.pst-bar i{display:block;height:100%;background:var(--futurs-transitar)}
.pst.soon{cursor:default}.pst.soon .pst-n{color:rgba(255,255,255,.45)}.pst.soon .pst-t{color:rgba(255,255,255,.55)}
.pst.sm{width:auto;flex:1 1 0;min-width:0}.pst.sm .pst-t{font-size:clamp(18px,1.5vw,22px)}.pst.sm .pst-txt{padding:9px 8px 12px 10px}.hb-c .hb-b{position:relative;padding-right:0}.hb-c .hb-r{padding-block:7px}.hb-c s{position:absolute;top:-14px;bottom:-14px;border-left:2px dashed var(--futurs-muted)}.hb-c em{position:relative;z-index:1;background:var(--futurs-paper);padding:0 4px}.hb-x .hb-b{height:22px}@media(max-width:900px){.hb-c .hb-r{padding-block:1px!important}.hb-c .hb-b s{top:-8px;bottom:-8px}.hb-x u{top:0!important;font-size:13px!important}}.hb-x u{position:absolute;top:8px;transform:translateX(-50%);text-decoration:none;white-space:nowrap;font-size:14px;color:var(--futurs-muted)}
.cv-pst{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.cv-all{margin-top:10px;background:none;border:0;color:rgba(255,255,255,.8);font-family:var(--futurs-font-mono);font-size:12px;letter-spacing:.04em;text-transform:uppercase;cursor:pointer;padding:6px 0}
.cv-all:hover{color:var(--futurs-transitar)}
.cd{position:fixed;inset:0;z-index:78;background:rgba(10,9,7,.7);display:none;align-items:flex-start;justify-content:center;overflow-y:auto;padding:4vh 16px}
.cd.on{display:flex}
.cd-in{background:#1d1a15;color:var(--futurs-paper);width:min(860px,100%);box-shadow:0 20px 60px rgba(0,0,0,.6)}
.cd-art{position:relative;height:min(46vh,420px);overflow:hidden}
.cd-art>svg{position:absolute;inset:0;width:100%;height:100%}
.cd-art::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#1d1a15 0%,rgba(29,26,21,.85) 40%,rgba(29,26,21,.1) 75%),linear-gradient(0deg,#1d1a15 0%,rgba(29,26,21,0) 40%)}
.cd-h{position:absolute;left:28px;bottom:24px;z-index:1;max-width:440px}
.cd-h h3{font-family:var(--futurs-font-display);font-style:italic;font-weight:400;font-size:clamp(36px,4.4vw,56px);line-height:.95;margin:6px 0 10px}
.cd-h p{margin:0 0 16px;color:rgba(255,255,255,.8);font-size:16px}
.cd .btn{border-color:rgba(255,255,255,.6);color:var(--futurs-paper);background:transparent}
.cd .btn.primary{background:var(--futurs-transitar);border-color:var(--futurs-transitar);color:var(--futurs-ink-dark)}
.cd-x{position:absolute;top:14px;right:14px;z-index:2}
.cd-ep{list-style:none;margin:0;padding:6px 20px 20px}
.cd-ep li{border-top:1px solid rgba(255,255,255,.14)}
.cd-ep button{width:100%;display:grid;grid-template-columns:48px 1fr;gap:12px;background:none;border:0;color:inherit;text-align:left;padding:14px 8px;cursor:pointer;font:inherit}
.cd-ep button:hover{background:rgba(255,255,255,.06)}
.cd-ep b{font-family:var(--futurs-font-display);font-weight:400;font-size:30px;line-height:1;color:rgba(255,255,255,.6)}
.cd-ep em{display:block;font-style:normal;font-weight:700;font-size:16.5px;margin-bottom:3px}
.cd-ep small{display:block;font-size:14px;line-height:1.4;color:rgba(255,255,255,.65)}
.cd-ep i{font-style:normal;font-family:var(--futurs-font-mono);font-size:10.5px;letter-spacing:.04em;text-transform:uppercase;padding:1px 6px;margin-left:6px;vertical-align:2px}
.cd-ep i.nw{background:var(--futurs-transitar);color:var(--futurs-ink-dark)}.cd-ep i.sn{border:1px solid rgba(255,255,255,.4);color:rgba(255,255,255,.7)}
@media(max-width:900px){.cv-pst{grid-template-columns:repeat(4,minmax(110px,1fr));overflow-x:auto}.cd-art{height:36vh}.cd-h{left:18px;right:18px}}

.calc-go{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 14px}
.st-viz{position:absolute;inset:0;z-index:5;background:var(--futurs-paper);padding:18px 20px 14px var(--futurs-content-padding);display:none;grid-template-rows:auto minmax(0,1fr) auto;gap:8px;overflow:hidden}
.story.vizon .st-viz{display:grid}.story.xmode .st-viz,.story.xmode .st-vsw{display:none}
.vz-k{font-family:var(--futurs-font-mono);font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--futurs-muted)}
.vz-h h3{font-family:var(--futurs-font-display);font-weight:400;font-size:clamp(22px,2.3vw,32px);line-height:1.05;margin:4px 0 0;padding-right:190px}
.vz-b{overflow:hidden;min-height:0}.vz-b svg{display:block;font-size:13px;font-family:var(--futurs-font-body)}
.vz-n{font-size:13px;color:var(--futurs-muted);margin:0;max-width:70ch}
.st-vsw{position:absolute;top:14px;right:18px;z-index:6;display:flex;border:1px solid var(--futurs-ink);background:var(--futurs-paper)}
.st-vsw[hidden]{display:none}
.st-vsw button{font-family:var(--futurs-font-mono);font-size:11.5px;letter-spacing:.05em;text-transform:uppercase;padding:7px 11px;border:0;background:none;color:var(--futurs-ink);cursor:pointer}
.st-vsw button[aria-pressed="true"]{background:var(--futurs-ink);color:var(--futurs-paper)}
@media (max-width:900px){.st-viz{padding:10px 10px 8px}.vz-h h3{padding-right:0;font-size:19px;margin-top:6px}.vz-n{font-size:12px}.st-vsw{top:6px;right:8px}}
body.storymode #maplab .kind,body.storymode #st-leg .kind{display:none}
body.storymode:not(.oncover) #st-explore{display:none}
.vz-tip{font-size:14px;color:var(--futurs-muted);border-left:3px solid var(--futurs-transitar);padding-left:10px}
.vz-d .ch{margin:0;border:0;padding:0}.vz-d .ch-t{display:none}.vz-b.vz-d{align-self:center}.vz-o{align-self:center;font-size:16px}@media (min-width:901px){.vz-o .ch{zoom:1.25}}.vz-o .ch{border:0;margin:0;padding:0}.vz-o .ch-t:empty{display:none}
@media (max-width:900px){.st-viz .vz-n,.st-viz .vz-h h3{display:none}.vz-b.vz-d{align-self:start}.vz-d .chips{margin:4px 0 6px;gap:4px}.vz-d .chip{font-size:11px;padding:3px 7px}.vz-o{align-self:start;font-size:13px}.vz-o .ch{zoom:.8}}.vz-d .chips{margin:6px 0 12px}
.st-big .num{white-space:nowrap}
#map text.tk{font-family:var(--futurs-font-mono);font-size:12px;font-weight:600;paint-order:stroke;stroke:var(--futurs-paper);stroke-width:4px;letter-spacing:.02em;pointer-events:none}
.lg{display:flex;gap:14px;align-items:center}.lg-t{max-width:170px;line-height:1.25}.lg-s{width:350px;max-width:100%}.pst.sm .pst-t{font-size:18px!important}
.lg-a,.lg-k{position:relative;height:15px;font-size:11.5px;line-height:15px;white-space:nowrap}.lg-a span,.lg-a b{position:absolute;padding:0 5px}.lg-a b{transform:translateX(-100%);padding:0;margin-left:6px;color:var(--futurs-ink);font-weight:600}
.lg-r{display:flex;gap:2px;height:10px}.lg-r i{flex:1}.lg-k span{position:absolute;transform:translateX(-50%)}.lg-k .ref{color:var(--futurs-ink);font-weight:700}
.lg-l{display:inline-flex;align-items:center;gap:7px}.lg-l i{display:inline-block;width:26px}
.vz-d svg{overflow:visible}.vz-b.vz-d{padding-right:14px}
@media (max-width:900px){.cv{grid-template-columns:minmax(0,1fr)!important}.cv-txt{min-width:0}
.st-leg{display:flex!important;font-size:11px;padding:0 6px;flex-wrap:nowrap;overflow:visible}.st-map{grid-template-rows:minmax(0,1fr) 44px!important}.st-map{grid-template-columns:minmax(0,1fr)!important}.st-leg{min-width:0}.cv-art{height:20vh!important}.lg{gap:8px;width:100%;min-width:0}.lg-t{flex:0 0 100px}.lg-s{flex:1 1 0;min-width:0;width:auto}.lg-a,.lg-k{font-size:10.5px}.story.vizon .st-leg{visibility:hidden}
.st-panel:not(.cover):not(.xpanel){display:flex;flex-direction:column}.st-panel:not(.cover):not(.xpanel)>.act{order:-3}.st-panel:not(.cover):not(.xpanel)>h2{order:-2}.st-panel:not(.cover):not(.xpanel)>.st-big{order:-1;margin:0 0 12px}.st-panel>*{flex-shrink:0}}
.pcc svg text{font-size:12.5px;fill:var(--futurs-ink)}.pcc svg .b{font-weight:600}.pcc svg .g{font-weight:700;fill:var(--tr-t,#0b6b48)}.pcc .pc.on{fill:var(--futurs-transitar)}.pcc .hit{cursor:crosshair}.st-panel .pcc-r{font-size:13px!important;color:var(--futurs-muted);margin:6px 0 0!important;min-height:1.4em}
@media (max-width:900px){.st-panel:not(.cover):not(.xpanel)>.pcc{order:-1;margin:0 0 12px;padding-top:8px}.pcc .ch-t{margin-bottom:4px}}
.vz-hb{align-self:start;margin-top:34px;overflow:visible!important}.vz-h h3{padding-right:0!important}.ref-ch .chips{justify-content:flex-start!important;margin:2px 0 14px}.hb{display:grid;gap:14px}.hb-r{display:grid;grid-template-columns:210px minmax(0,1fr);gap:14px;align-items:center}.hb-l b{display:block;font-weight:600;font-size:15px}.hb-l i{font-style:normal;font-size:12.5px;color:var(--futurs-muted);line-height:1.25;display:block}
.hb-b{display:flex;align-items:center;padding-right:46px}.hb-b i{height:30px;display:block;box-sizing:border-box;flex:none;max-width:100%}.hb-b em{font-style:normal;font-family:var(--futurs-font-mono);font-size:13.5px;padding-left:8px;white-space:nowrap}.hb-b u{text-decoration:none;color:var(--futurs-muted)}.gone{border:1.5px dashed var(--futurs-muted);background:transparent!important}.gone.add{border-left:0}
.hb-k{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:18px;font-size:13px;color:var(--futurs-muted)}.hb-k i{display:inline-block;width:18px;height:11px;margin-right:6px;box-sizing:border-box}
@media (max-width:900px){.hb{gap:6px}.hb-r{grid-template-columns:118px minmax(0,1fr);gap:8px}.hb-l b{font-size:12px}.hb-l i{display:none}.hb-b i{height:17px}.hb-b em{font-size:11.5px}.hb-k{font-size:10.5px;margin-top:8px;gap:2px 10px}.vz-hb{margin-top:0!important}}
.dlg{position:fixed;inset:0;background:rgba(22,20,15,.55);z-index:80;display:flex;align-items:center;justify-content:center;padding:16px}
.dlg[hidden]{display:none}
.dlg-in{background:var(--futurs-paper);max-width:1100px;width:100%;max-height:92vh;overflow:auto;padding:20px 22px}
.dlg-h{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:10px}
.dlg-h h3{font-family:var(--futurs-font-display);font-size:clamp(24px,2.6vw,34px);line-height:1;font-weight:400}
.dlg-b{overflow-x:auto}
.dlg-n{font-size:13.5px;color:var(--futurs-muted);margin:8px 0 0}
svg.sk text{font-family:var(--futurs-font-sans);font-size:13px;fill:var(--futurs-ink);paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round}
@media(max-width:900px){.cv-ch-g{grid-template-columns:1fr}.st-chn{max-width:42vw;overflow:hidden;text-overflow:ellipsis}}
"""
rep("</style>", css + "</style>")
# JS
rep("const KIND=()=>S.metric==='pc'?'pc'", "const KIND=()=>(S.metric==='pc'||S.metric==='cpc')?'pc'")
rep('<div class="eyebrow">Índex</div>', '<div class="eyebrow">Capítols</div>')
rep("const COMS=DATA.coms, C=DATA.C, V=DATA.V, LV=DATA.L;", "const COMS=DATA.coms, C=DATA.C, V=DATA.V, LV=DATA.L, N=DATA.N;")
rep("out[c]={cons:cn,", "out[c]={c,cons:cn,")
rep("function metricVal(u,m){m=m||S.metric; if(m==='bal')", "function metricVal(u,m){m=m||S.metric; if(m==='cpc') return u.c?C[u.c].final*1000/(S.etca==='1'?N.etca[u.c]:C[u.c].pop):null; if(m==='bal')")
rep("  pc:{edges:[-20,-5,0,5,25,100],", "  cpc:{edges:[12,16,20,30,50],cols:['#F4F0E8','#E4DCC8','#CFC7B7','#A39B8B','#6B655A','#1E1B17'],lab:['< 12 MWh','12–16','16–20','20–30','30–50','> 50 MWh'],title:'Energia final que es consumeix per habitant, 2023'},\n  pc:{edges:[-20,-5,0,5,25,100],")
rep("function colorFor(v){setSteps();return v==null?'var(--futurs-sand)':`var(${STEPS[binOf(v)]})`;}",
    "function colorFor(v){setSteps();const B=BINS[S.metric];return v==null?'var(--futurs-sand)':B.cols?B.cols[binOf(v)]:`var(${STEPS[binOf(v)]})`;}")
rep("function fmtMetric(v,m){m=m||S.metric;if(v==null)return '—';", "function fmtMetric(v,m){m=m||S.metric;if(v==null)return '—';if(m==='cpc')return nf1.format(v)+' MWh/hab';")
rep("const dark=!ub.dissolved&&!none&&binOf(metricVal(ub))<2;", "const dark=!ub.dissolved&&!none&&metricVal(ub)!=null&&binOf(metricVal(ub))<2;")
rep("const m={'c-sc':'sc','c-metric':'metric','c-nt':'nt','c-mar':'mar','c-method':'method','c-fl':'fl','c-fuel':'fuel'};",
    "const m={'c-sc':'sc','c-metric':'metric','c-nt':'nt','c-mar':'mar','c-method':'method','c-fl':'fl','c-fuel':'fuel','c-etca':'etca'};")
rep("bindSeg('c-fuel','fuel');", "bindSeg('c-fuel','fuel');bindSeg('c-etca','etca');")
rep("function stLegend(){const B=BINS[S.metric];setSteps();",
    "function stLegend(){const B=BINS[S.metric];setSteps();if(B.cols){document.getElementById('st-leg').innerHTML=`<span class=\"kind k-pc\">consum per habitant</span><span>MWh per habitant, 2023${S.etca==='1'?', amb turistes':''}</span><span class=\"ramp\">${B.cols.map(c=>`<i style=\"background:${c}\"></i>`).join('')}</span><span>◀ consumeix menys</span><span>consumeix més ▶</span>`;return;}\n  if(S.fl==='casc'){document.getElementById('st-leg').innerHTML=`<span><i style=\"display:inline-block;width:12px;height:12px;background:var(--sur4);vertical-align:middle\"></i> en dona lluny</span><span><i style=\"display:inline-block;width:12px;height:12px;background:var(--sur2);vertical-align:middle\"></i> en dona a les veïnes</span><span><i style=\"display:inline-block;width:12px;height:12px;background:var(--futurs-ghost);vertical-align:middle\"></i> en rep</span><span><i style=\"display:inline-block;width:22px;height:5px;background:var(--elec);vertical-align:middle\"></i> creua el límit (gruix: TWh)</span><span><i style=\"display:inline-block;width:11px;height:11px;border:3px solid var(--futurs-ink-dark);opacity:.55;border-radius:50%;vertical-align:middle\"></i> es queda a la comarca</span>`;return;}")
rep("   .attr('x',d=>d.x).attr('y',d=>d.y).attr('text-anchor','middle').text(d=>d.t||d.c);\n}",
    "   .attr('x',d=>d.x).attr('y',d=>d.y).attr('text-anchor','middle').text(d=>d.t||d.c);\n  if(typeof drawCasc==='function') drawCasc(S.fl==='casc'&&!focus);\n}")
rep("\n(()=>{coverDots();", "\n" + add + "\n(()=>{coverDots();")
rep('<meta name="viewport"', '<meta name="claude:search" content="Mapa interactiu de l\'energia de les 43 comarques de Catalunya, avui i el 2050, explicat en un relat per capítols: dependència, la sortida, interdependència i emancipació, un especial sobre la refineria i un espai d’auditoria amb dades municipals, supòsits, codi i recàlcul. Cada pantalla combina un mapa i un text; també es pot explorar el mapa lliurement amb fitxes per comarca.">\n<meta name="viewport"')
import json, re
# v6.15: true area centroid of every comarca (the stored centres were up to 58 units off, e.g. Maresme)
def centroid(d):
    A = X = Y = 0
    for sub in re.split(r"[Mm]", d)[1:]:
        n = [float(v) for v in re.findall(r"-?\d+\.?\d*", sub)]
        q = list(zip(n[::2], n[1::2]))
        for (x0, y0), (x1, y1) in zip(q, q[1:] + q[:1]):
            k = x0 * y1 - x1 * y0; A += k; X += (x0 + x1) * k; Y += (y0 + y1) * k
    return [round(X / A / 3, 1), round(Y / A / 3, 1)]
_i = s.index("const OG=") + 9
_og, _ = json.JSONDecoder().raw_decode(s[_i:])
assert not re.search(r"[lhvcsqtaz](?=[\d\s-])", "".join(_og["paths"].values()))  # absolute coordinates only
rep("const CEN={...OG.c};", "const CEN=" + json.dumps({c: centroid(d) for c, d in _og["paths"].items()}, ensure_ascii=False) + ";")

rep("el consum baixa un 40% i les renovables hi arriben", "el consum baixa més d'un terç i les renovables hi arriben")
# v7.15: logo de Renovem-nos al costat del de l'Institut. Sobre fons fosc, les lletres negres passen a blanques; el verd no canvia
_l = open(os.path.join(M, "logos", "renovem-nos-logo.svg"), encoding="utf-8").read()
_l = re.sub(r"<\?xml.*?\?>|<!--.*?-->|<style.*?</style>|\s(?:id|x|y|version|style|xml:space|xmlns:xlink)=\"[^\"]*\"(?=[^>]*viewBox|[^>]*>\s*<g>\s*<g>)", "", _l, flags=re.S)
_l = re.sub(r"\s+", " ", re.sub(r"<svg[^>]*>", '<svg viewBox="8 0 257 49.3" aria-hidden="true">', _l)).replace('class="st0"', 'fill="currentColor"').replace('class="st1"', 'fill="#00FF00"').strip()
LOGO = '<span class="rnlogo" role="img" aria-label="Renovem-nos">' + _l + "</span>"
rep('<span>Institut<br>pel Futur</span></div>', '<span>Institut<br>pel Futur</span></div>' + LOGO, 3)
rep("</head>", "<style>.rnlogo{display:block;flex:none;color:var(--futurs-paper)}.rnlogo svg{display:block;height:24px;width:auto}.st-bar .rnlogo svg{height:21px}.st-bar{grid-template-columns:auto auto minmax(0,1fr) auto}.cv-logos{display:none}footer .rnlogo{align-self:start;margin-top:14px}"
    "@media(max-width:900px){.st-bar{grid-template-columns:minmax(0,1fr) auto}.st-bar .rnlogo{display:none}.st-panel.cover .cv-logos{display:flex;align-items:center;gap:20px;margin:0 0 14px}.cv-logos .brandlogo{display:flex!important;--bl:34px}.cv-logos .rnlogo svg{height:21px}}</style></head>")
# pàgina d'inici única: presentació a dalt, capítols i especials a sota
rep("</head>", "<style>body.oncover #st-open-index{display:none}.story.nomap .st-panel.cover{display:block;padding-bottom:40px;overflow-x:hidden}.st-panel.cover .cv{display:block;min-height:0}.st-panel.cover .cv-txt{max-width:560px}.st-panel.cover .cv-art{top:18px;bottom:auto;height:min(56vh,560px)}"
    ".hm-go{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}.hm-rows{position:relative;z-index:2;margin-top:clamp(28px,5vh,52px)}.st-panel.cover .cat-row{max-width:none;margin:26px 0 0}.st-panel.cover .hm-rows h3{color:var(--futurs-paper)}.story.nomap .st-panel.cover>h2{font-size:clamp(46px,5.2vw,84px)}"
    "@media(max-width:900px){.st-panel.cover .cv{display:flex;flex-direction:column}.st-panel.cover .cv-art{height:22vh!important;top:auto}.hm-go .btn{max-width:100%;white-space:normal;text-align:left}.st-panel.cover .pst{width:46vw}}</style></head>")
# gràfics de barres: la columna dels noms fa l'amplada del nom més llarg, i les barres comencen just després
rep("</head>", "<style>@supports(grid-template-columns:subgrid){.hb{grid-template-columns:fit-content(210px) minmax(0,1fr);column-gap:18px}.hb>*{grid-column:1/-1}.hb-r{grid-template-columns:subgrid}@media(max-width:900px){.hb{grid-template-columns:fit-content(118px) minmax(0,1fr);column-gap:10px}}}</style></head>")
rep("</head>", "<style>@media(max-width:900px){.lg-l{white-space:nowrap;flex:none}#map text.tk{font-size:42px;stroke-width:12px;letter-spacing:-.03em}}</style></head>")
# Versió en proves: avís a dalt de totes les pantalles. Quan es validi, posa-ho a False
PROVA = True
if PROVA:
    rep("</head>", '<meta name="robots" content="noindex"><style>:root{--pv:28px}body{padding-top:var(--pv)}@media(min-width:901px){.st-panel:not(.cover):not(.xpanel){padding-top:18px;padding-bottom:12px}}.prova{position:fixed;top:0;left:0;right:0;height:var(--pv);z-index:200;background:#E8B94A;color:#16140f;display:flex;align-items:center;justify-content:center;gap:10px;font:500 13.5px var(--futurs-font-sans);white-space:nowrap;overflow:hidden}.prova b{font-weight:700;text-transform:uppercase;letter-spacing:.04em}'
        "body.storymode .story,.story,.cat,.cd,.dlg,.st-index,.aud{top:var(--pv)!important}@media(max-width:560px){.prova .pl{display:none}}</style></head>")
    _b = re.search(r"<body[^>]*>", s); assert _b
    s = s[:_b.end()] + '<div class="prova" role="note"><b>En proves</b><span>Versió per validar<span class="pl">: les xifres i els textos encara poden canviar</span></span></div>' + s[_b.end():]
open(os.path.join(ROOT, "docs", "index.html"), "w", encoding="utf-8").write(s)
print("docs/index.html", len(s.encode()) // 1024, "KB")
