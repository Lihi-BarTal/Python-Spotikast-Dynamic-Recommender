import itertools
import numpy as np


class Recommender:
    def __init__(self, n_weeks: int, n_users: int, prices: np.array, budget: int):
        self.n_rounds = n_weeks
        self.n_users = n_users
        self.item_prices = prices
        self.budget = budget
        # Added attributes:
        self.n_items = len(self.item_prices)
        self.alpha = np.ones((n_users, self.n_items))
        self.beta = np.ones((n_users, self.n_items))
        self.recom_for_users = np.zeros((self.n_users), dtype=int)

    def recommend(self) -> np.array:
        # Step 1 : sampling each Beta distribution
        sample = np.random.beta(self.alpha, self.beta)
        mean_score = 0.1 * (self.alpha / (self.alpha + self.beta))
        pred_pod_user = sample + mean_score

        # Step 2 : finding the subset of podcasts (within the budget) that maximizes profit
        max_subset = []
        max_profit = -1
        all_pods = list(range(self.n_items))
        for k in range(1, len(self.item_prices) + 1):
            for subset in itertools.combinations(all_pods, k):
                subst_cost = sum(self.item_prices[p] for p in subset)
                if subst_cost <= self.budget:
                    subset_reward = sum(max([pred_pod_user[u][p] for p in subset])
                                        for u in range(self.n_users))
                    if subset_reward > max_profit:
                        max_profit = subset_reward
                        max_subset = subset
        selected_pods = list(max_subset)

        # Step 3 : matching each user the best podcast within the selected subset
        for user in range(self.n_users):
            self.recom_for_users[user] = max(selected_pods, key=lambda p: pred_pod_user[user][p])

        # Step 4 : returning final recommendation
        return self.recom_for_users

    def update(self, results: np.array):
        for u in range(self.n_users):
            item = self.recom_for_users[u]
            if results[u] == 0:
                self.beta[u, item] += 1
            else:
                self.alpha[u, item] += 1