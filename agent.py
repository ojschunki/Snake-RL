import random
from collections import defaultdict

class Agent:
    def __init__(self):
        self.n_games = 0
        self.epsilon = 0  # exploration
        self.gamma = 0.9  # discount rate
        self.alpha = 0.1  # learning rate

        # Q-table
        self.q_table = defaultdict(lambda: [0, 0, 0])  # 3 actions

    def get_state_key(self, state):
        return tuple(int(s) for s in state)

    def get_action(self, state):
        self.epsilon = max(0, 80 - self.n_games)  # exploration decreases

        if random.randint(0, 200) < self.epsilon:
            return random.randint(0, 2)
        else:
            state_key = self.get_state_key(state)
            return self.q_table[state_key].index(max(self.q_table[state_key]))

    def train_step(self, state, action, reward, next_state, done):
        state_key = self.get_state_key(state)
        next_state_key = self.get_state_key(next_state)

        q_old = self.q_table[state_key][action]
        q_next_max = max(self.q_table[next_state_key])

        q_new = q_old + self.alpha * (reward + self.gamma * q_next_max - q_old)

        self.q_table[state_key][action] = q_new