//META {"title":"Tides in a falling frame","desc":"Compare radial stretching and transverse compression near a spherical Earth.","vault":"GR","chapters":["GR01 Newtonian Gravity Tides and Free Fall","GR03 Geodesics Curvature and Geodesic Deviation"],"tryit":"At a 10 m baseline and 2 s, the radial separation grows by about 62 μm. The transverse separation falls by about 31 μm in the same time."}
const plot = ui.canvas(320, {xmin: 0, xmax: 5, ymin: -220, ymax: 400, xlabel: 'Time since release (s)', ylabel: 'Change in separation (μm)'});
const baseline = ui.slider('Baseline (m)', 1, 10, 0.5, 10, draw);
const elapsed = ui.slider('Time (s)', 0, 5, 0.1, 2, draw);
const result = ui.readout();
const times = M.linspace(0, 5, 201);
function draw() {
  const tidal = 9.81 / 6371000 * baseline.value;
  const radial = t => tidal * t ** 2 * 1e6;
  plot.clear();
  plot.line(times, times.map(radial), C.blue, 2.4);
  plot.line(times, times.map(t => -radial(t) / 2), C.orange, 2.4);
  plot.vline(elapsed.value);
  result.textContent = 'Radial (blue) +' + M.fmt(radial(elapsed.value), 4) + ' μm · transverse (orange) ' +
    M.fmt(-radial(elapsed.value) / 2, 4) + ' μm.';
}
draw();
ui.note('The initial local tidal acceleration is held constant. Over these short falls its change is negligible for this example.');
