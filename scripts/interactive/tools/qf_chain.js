//META {"title":"Continuum and chain dispersion","desc":"Compare an exact discrete chain with the continuum wave model at the same wavelength.","vault":"QF","chapters":["QF01 From Oscillators to Classical Fields"],"tryit":"At the default ka = π/2, the chain gives about 45.0 Hz and the continuum gives 50.0 Hz. Move toward zero to see the relative difference shrink."}
const plot = ui.canvas(325, {xmin: 0, xmax: Math.PI, ymin: 0, ymax: 3.25, xlabel: 'ka', ylabel: 'ωa / cₛ'});
const angle = ui.slider('ka / π', 0.025, 1, 0.025, 0.5, draw);
const result = ui.readout();
const k = M.linspace(0, Math.PI, 201);
function draw() {
  const x = Math.PI * angle.value;
  const discrete = 2 * Math.sin(x / 2);
  plot.clear();
  plot.line(k, k, C.orange, 2);
  plot.line(k, k.map(value => 2 * Math.sin(value / 2)), C.blue, 2);
  plot.vline(x);
  const toHertz = 20 / (0.10 * 2 * Math.PI);
  result.textContent = 'Chain ' + M.fmt(discrete * toHertz, 4) + ' Hz · continuum ' + M.fmt(x * toHertz, 4) + ' Hz.';
}
draw();
ui.note('Blue: discrete chain. Orange: continuum. String tension and linear density give cₛ = 20 m/s; lattice spacing is 0.10 m.');
