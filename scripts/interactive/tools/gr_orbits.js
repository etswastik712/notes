//META {"title":"Schwarzschild circular orbits","desc":"Compare the effective potential for different specific angular momenta and locate its circular orbits.","vault":"GR","chapters":["GR05 Schwarzschild Geometry and Classical Tests","GR08 Horizons Kerr Geometry and Compact Stars"],"tryit":"Toggle the exact marginal orbit and see the two extrema merge at r/M = 6. Turn the toggle off and reduce the slider below √12 to remove both orbits."}
const plot = ui.canvas(325, {xmin: 2.1, xmax: 20, ymin: 0.4, ymax: 1.45, xlabel: 'r / M', ylabel: 'Timelike effective potential'});
const angular = ui.slider('ℓ / M', 2.6, 5, 0.001, 3.8, draw);
const marginal = ui.check('Use the exact marginal value ℓ / M = √12', false, draw);
const result = ui.readout();
const radii = M.linspace(2.1, 20, 401);
function draw() {
  const l2 = marginal.value ? 12 : angular.value ** 2;
  const discriminant = l2 * (l2 - 12);
  plot.clear();
  plot.line(radii, radii.map(r => (1 - 2 / r) * (1 + l2 / r ** 2)), C.blue, 2.4);
  plot.vline(6, C.muted);
  if (marginal.value) {
    result.textContent = 'Marginal circular orbit at r/M = 6.';
    return;
  }
  if (discriminant < 0) {
    result.textContent = 'No circular timelike orbit at this angular momentum.';
    return;
  }
  const inner = (l2 - Math.sqrt(discriminant)) / 2;
  const outer = (l2 + Math.sqrt(discriminant)) / 2;
  plot.vline(inner, C.orange);
  plot.vline(outer, C.aqua);
  result.textContent = 'Unstable orbit at r/M ≈ ' + M.fmt(inner, 4) + ' · stable orbit at r/M ≈ ' + M.fmt(outer, 4) + '.';
}
draw();
