import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import hockey_rink as hr

X_GRID = np.linspace(-100, 100, 200)
Y_GRID = np.linspace(-42.5, 42.5, 85)


def get_shot_density(df: pd.DataFrame, radius: float = 5) -> np.ndarray:
    """Gaussian KDE of shot locations over a 2D grid. Returns (200, 85) array."""
    shots = df.loc[df["eventname"].isin(["shot", "goal"]), ["xadjcoord", "yadjcoord"]]

    sx = shots["xadjcoord"].to_numpy()[:, np.newaxis, np.newaxis]  # (N, 1, 1)
    sy = shots["yadjcoord"].to_numpy()[:, np.newaxis, np.newaxis]  # (N, 1, 1)

    dx = sx - X_GRID[np.newaxis, :, np.newaxis]  # (N, 200, 1)
    dy = sy - Y_GRID[np.newaxis, np.newaxis, :]  # (N, 1, 85)

    dist_sq = dx**2 + dy**2
    return np.exp(-dist_sq / (2 * radius**2)).sum(axis=0)


def plot_density_map(density, ax, alpha=0.1, cmap="hot"):
    rink = hr.NHLRink()

    rink.draw(ax=ax, display_range="half")
    ax.imshow(
        density.T,
        extent=[-100, 100, -42.5, 42.5],
        origin="lower",
        cmap=cmap,
        alpha=alpha,
        aspect="auto",
        zorder=5,
    )
