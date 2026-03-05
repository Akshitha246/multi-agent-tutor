import torch
import torch.optim as optim
import random
import matplotlib.pyplot as plt
from collections import deque

from database import load_database, save_database
from environment import StudentEnvironment
from model import Policy
from content_generator import generate_content

db = load_database()

print("🎓 Intelligent Offline RL Tutor")
student_name = input("Enter username: ")

if student_name not in db:
    db[student_name] = {"knowledge": 0.5, "sessions": []}

subject = input("Enter subject (AI/Math): ")

env = StudentEnvironment(db[student_name]["knowledge"])
policy = Policy()
optimizer = optim.Adam(policy.parameters(), lr=0.001)

memory = deque(maxlen=2000)

def compute_reward(learning, state):
    knowledge, engagement, comfort, fatigue = state
    return 0.4*learning + 0.2*engagement + 0.2*comfort - 0.2*fatigue

episodes = 5
reward_history = []

for ep in range(episodes):

    state = torch.FloatTensor(env.reset())

    if random.random() < 0.5:
        action = random.randint(0, 2)
    else:
        action = torch.argmax(policy(state)).item()

    difficulty = action + 1
    print(f"\n🎯 Difficulty: {difficulty}")

    generate_content(subject, difficulty)

    score = int(input("Enter correct answers (0-7): "))
    score_ratio = score / 7

    next_state, learning = env.step(action, score_ratio)
    reward = compute_reward(learning, next_state)

    db[student_name]["sessions"].append({
        "difficulty": difficulty,
        "score": score,
        "reward": reward
    })

    reward_history.append(reward)

db[student_name]["knowledge"] = float(next_state[0])
save_database(db)

plt.plot(reward_history)
plt.title("Learning Curve")
plt.xlabel("Session")
plt.ylabel("Reward")
plt.show()