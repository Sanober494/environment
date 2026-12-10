"""Rough dark-patch detector for Sentinel-1 backscatter (dB).

Oil dampens small waves, so slicks appear as low-backscatter regions.
Sketch only: a fixed threshold + connected components. Real version should use
an adaptive threshold, land mask and shape features.
TODO: read real GRD scenes (rasterio / sentinelsat / Copernicus Data Space).
"""
from collections import deque


def find_dark_patches(grid, threshold_db=-22.0, min_pixels=4):
    rows, cols = len(grid), len(grid[0])
    seen = [[False] * cols for _ in range(rows)]
    patches = []
    for r in range(rows):
        for c in range(cols):
            if seen[r][c] or grid[r][c] > threshold_db:
                continue
            q, cells = deque([(r, c)]), []
            seen[r][c] = True
            while q:
                y, x = q.popleft()
                cells.append((y, x))
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < rows and 0 <= nx < cols and not seen[ny][nx] \
                            and grid[ny][nx] <= threshold_db:
                        seen[ny][nx] = True
                        q.append((ny, nx))
            if len(cells) >= min_pixels:
                cy = sum(p[0] for p in cells) / len(cells)
                cx = sum(p[1] for p in cells) / len(cells)
                patches.append({"pixels": len(cells), "row": cy, "col": cx})
    return patches


def pixel_to_latlon(row, col, origin=(24.40, 52.50), deg_per_px=0.01):
    """Toy georeference. TODO: use the scene's real affine transform."""
    return origin[0] - row * deg_per_px, origin[1] + col * deg_per_px
