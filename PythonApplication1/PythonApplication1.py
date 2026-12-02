import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from block2_variants import sample, interval_series, grouped_stats, TITLE

os.makedirs("graphics", exist_ok=True)
pd.set_option("display.width", 200)
pd.set_option("display.precision", 4)


def describe(x):
    S2 = np.var(x, ddof=1)
    return {"x̄": np.mean(x), "s²": np.var(x), "S²": S2, "S": np.sqrt(S2),
            "x̃": np.median(x), "R": np.ptp(x), "V, %": np.sqrt(S2) / np.mean(x) * 100,
            "IQR": stats.iqr(x)}


def show(name, d):
    print(name + ": " + ", ".join(f"{k} = {v:.4f}" for k, v in d.items()))


print("Блок 1. Незгрупована вибірка, n = 20")
x_raw = np.array([23.4, 18.2, 25.1, 21.0, 18.2, 29.5, 23.4, 21.0, 27.8, 18.2,
                  23.4, 25.1, 31.0, 21.0, 23.4, 19.8, 27.8, 23.4, 21.0, 25.1])
print("Ранжований ряд:", np.sort(x_raw))
vals, n_i = np.unique(x_raw, return_counts=True)
w_i = n_i / len(x_raw)
print(pd.DataFrame({"xi": vals, "ni": n_i, "wi": w_i, "F*(x) при x > xi": np.cumsum(w_i)}).to_string(index=False))
d1 = describe(x_raw)
d1["Mo"] = stats.mode(x_raw).mode
show("Характеристики", d1)

ext = np.concatenate([[vals[0] - 2], vals, [vals[-1] + 2]])
F = np.concatenate([[0], np.cumsum(w_i), [1]])
plt.figure(figsize=(8, 4.5))
plt.step(ext, F, where="post", label="F*ₙ(x)")
plt.xlabel("Затримка x, мс")
plt.ylabel("F*ₙ(x)")
plt.title("Блок 1. Емпірична функція розподілу")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("graphics/block1_ecdf.png", dpi=150)

print(f"\nБлок 2. Варіант 2: {TITLE}, n = 200")
x = sample()
k = 1 + int(3.322 * np.log10(len(x)))
edges, mids, counts, w, p, h = interval_series(x, k)
print(f"x(1) = {x.min():.4f}, x(200) = {x.max():.4f}, k = {k}, h = {h:.4f}")
print(pd.DataFrame({"ai": edges[:-1], "ai+1": edges[1:], "xi": mids, "ni": counts,
                    "wi": w, "pi": p}).to_string(index=False, formatters={"pi": "{:.6f}".format}))
d2 = describe(x)
m_grp, s2_grp = grouped_stats(mids, counts)
show("Незгруповані", d2)
print(f"Згруповані: x̄_grp = {m_grp:.4f}, S²_grp = {s2_grp:.4f}")
print(f"Похибка: Δx̄ = {abs(m_grp - d2['x̄']):.4f} ({abs(m_grp - d2['x̄']) / d2['x̄'] * 100:.3f} %), "
      f"ΔS² = {abs(s2_grp - d2['S²']):.4f} ({abs(s2_grp - d2['S²']) / d2['S²'] * 100:.3f} %)")

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(edges[:-1], p, width=h, align="edge", edgecolor="black", alpha=0.6, label="гістограма pᵢ = wᵢ/h")
ax.set_xlabel(TITLE)
ax.set_ylabel("Щільність відносних частот pᵢ")
ax2 = ax.twinx()
ax2.plot(mids, counts, "o-", color="red", label="полігон частот nᵢ")
ax2.set_ylabel("Частота nᵢ")
ax2.set_ylim(0, counts.max() * 1.1)
ax.set_ylim(0, p.max() * 1.1)
fig.legend(loc="upper right", bbox_to_anchor=(0.88, 0.88))
ax.set_title("Блок 2. Гістограма та полігон частот (k = 8)")
fig.tight_layout()
fig.savefig("graphics/block2_histogram.png", dpi=150)

print("\nБлок 3. Детекція та фільтрація викидів")
out = np.random.uniform(d2["x̄"] + 5 * d2["S"], d2["x̄"] + 7 * d2["S"], 10)
dirty = np.concatenate([x, out])
print("Додані аномалії:", np.round(np.sort(out), 2))
q1, q3 = np.percentile(dirty, [25, 75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print(f"Q1 = {q1:.4f}, Q3 = {q3:.4f}, IQR = {iqr:.4f}, межі [{low:.4f}; {high:.4f}]")
mask = (dirty >= low) & (dirty <= high)
clean = dirty[mask]
print("Видалено значень:", (~mask).sum(), np.round(np.sort(dirty[~mask]), 2))
table = pd.DataFrame({"вихідна (200)": describe(x), f"dirty ({len(dirty)})": describe(dirty),
                      f"clean ({len(clean)})": describe(clean)}).loc[["x̄", "S", "x̃", "IQR"]]
print(table)
print(f"Зсув через викиди: x̄ на {describe(dirty)['x̄'] - d2['x̄']:.2f}, x̃ на {np.median(dirty) - d2['x̃']:.2f}")

fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
ax[0].boxplot(dirty)
ax[0].set_xticks([1], ["dirty"])
ax[0].set_ylabel(TITLE)
ax[0].set_title("Boxplot з викидами")
ax[1].boxplot(clean)
ax[1].set_xticks([1], ["clean"])
ax[1].set_ylabel(TITLE)
ax[1].set_title("Boxplot після фільтрації")
fig.suptitle("Блок 3. Детекція викидів за правилом 1,5·IQR")
fig.tight_layout()
fig.savefig("graphics/block3_boxplot.png", dpi=150)

print("\nБлок 4. Варіант 4: час реакції UI, n = 150")
ui = np.random.lognormal(np.log(65), 0.35, 150)
Q1, Q2, Q3 = np.percentile(ui, [25, 50, 75])
IQR = Q3 - Q1
print(f"Q1 = {Q1:.4f}, Q2 = x̃ = {Q2:.4f}, Q3 = {Q3:.4f}, IQR = {IQR:.4f}, верхня межа = {Q3 + 1.5 * IQR:.4f}")
show("Характеристики", describe(ui))
slow = (ui > 100).sum()
print(f"Затримок понад 100 мс: {slow} з 150, частка = {slow / 150:.4f}")
print("Викиди за IQR:", np.round(np.sort(ui[ui > Q3 + 1.5 * IQR]), 2))

fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
ax[0].boxplot(ui, orientation="horizontal")
ax[0].axvline(100, color="red", ls="--", label="поріг 100 мс")
ax[0].set_yticks([1], ["UI"])
ax[0].set_xlabel("Час реакції, мс")
ax[0].set_title("Boxplot")
ax[0].legend()
ax[1].hist(ui, bins=k, edgecolor="black", alpha=0.7, label="частоти")
ax[1].axvline(100, color="red", ls="--", label="поріг 100 мс")
ax[1].set_xlabel("Час реакції, мс")
ax[1].set_ylabel("Частота")
ax[1].set_title("Гістограма")
ax[1].legend()
fig.suptitle("Блок 4. Час реакції UI")
fig.tight_layout()
fig.savefig("graphics/block4_ui.png", dpi=150)
plt.show()
