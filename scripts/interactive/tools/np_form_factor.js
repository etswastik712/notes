//META {"title":"Nuclear size and form factor","desc":"Adjust a spherical charge radius and watch its diffraction pattern move through momentum space.","vault":"NP","chapters":["NP02 Nuclear Binding and Nuclear Models","NP04 Scattering Form Factors and Detectors"],"tryit":"Start with an rms radius of 3 fm. At q = 0.10 fm⁻¹, compare the exact uniform-sphere result with the low-momentum estimate |F|² ≈ 0.970."}
const plot = ui.canvas(320, {xmin: 0, xmax: 3, ymin: 0, ymax: 1.06, xlabel: 'Momentum transfer (fm⁻¹)', ylabel: '|F|²'});
const rms = ui.slider('RMS radius (fm)', 1, 5, 0.1, 3, draw);
const momentum = ui.slider('Momentum transfer (fm⁻¹)', 0, 3, 0.01, 0.10, draw);
const result = ui.readout();
const q = M.linspace(0, 3, 401);
function form(x) {
  return Math.abs(x) < 0.01 ? 1 - x * x / 10 : 3 * (Math.sin(x) - x * Math.cos(x)) / x ** 3;
}
function draw() {
  const radius = rms.value * Math.sqrt(5 / 3);
  const selected = momentum.value;
  const exact = form(selected * radius) ** 2;
  plot.clear();
  plot.line(q, q.map(value => form(value * radius) ** 2), C.blue, 2.5);
  plot.vline(selected, C.orange);
  result.textContent = '|F|² = ' + M.fmt(exact, 5) + ' · uniform-sphere first zero at q ≈ ' +
    M.fmt(4.4934 / radius, 4) + ' fm⁻¹.';
}
draw();
