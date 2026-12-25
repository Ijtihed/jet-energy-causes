"""v2_curved.py     from the fits of E1 (answers/e1/fit_SET_ten.npz) to demo_tables/curved.npz: h_SET [blocks, cells, (jets, sum of the prediction)], p_SET [blocks, cells, (weight, weight x response, w x odds, w x odds x (response - prediction))]. Copies the histograms of the Z + jet reference too."""
import numpy as np
out = {}
for s in ("gl_21", "gl_1", "mj_4", "mj_5", "tt_4", "tt_5", "hi_4", "hi_5", "tl_1", "tl_21"):
    z = np.load(f"answers/e1/fit_{s}_ten.npz"); out["h_" + s], out["p_" + s] = z["h"][:, :, :2], z["p"][:, :, :4]
np.savez_compressed("demo_tables/curved.npz", **out); z = np.load("answers/v2/reference_hist.npz"); np.savez_compressed("demo_tables/reference_hist.npz", **{k: z[k] for k in z.files}); print("curved", {k: v.shape for k, v in list(out.items())[:2]})
