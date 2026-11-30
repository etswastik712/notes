//META {"title":"Fixed-target and collider thresholds","desc":"Compare how much of the lab kinetic energy goes into the invariant mass of the final state.","vault":"NP","chapters":["NP01 Scales Relativistic Kinematics and Thresholds","QF06 Perturbation Theory and QED Scattering"],"tryit":"For a rest-mass addition of 134.98 MeV, the fixed target needs about 279.67 MeV while equal opposing beams each need 67.49 MeV."}
const plot = ui.canvas(320, {xmin: 0, xmax: 800, ymin: 0, ymax: 1600, xlabel: 'Kinetic energy per moving proton (MeV)', ylabel: 'Centre-of-momentum energy above 2mₚ (MeV)'});
const extra = ui.slider('Additional final-state rest energy (MeV)', 0, 300, 0.01, 134.98, draw);
const result = ui.readout();
const k = M.linspace(0, 800, 301);
const proton = 938.27;
function draw() {
  const delta = extra.value;
  const fixed = 2 * delta + delta * delta / (2 * proton);
  plot.clear();
  plot.line(k, k.map(value => Math.sqrt(4 * proton ** 2 + 2 * proton * value) - 2 * proton), C.orange, 2);
  plot.line(k, k.map(value => 2 * value), C.blue, 2);
  plot.hline(delta);
  result.textContent = 'Fixed target (orange): ' + M.fmt(fixed, 6) + ' MeV. Equal colliding beams (blue): ' +
    M.fmt(delta / 2, 5) + ' MeV per beam particle.';
}
draw();
