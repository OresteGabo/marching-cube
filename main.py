import numpy as np
import plotly.graph_objects as go
import os

# --- 1. CONFIGURATION ET TABLES ---
MC_CASES = {
    0: [], 1: [[0, 8, 3]], 2: [[0, 1, 9]], 3: [[1, 8, 3], [9, 8, 1]],
    4: [[1, 2, 10]], 5: [[0, 8, 3], [1, 2, 10]], 6: [[9, 2, 10], [0, 2, 9]],
    7: [[2, 8, 3], [10, 8, 2]], 8: [[3, 11, 2]], 9: [[0, 11, 2], [8, 11, 0]],
    10: [[1, 9, 0], [3, 11, 2]], 11: [[1, 11, 2], [9, 11, 1], [8, 11, 9]],
    12: [[3, 10, 1], [11, 10, 3]], 13: [[0, 10, 1], [8, 10, 0], [11, 10, 8]],
    14: [[3, 9, 0], [11, 9, 3], [2, 9, 11]], 15: [[8, 9, 10], [8, 10, 11]],
}

EDGE_TO_VERTICES = [
    (0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6),
    (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)
]


def linear_interp(p1, p2, v1, v2, isovalue):
    if abs(v1 - v2) < 1e-6: return p1
    mu = (isovalue - v1) / (v2 - v1)
    return p1 + mu * (p2 - p1)


def get_cube_config(values, isovalue):
    config = 0
    for i in range(8):
        if values[i] < isovalue: config |= (1 << i)
    return config


def marching_cubes_full(volume, isovalue):
    nx, ny, nz = volume.shape
    vertices, triangles = [], []
    for x in range(nx - 1):
        for y in range(ny - 1):
            for z in range(nz - 1):
                cube_pos = np.array([[x, y, z], [x + 1, y, z], [x + 1, y + 1, z], [x, y + 1, z],
                                     [x, y, z + 1], [x + 1, y, z + 1], [x + 1, y + 1, z + 1], [x, y + 1, z + 1]],
                                    dtype=float)
                cube_vals = np.array(
                    [volume[x, y, z], volume[x + 1, y, z], volume[x + 1, y + 1, z], volume[x, y + 1, z],
                     volume[x, y, z + 1], volume[x + 1, y, z + 1], volume[x + 1, y + 1, z + 1],
                     volume[x, y + 1, z + 1]])
                config = get_cube_config(cube_vals, isovalue)
                if config in MC_CASES:
                    for tri_edges in MC_CASES[config]:
                        for edge_idx in tri_edges:
                            v1_idx, v2_idx = EDGE_TO_VERTICES[edge_idx]
                            vertices.append(
                                linear_interp(cube_pos[v1_idx], cube_pos[v2_idx], cube_vals[v1_idx], cube_vals[v2_idx],
                                              isovalue))
                        l = len(vertices)
                        triangles.append([l - 3, l - 2, l - 1])
    return np.array(vertices), np.array(triangles)


# --- 3. EXPORT AMELIORE ---
def plot_and_save(verts, tris, title, filename):
    if len(verts) == 0:
        print(f"Pas de surface pour {title}")
        return

    fig = go.Figure(data=[go.Mesh3d(x=verts[:, 0], y=verts[:, 1], z=verts[:, 2],
                                    i=tris[:, 0], j=tris[:, 1], k=tris[:, 2],
                                    color='skyblue', opacity=0.9, flatshading=True)])

    fig.update_layout(scene=dict(xaxis_visible=False, yaxis_visible=False, zaxis_visible=False, aspectmode='data'),
                      margin=dict(l=0, r=0, b=0, t=0))

    # Dossier cible : assets
    target_dir = "assets"
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    file_path = os.path.join(target_dir, f"{filename}.png")

    try:
        # Export statique
        fig.write_image(file_path, engine="kaleido", width=800, height=800)
        print(f"✅ Image générée avec succès : {file_path}")
    except Exception as e:
        print(f"❌ Erreur export Kaleido : {e}")
        print("💡 Solution alternative : Faites une capture d'écran de la fenêtre qui va s'ouvrir.")

    fig.show()


# --- 4. TESTS ---
res = 40  # Augmentation de la résolution pour un plus beau rendu dans le rapport
x, y, z = np.ogrid[-1:1:res * 1j, -1:1:res * 1j, -1:1:res * 1j]

print("Génération de la sphère...")
v_s, t_s = marching_cubes_full(x ** 2 + y ** 2 + z ** 2, 0.5)
plot_and_save(v_s, t_s, "Sphère", "sphere")

print("Génération du tore...")
R, r = 0.6, 0.2
vol_t = (R - np.sqrt(x ** 2 + y ** 2)) ** 2 + z ** 2 - r ** 2
v_t, t_t = marching_cubes_full(vol_t, 0.0)
plot_and_save(v_t, t_t, "Tore", "tore")

print("Fin de l'exécution.")