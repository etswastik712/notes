"""Visual checks for the taught gas, calorimetry and fixed-energy examples."""
from itertools import product
from pathlib import Path
from shutil import copyfile

from figlib import AQUA, BLUE, INK, ORANGE, OUT, np, plt, save


def gas_thermometry():
    pressure = np.linspace(0, 5, 101)
    intercept = 8.314462618 * 300 / 1000
    fig, ax = plt.subplots(figsize=(7.2, 3.8), layout="constrained")
    ax.plot(pressure, intercept + 0.12 * pressure, color=BLUE, label="Model gas A")
    ax.plot(pressure, intercept - 0.10 * pressure, color=ORANGE, label="Model gas B")
    ax.scatter([0], [intercept], color=INK, zorder=3)
    ax.annotate("Common limit: 2.494 kJ/mol", (0, intercept), (0.6, intercept),
                arrowprops={"arrowstyle": "->"})
    ax.set(xlabel="Pressure (bar)", ylabel=r"$PV_m$ (kJ/mol)", title="Gas thermometry at 300 K")
    ax.legend()
    save(fig, "fig_th01_gas_thermometry")


def copper_calorimetry():
    copper_capacity = 120 * 0.39 / 1000
    heat_water = 150 * 4.18 * (30 - 25) / 1000
    initial = 30 + heat_water / copper_capacity
    temperature = np.linspace(30, 115, 100)
    fig, ax = plt.subplots(figsize=(7.2, 3.8), layout="constrained")
    ax.axhline(heat_water, color=BLUE, label="Heat gained by water")
    ax.plot(temperature, copper_capacity * (temperature - 30), color=ORANGE,
            label="Heat lost by copper")
    ax.axvline(initial, color=INK, linestyle=":", alpha=0.5)
    ax.scatter([initial], [heat_water], color=INK, zorder=3)
    ax.set(xlabel="Initial copper temperature (°C)", ylabel="Heat magnitude (kJ)",
           title=f"Copper and water agree at {initial:.1f} °C")
    ax.legend(loc="upper left")
    save(fig, "fig_th07_copper_balance")


def fixed_energy():
    levels = np.arange(5)
    fig, ax = plt.subplots(figsize=(7.6, 4.0), layout="constrained")
    for offset, n, color in [(-0.24, 2, BLUE), (0, 4, ORANGE), (0.24, 6, AQUA)]:
        microstates = [state for state in product(range(5), repeat=n) if sum(state) == 5]
        marginal = np.bincount(np.ravel(microstates), minlength=5) / (n * len(microstates))
        assert np.isclose(marginal.sum(), 1) and np.isclose(levels @ marginal, 5 / n)
        ax.bar(levels + offset, marginal, width=0.23, color=color,
               label=f"N = {n}, W = {len(microstates)}")
    ax.set(xlabel="Tagged particle's level (energy in quanta)", ylabel="Probability",
           xticks=levels, title="Tutorial 4: share a fixed total of five quanta")
    ax.legend()
    save(fig, "fig_th09_fixed_energy")


if __name__ == "__main__":
    gas_thermometry()
    copper_calorimetry()
    fixed_energy()
    preview = Path(OUT).parent / "interactive" / "previews"
    preview.mkdir(parents=True, exist_ok=True)
    for figure, tool in [
        ("fig_th01_gas_thermometry", "th_gas_thermometry"),
        ("fig_th07_copper_balance", "th_copper_calorimetry"),
    ]:
        copyfile(Path(OUT) / f"{figure}.png", preview / f"{tool}.png")
