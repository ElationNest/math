import argparse


def parabola(a: float, b: float, c: float, x: float) -> float:
    return a * x * x + b * x + c


def main():
    p = argparse.ArgumentParser(description="Compute y = ax^2 + bx + c over a range")
    p.add_argument("--a", type=float, default=1.0)
    p.add_argument("--b", type=float, default=0.0)
    p.add_argument("--c", type=float, default=0.0)
    p.add_argument("--x-min", type=float, default=-5)
    p.add_argument("--x-max", type=float, default=5)
    p.add_argument("--step", type=float, default=1)
    args = p.parse_args()

    xs = []
    ys = []
    x = args.__dict__["x_min"]
    while x <= args.__dict__["x_max"] + 1e-9:
        y = parabola(args.a, args.b, args.c, x)
        xs.append(x)
        ys.append(y)
        print(f"x={x:6.2f} -> y={y:8.3f}")
        x += args.step

    # Optional plotting if matplotlib is available
    try:
        import matplotlib.pyplot as plt  # type: ignore

        plt.figure(figsize=(6, 4))
        plt.plot(xs, ys, marker="o")
        plt.title(f"y = {args.a}x^2 + {args.b}x + {args.c}")
        plt.xlabel("x")
        plt.ylabel("y")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
    except Exception:
        # No matplotlib or headless: skip plotting
        pass


if __name__ == "__main__":
    main()
