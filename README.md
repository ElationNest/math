# math

Tiny collection of math (and hard sciences) tools to explore with a 10th grader.

- Language: Python 3.10+
- Goal: keep it simple, no heavy dependencies. Optional plotting if `matplotlib` is installed.

## structure
- `src/` simple Python scripts
- `notebooks/` (optional) Jupyter notebooks you add later
- `docs/` short notes/links

## run
```powershell
# from this folder
python .\src\parabola.py --a 1 --b 0 --c 0 --x-min -5 --x-max 5 --step 1
```

If matplotlib is installed, a quick plot window will appear; otherwise it just prints values.
