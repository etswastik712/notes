//META {"title":"Coffee-cup calorimetry: find the copper temperature","desc":"Match the heat gained by water to the heat lost by copper. The intersection recovers the initial temperature of the block.","vault":"TH","chapters":["TH07 Enthalpy Thermochemistry and Calorimetry"],"tryit":"The notebook’s 150 g of water, 120 g of copper and 25 → 30 °C rise give 97.0 °C for the block. Double the copper mass to 240 g and the inferred block temperature drops to 63.5 °C."}
const plot = ui.canvas(310, {
  xmin: 25, xmax: 120, ymin: 0, ymax: 10, xlabel: 'initial copper temperature (°C)',
  ylabel: 'heat magnitude (kJ)', title: 'Heat gained and heat lost'
});
const water = ui.slider('water mass (g)', 50, 250, 5, 150, draw);
const copper = ui.slider('copper mass (g)', 60, 300, 5, 120, draw);
const finalTemperature = ui.slider('final temperature (°C)', 25.5, 35, 0.5, 30, draw);
const out = ui.readout();

function draw() {
  const final = finalTemperature.value;
  const heatWater = water.value * 4.18 * (final - 25) / 1000;
  const copperCapacity = copper.value * 0.39 / 1000;
  const initial = final + heatWater / copperCapacity;
  const right = Math.max(80, initial + 15);
  plot.set({xmin: final, xmax: right, ymax: copperCapacity * (right - final) * 1.15});
  plot.clear();
  plot.hline(heatWater, C.blue);
  plot.fn(t => copperCapacity * (t - final), C.orange);
  plot.vline(initial, C.muted);
  plot.dot(initial, heatWater, C.ink);
  plot.legend([['water gains', C.blue], ['copper loses', C.orange]], 70, 43);
  out.textContent = 'Water gains ' + heatWater.toFixed(3) + ' kJ.' +
    '\nInitial copper temperature: ' + initial.toFixed(1) + ' °C.';
}

ui.onresize(draw);
draw();
ui.note('Water starts at 25 °C. The model assumes an insulated cup with negligible heat capacity and constant specific heats.');
