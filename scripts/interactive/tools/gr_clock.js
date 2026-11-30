//META {"title":"Light cones and two elapsed times","desc":"Draw an outbound and inbound worldline and compare the elapsed proper time with the inertial observer's clock.","vault":"GR","chapters":["GR02 Spacetime Clocks Light Cones and Redshift"],"tryit":"At speed 0.60c, the traveller accumulates 8 s while the inertial observer accumulates 10 s. Compare with speed zero."}
const plot = ui.canvas(350, {xmin: -1, xmax: 6, ymin: 0, ymax: 10, xlabel: 'Position (light-seconds)', ylabel: 'Coordinate time (s)'});
const speed = ui.slider('Speed / c', 0, 0.99, 0.01, 0.6, draw);
const result = ui.readout();
function draw() {
  const distance = 5 * speed.value;
  plot.clear();
  plot.line([0, 5, 0], [0, 5, 10], C.muted, 1);
  plot.line([0, 0], [0, 10], C.blue, 2);
  plot.line([0, distance, 0], [0, 5, 10], C.orange, 2.5);
  result.textContent = 'Traveller ' + M.fmt(10 * Math.sqrt(1 - speed.value ** 2), 4) + ' s · inertial observer 10 s.';
}
draw();
ui.note('Grey lines show the null edges of the two events’ causal diamond. The reversal at 5 s is instantaneous in this model.');
