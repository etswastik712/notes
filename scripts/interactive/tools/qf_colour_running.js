//META {"title":"One-loop running of the strong coupling","desc":"Change the active flavour count and compare the strong coupling at two scales in a fixed-flavour model.","vault":"QF","chapters":["QF09 Running Couplings and Effective Actions","QF11 QCD and Colour Dynamics","NP06 QCD Phenomenology and Partons"],"tryit":"With five flavours and illustrative Λ = 0.20 GeV, compare 10 GeV and 100 GeV. The coupling falls from about 0.2095 to 0.1319."}
const plot = ui.canvas(320, {xmin: 0, xmax: 2.3, ymin: 0, ymax: 0.65, xlabel: 'log₁₀(scale / GeV)', ylabel: 'αₛ'});
const flavours = ui.slider('Active quark flavours', 3, 6, 1, 5, draw);
const scale = ui.slider('log₁₀(scale / GeV)', 0.7, 2.2, 0.05, 1, draw);
const result = ui.readout();
const x = M.linspace(0.7, 2.3, 241);
function draw() {
  const beta0 = 11 - 2 * flavours.value / 3;
  const alpha = logScale => 4 * Math.PI / (2 * beta0 * Math.log(10 ** logScale / 0.2));
  plot.clear();
  plot.line(x, x.map(alpha), C.blue, 2.5);
  plot.vline(scale.value, C.orange);
  result.textContent = 'Scale ' + M.fmt(10 ** scale.value, 4) + ' GeV · αₛ ' + M.fmt(alpha(scale.value), 4) +
    ' · at 100 GeV ' + M.fmt(alpha(2), 4) + '.';
}
draw();
ui.note('This model holds Λ and the active flavour count fixed. Physical predictions match across quark thresholds and include higher orders.');
