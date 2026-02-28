import numpy as np
from PIL import Image
import matplotlib.pyplot as plt


def print_tensor(tensor: np.ndarray, scatter_points: np.ndarray | None = None, line_width: float = 0.5): # [(x,y)]*time
    plt.imshow(
        tensor,
        cmap='hot',
        interpolation='nearest',
        extent=[0, 1, 1, 0]  # force axes to go from 0 to 1
    )
    plt.colorbar()
    if scatter_points is not None:
        xs = scatter_points[:, 0]
        ys = scatter_points[:, 1]
        plt.scatter(xs, ys, c='blue', marker='o', s=line_width, edgecolors='none')
    plt.show()
