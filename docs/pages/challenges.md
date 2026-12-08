# Why bioinformatics is different

Bioinformatics is a relatively new part of the medical laboratory. It is a digital discipline rather than a laboratory one, and that creates real problems when it has to fit into ISO 15189 or ISO/IEC 17025 processes designed from a laboratory perspective.

We have identified six challenges holding back bioinformatics in accredited laboratories. Hover over a challenge to see how it connects, then read about each one below.

```{raw} html
<style>
  .bm { position: relative; height: 600px; margin: 1.5rem 0 2rem; }
  .bm svg { position: absolute; left: 0; top: 0; pointer-events: none; }
  .bm line { stroke: var(--c); stroke-width: 2; stroke-linecap: round; opacity: .45; transition: opacity .2s, stroke-width .2s; }
  .bm line.on { opacity: 1; stroke-width: 3.5; }
  .bm.hovering line:not(.on) { opacity: .12; }
  .bm-node { position: absolute; width: 27%; box-sizing: border-box; transform: translate(-50%, -50%); padding: .7rem .9rem;
             font-size: .88rem; line-height: 1.45; color: #404040; background: #fff; border: 1px solid #E3E6EA;
             border-top: 4px solid var(--c); border-radius: 8px; transition: box-shadow .2s; }
  .bm-node:hover, .bm-node:focus { box-shadow: 0 2px 10px rgba(0,0,0,.08); outline: none; }
  .bm-node strong { display: block; margin-bottom: .2rem; color: #14171C; }
  .bm-node small { display: block; margin-top: .35rem; font-size: .78rem; font-weight: 600; color: var(--d); }
  .bm-centre { left: 50%; top: 50%; width: 22%; z-index: 2; text-align: center; font-weight: 700; font-size: 1rem; color: #fff;
               padding: 1.3rem 1rem; background: #22324A; border: 0; border-radius: 50%; }
  .bm.stacked { height: auto; display: flex; flex-direction: column; gap: .8rem; }
  .bm.stacked svg { display: none; }
  .bm.stacked .bm-node { position: static; transform: none; width: auto; }
  .bm.stacked .bm-centre { order: -1; border-radius: 12px; }
</style>

<div class="bm" id="bm1">
  <svg aria-hidden="true"></svg>
  <div class="bm-node bm-centre">Challenges for bioinformatics in accredited laboratories</div>
  <div class="bm-node bm-branch" tabindex="0" style="--c:#C592EA;--d:#774E94"><strong>Language and processes</strong>The language and processes of bioinformatics differ from those of the wet laboratory.<small>Glossary of Terms</small></div>
  <div class="bm-node bm-branch" tabindex="0" style="--c:#F4877F;--d:#9A4541"><strong>Competency and training</strong>Bioinformatics staff have different competency and training needs, at every career stage.<small>Competency Guide</small></div>
  <div class="bm-node bm-branch" tabindex="0" style="--c:#6EADFE;--d:#3164A3"><strong>Validation and verification</strong>The requirements are different, particularly for building validation datasets.<small>Validation Guide</small></div>
  <div class="bm-node bm-branch" tabindex="0" style="--c:#D7A035;--d:#855A00"><strong>Auditing and assessment</strong>The requirements are different, particularly for the use of software and databases.<small>Audit Guide</small></div>
  <div class="bm-node bm-branch" tabindex="0" style="--c:#65C27C;--d:#26753E"><strong>Fixing and updating</strong>Fixing issues and updating software and databases need different controls.<small>SOP Writing Guide</small></div>
  <div class="bm-node bm-branch" tabindex="0" style="--c:#00C3CC;--d:#00767D"><strong>Pace of innovation</strong>Fast-changing tools mean the processes behind a service evolve and iterate quickly.<small>Good Coding Practice (coming soon)</small></div>
</div>

<script>
  (function () {
    var bm = document.getElementById("bm1"),
        svg = bm.querySelector("svg"),
        centre = bm.querySelector(".bm-centre"),
        nodes = bm.querySelectorAll(".bm-branch"),
        lines = [];

    nodes.forEach(function (n) {
      var l = document.createElementNS("http://www.w3.org/2000/svg", "line");
      l.style.setProperty("--c", n.style.getPropertyValue("--c"));
      svg.appendChild(l); lines.push(l);
      function on()  { bm.classList.add("hovering");    l.classList.add("on"); }
      function off() { bm.classList.remove("hovering"); l.classList.remove("on"); }
      n.addEventListener("mouseenter", on); n.addEventListener("mouseleave", off);
      n.addEventListener("focus", on);      n.addEventListener("blur", off);
    });

    function layout() {
      bm.classList.remove("stacked");
      var W = bm.clientWidth;
      if (W < 560) { bm.classList.add("stacked"); return; }
      var H = bm.clientHeight;
      svg.setAttribute("width", W); svg.setAttribute("height", H);
      var cx = W / 2, cy = H / 2, rx = W * 0.37, ry = H * 0.38,
          a = centre.offsetWidth / 2, b = centre.offsetHeight / 2;

      nodes.forEach(function (n, i) {
        var ang = -Math.PI / 2 + i * 2 * Math.PI / nodes.length,
            nx = cx + rx * Math.cos(ang), ny = cy + ry * Math.sin(ang),
            dx = nx - cx, dy = ny - cy;
        n.style.left = nx + "px"; n.style.top = ny + "px";

        var t0 = 1 / Math.sqrt((dx / a) * (dx / a) + (dy / b) * (dy / b)),
            t1 = 1 / Math.max(Math.abs(dx) / (n.offsetWidth / 2),
                              Math.abs(dy) / (n.offsetHeight / 2)),
            l = lines[i];
        l.setAttribute("x1", cx + dx * t0); l.setAttribute("y1", cy + dy * t0);
        l.setAttribute("x2", nx - dx * t1); l.setAttribute("y2", ny - dy * t1);
      });
    }

    layout();
    window.addEventListener("resize", layout);
    window.addEventListener("load", layout);
  })();
</script>
```

## The six challenges, and where the series answers them

```{raw} html
<div class="gs-chs">
<div class="gs-ch" id="language-and-processes" style="--b:#C592EA;--d:#774E94;--t:#F9F2FF"><span class="gs-ch-n">1</span><div><b>Language and processes</b><p>The language and processes of bioinformatics differ from those of the wet laboratory. Terms such as calibration, reagent lot or sample quality have no obvious meaning for a pipeline, so laboratory and bioinformatics staff can use the same word for different things.</p><a href="https://adviso-glossary.readthedocs.io/">Glossary of Terms &rarr;</a></div></div>
<div class="gs-ch" id="competency-and-training" style="--b:#F4877F;--d:#9A4541;--t:#FFF1EF"><span class="gs-ch-n">2</span><div><b>Competency and training</b><p>Bioinformatics staff have different competency and training needs, at every career stage. Much of their work relies on judgement and cannot be watched as a fixed procedure, so the usual direct observation says little about competence.</p><a href="https://adviso-competency-guide.readthedocs.io/">Competency Guide &rarr;</a></div></div>
<div class="gs-ch" id="validation-and-verification" style="--b:#6EADFE;--d:#3164A3;--t:#EDF6FF"><span class="gs-ch-n">3</span><div><b>Validation and verification</b><p>The requirements for validating and verifying a pipeline are different from those for a laboratory method, particularly when it comes to building the datasets needed to do it.</p><a href="https://adviso-validation-guide.readthedocs.io/">Validation Guide &rarr;</a></div></div>
<div class="gs-ch" id="auditing-and-assessment" style="--b:#D7A035;--d:#855A00;--t:#FCF4E8"><span class="gs-ch-n">4</span><div><b>Auditing and assessment</b><p>Auditing and assessment have different requirements for bioinformatics, particularly for the use of software and databases.</p><a href="https://adviso-audit-guide.readthedocs.io/">Audit Guide &rarr;</a></div></div>
<div class="gs-ch" id="fixing-and-updating" style="--b:#65C27C;--d:#26753E;--t:#EDF9EF"><span class="gs-ch-n">5</span><div><b>Fixing and updating</b><p>Fixing issues and updating software and databases need different considerations from changing a laboratory method. Controlled, well-written procedures help keep each change safe.</p><a href="https://adviso-sop-guide.readthedocs.io/">SOP Writing Guide &rarr;</a></div></div>
<div class="gs-ch" id="pace-of-innovation" style="--b:#00C3CC;--d:#00767D;--t:#E8F9FA"><span class="gs-ch-n">6</span><div><b>Pace of innovation</b><p>Bioinformatics moves quickly, and the pace of innovation drives constant evolution and iteration of the processes used to deliver a service.</p><a href="guides.html#good-coding-practice">Good Coding Practice (coming soon) &rarr;</a></div></div>
</div>
```
