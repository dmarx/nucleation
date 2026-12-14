# scratch/studies/lead-tmpyndan/viz/style.py: shared plot style (the dataviz skill's reference palette, light mode)
import matplotlib.pyplot as plt

SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
OTHER = "#b4b4b4"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"


def setup():
    plt.rcParams.update({
        "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
        "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
        "grid.linewidth": 0.6, "font.size": 9, "axes.titlecolor": INK, "lines.linewidth": 2,
    })
