# Worked window example

The animation uses a unit-period input \(F(t)=1+0.55\cos(2\pi t)+0.15\sin(4\pi t)\), \(p=0.7\), \(q=2\), and \(I=[-1/2,1/2]\). The upper graph plots the translated input and the fixed window. Its shaded band is one period. The window is the convolution of the interval indicator with a rescaled normalized sinc-to-the-fourth kernel of type \(A=32\). This kernel decays quickly enough for these two exponents. The proof uses a Schwartz kernel to cover arbitrarily small positive exponents.

The lower graph plots the relative errors for each exponent and their sum, approximated by quadrature on \([-3,3]\). The horizontal line is the mean sampled sum. The final frame marks the shift that minimizes the sampled sum. The actual proof uses the continuous average and includes the whole real line.

Rebuild with Python and Pillow 10.1 or later from the repository root.

    python3 figures/draw_guide.py
