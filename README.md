# Utility Function Comparison – Risk Attitudes

![utility functions](./utility_functions_risk_comparison.png)

Prerequisites:
- Docker & bash

Usage:
```
./run main.py
```

## What?!

This project visualizes utility functions for three different risk profiles using the **St. Petersburg game** (limited to 10 coin tosses):

- **Risk-Seeking**
- **Risk-Neutral (Linear)**
- **Risk-Averse**

The goal is to model how individuals subjectively value uncertain outcomes, using normalized utility functions.

---

## ⚙️ What This Code Does

It constructs utility functions `U(x)` defined over the domain [2€, 1024€], normalized such that:

- `U(2) = 0`
- `U(1024) = 1`

Each utility function is assumed to follow a normalized **power utility form**:

```

U(x) = (x^a - 2^a) / (1024^a - 2^a)

```

The script solves for the exponent `a` such that:

```

E[U(x)] = U(CE)

```

Where:

- `U(x)` is the utility function we want to determine
- `E[U(x)]` is the **expected utility** of the gamble, calculated as:

```

E[U(x)] = sum over all outcomes: probability(x) * U(x)

```

- `CE` is the **certainty equivalent** — the amount of money that makes a person indifferent between receiving `CE` for sure and taking the gamble

This equation ensures that the person is indifferent between the gamble and the sure amount `CE`.

---

## 📊 The St. Petersburg Gamble (10 Tosses)

The game pays `2^k` euros if the first heads appears on toss number `k`. Limiting to 10 tosses gives:

- Possible outcomes: `[2, 4, 8, ..., 1024]` -> `x_k`
- Corresponding probabilities: `[1/2, 1/4, 1/8, ..., 1/1024]` -> `p_k`

The expected value (EV) of this gamble is:

```

EV = sum(p_k * x_k) = 10 €

```

---

## 🧮 Relative Certainty Equivalents (CEs)

The script compares three utility profiles:

| Type         | CE Value   | CE as a Multiple of EV | Curve Shape |
| ------------ | ---------- | ---------------------- | ----------- |
| Risk-Seeking | `0.8 * EV` | CE < EV                | Convex      |
| Risk-Neutral | `1.0 * EV` | CE = EV                | Linear      |
| Risk-Averse  | `1.5 * EV` | CE > EV                | Concave     |

Each curve is computed by solving the `E[U(x)] = U(CE)` equation for its respective CE.

---

## 🔁 Comparison with Empirical CE Elicitation (Professor's Method)

Prof's method involves constructing the utility curve step by step by asking:

> "What certain amount (CE) makes you indifferent between a 50/50 gamble between amount A and amount B?"

For example:

- Gamble: 50% chance of 2€, 50% chance of 1024€
  → You say CE = 400€
- Next: 50% chance of 2€, 50% chance of 400€
  → You say CE = 150€
- And so on...

This method builds many (x, U(x)) points empirically. It does **not assume any functional form**, and instead captures your actual risk preferences at different points.

**In contrast**, the method used in this code:

- Assumes a single, global utility function (power-based)
- Uses only **one CE** to model your entire attitude toward risk
- Solves for the exponent `a` in the equation `E[U(x)] = U(CE)`

Each approach has its strengths:

| Method            | Description                               | Pros                           | Cons                              |
| ----------------- | ----------------------------------------- | ------------------------------ | --------------------------------- |
| Parametric (this) | Uses one CE to model entire utility curve | Simple, compact, math-friendly | Assumes constant risk preferences |
| Empirical (Prof)  | Uses many CEs for many gambles            | Realistic, flexible            | Harder to model or simulate       |
