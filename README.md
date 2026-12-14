# EngiLocal Analytical Benchmarks & Deterministic Verification

Deterministic verification suite for closed-form mechanical, signal-processing, and publication-grade figure-encoding invariants used in [EngiLocal](https://engilocal.dev).

![EngiLocal Deterministic Cleanroom Demo](https://engilocal.dev/assets/promo/01_2Second_Engineering_Miracles_Animated.gif)

## Verified Analytical Invariants (`verify_benchmarks.py`)

Run the zero-dependency Python 3 verification script:

```bash
python3 verify_benchmarks.py
```

Checks covered:

1. **SDOF Vibration Transmissibility Crossover (ISO / Machinery Dynamics)**
   - Verifies $T(r = \sqrt{2}, \zeta) = 1.0$ across damping ratios $\zeta \in [0.02, 0.65]$ within IEEE-754 double precision ($< 10^{-12}$).
2. **Laminar Darcy-Weisbach Friction Identity**
   - Verifies $f \cdot Re = 64.0$ across laminar pipe flow regimes ($Re \in [100, 2100]$).
3. **Baseline TIFF 6.0 Little-Endian IFD Header & DPI Rational**
   - Constructs and verifies Little-Endian magic bytes (`49 49 2A 00`, IFD offset `8`) and IFD Tag `282` (`XResolution`, type `RATIONAL = 5`, count `1`) encoding `300 / 1` DPI without external imaging libraries.

## Engineering Specifications & Browser-RAM Workbenches

All tools run locally in browser memory with zero file uploads (offline-capable PWA):

- **Interactive Workbenches (43 tools):** [https://engilocal.dev](https://engilocal.dev)
  - 5x Pixel-Loupe 51-pt Common-X Curve Digitizer
  - 4-edge paper-grain Figure Label Eraser (0.00% curve-pixel tampering)
  - Pure-JS Baseline TIFF 6.0 (300/600 DPI) & IEEE/Nature Vector Plot Exporter
  - 4-line text -> compilable LaTeX TikZ Control Diagram Studio
  - 25 closed-form calculators (VDI 2230 bolted joints, ISO 286 fits, ISO 281 bearing life, IPC-2221 trace width, Hann-FFT coherent gain, ISO GUM uncertainty)
- **Solution Reference Tables:** [https://engilocal.dev/solutions/](https://engilocal.dev/solutions/)
- **Quick-Start Guide:** [https://engilocal.dev/guide.html](https://engilocal.dev/guide.html)
