import numpy as np
import random

class StudentEnvironment:
    def __init__(self, knowledge_level):
        self.initial_knowledge = knowledge_level

    def reset(self):
        self.knowledge = self.initial_knowledge
        self.engagement = random.uniform(0.6, 0.9)
        self.comfort = random.uniform(0.6, 0.9)
        self.fatigue = random.uniform(0.1, 0.3)
        return np.array([self.knowledge, self.engagement,
                         self.comfort, self.fatigue], dtype=np.float32)

    def step(self, action, score_ratio):
        difficulty = action + 1
        learning_gain = score_ratio * (1 - self.fatigue)

        self.knowledge += 0.1 * learning_gain
        self.engagement += 0.05 * learning_gain
        self.comfort += 0.03 * learning_gain
        self.fatigue += 0.02 * difficulty

        self.knowledge = min(self.knowledge, 1)
        self.engagement = min(self.engagement, 1)
        self.comfort = min(self.comfort, 1)
        self.fatigue = min(self.fatigue, 1)

        return np.array([self.knowledge, self.engagement,
                         self.comfort, self.fatigue], dtype=np.float32), learning_gain