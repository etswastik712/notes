//META {"title":"Massive modes and causal response","desc":"Move along the dispersion curve and compare the slope with phase velocity. Watch the corresponding retarded mode respond to a kick.","vault":"QF","chapters":["QF02 Relativistic Fields Modes and Propagators","QF04 Quantising the Free Scalar Field"],"tryit":"Start with m = 2 and momentum 1.5 to get group speed 0.60c and phase speed 1.67c. Reduce the mass to zero and both approach c."}
const dispersion = ui.canvas(265, {xmin: 0, xmax: 5, ymin: 0, ymax: 7, xlabel: 'momentum (eV)', ylabel: 'mode energy (eV)'});
const response = ui.canvas(250, {xmin: -1, xmax: 4, ymin: -1.5, ymax: 1.5, xlabel: 'scaled time', ylabel: 'response to unit kick'});
const mass = ui.slider('Mass (eV)', 0, 4, 0.1, 2, draw);
const momentum = ui.slider('Momentum (eV)', 0.2, 5, 0.1, 1.5, draw);
const result = ui.readout();
const k = M.linspace(0, 5, 201);
const t = M.linspace(-1, 4, 401);
function draw() {
  const m = mass.value;
  const p = momentum.value;
  const energy = Math.hypot(m, p);
  dispersion.clear();
  dispersion.line(k, k.map(value => Math.hypot(value, m)), C.blue, 2);
  dispersion.line(k, k.map(value => energy + p / energy * (value - p)), C.orange, 1.4);
  dispersion.vline(p);
  response.set({ymin: -1.15 / energy, ymax: 1.15 / energy});
  response.clear();
  response.line(t, t.map(value => value < 0 ? 0 : Math.sin(energy * value) / energy), C.blue, 2);
  response.vline(0);
  result.textContent = 'Energy ' + M.fmt(energy, 4) + ' eV · group speed ' + M.fmt(p / energy, 4) + 'c · phase speed ' + M.fmt(energy / p, 4) + 'c.';
}
draw();
