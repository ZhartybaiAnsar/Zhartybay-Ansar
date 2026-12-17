import marimo

app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    return mo, np


@app.cell
def _(np):
    rng = np.random.default_rng(42)
    consumption = rng.lognormal(mean=np.log(600), sigma=0.45, size=1_000_000)
    return (consumption,)


@app.cell
def _(consumption, mo, np):
    # Бір есептің нәтижесін салыстыру: орташа (Python цикл мен NumPy)
    xs = consumption.tolist()
    s = 0.0
    for x in xs:
        s += x
    mean_loop = s / len(xs)
    mean_np = consumption.mean()
    mo.md(
        f"""
        **Орташа (Python цикл):** {mean_loop:.6f}  
        **Орташа (NumPy):** {mean_np:.6f}  
        **Сәйкес:** {np.isclose(mean_loop, mean_np)}
        """
    )
    return


@app.cell
def _(mo):
    z_cut = mo.ui.slider(
        start=0.0, stop=3.0, step=0.1, value=1.0, label="«Жоғары» белгісі үшін z-шегі"
    )
    z_cut
    return (z_cut,)


@app.cell
def _(consumption):
    z = (consumption - consumption.mean()) / consumption.std()
    return (z,)


@app.cell
def _(mo, np, z, z_cut):
    # Слайдерді өзгерткенде осы ұяшық пен оған тәуелді ұяшықтар автоматты жаңарады
    label = np.where(z > z_cut.value, "жоғары", "қалыпты")
    share_high = (label == "жоғары").mean()
    mo.md(f"z > **{z_cut.value}** болғанда «жоғары» үлесі: **{share_high:.2%}**")
    return (share_high,)


@app.cell
def _(mo, share_high):
    mo.md(f"Тәуелді ұяшық: «қалыпты» үлесі = **{1 - share_high:.2%}**")
    return


if __name__ == "__main__":
    app.run()
