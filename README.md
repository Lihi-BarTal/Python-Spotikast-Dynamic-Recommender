# 🎧 Spotikast Dynamic Recommender (Thompson Sampling)

**Python implementation for E-Commerce Recommender Systems**

## 🎯 Solution Core

This project solves the **Exploration/Exploitation** challenge for a cold-start platform (Spotikast) to **maximize cumulative user enjoyment** .

The solution is highly effective because it integrates two key components:

1.  **Thompson Sampling :**
    * **Purpose:** Dynamically balances the need to try new podcasts (Exploration) with recommending proven winners (Exploitation).
    * **Mechanism:** Updates each (user, podcast) success rate based on a Beta distribution (parameters $\alpha$ and $\beta$).

2.  **Optimal Subset Selection (Budget Optimization):**
    * **Purpose:** Ensures the selection of the most profitable subset of podcasts to produce, given a fixed budget constraint.
    * **Mechanism:** Performs an **Exhaustive Search (using `itertools.combinations`)** to find the maximal expected profit within the available cost.

## 📄 Key Files

| File Name | Description |
| :--- | :--- |
| **`spotikast_recommender.py`** | **The main implementation.** Contains the `Recommender` class with the Thompson Sampling logic and optimal subset selection. |
| **`solution_approach.pdf`** | **Full Technical Analysis.** Detailed document outlining the mathematical justification for the **Thompson Sampling adaptation** (the weighted sampling/mean score) and optimization strategy. |
