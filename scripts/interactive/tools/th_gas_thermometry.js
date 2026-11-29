//META {"title":"Gas thermometry: the low-pressure limit","desc":"Dilute two model thermometer gases at fixed temperature and extrapolate their pressure–volume product to zero pressure.","vault":"TH","chapters":["TH01 Temperature and the Zeroth Law"],"tryit":"At 300 K both lines reach 2.494 kJ/mol at zero pressure. At 400 K they reach 3.326 kJ/mol. Change the slopes to vary the finite-pressure readings while keeping the same intercept."}
const plot = ui.canvas(310, {
  xmin: 0, xmax: 5, ymin: 1, ymax: 5, xlabel: 'pressure (bar)',
  ylabel: 'P Vₘ (kJ/mol)', title: 'Two model gases at the same temperature'
});
const temperature = ui.slider('temperature (K)', 250, 400, 1, 300, draw);
const slopeA = ui.slider('gas A slope (kJ/mol/bar)', -0.15, 0.15, 0.01, 0.12, draw);
const slopeB = ui.slider('gas B slope (kJ/mol/bar)', -0.15, 0.15, 0.01, -0.10, draw);
const out = ui.readout();

function draw() {
  const intercept = 0.008314462618 * temperature.value;
  plot.clear();
  plot.fn(p => intercept + slopeA.value * p, C.blue);
  plot.fn(p => intercept + slopeB.value * p, C.orange);
  plot.hline(intercept, C.muted);
  plot.dot(0, intercept, C.ink);
  plot.legend([['gas A', C.blue], ['gas B', C.orange]], 70, 43);
  out.textContent = 'Common intercept: ' + intercept.toFixed(3) + ' kJ/mol' +
    '\nAt 5 bar: ' + (intercept + 5 * slopeA.value).toFixed(3) + ' (A), ' +
    (intercept + 5 * slopeB.value).toFixed(3) + ' (B) kJ/mol.';
}

ui.onresize(draw);
draw();
ui.note('Illustrative first-order pressure dependence near the dilute limit. The slopes are chosen model parameters.');
