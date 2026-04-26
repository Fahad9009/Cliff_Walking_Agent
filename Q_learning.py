import gymnasium as gym
import numpy as np
import random

alpha = 0.5
gamma = 0.99
epsilon = 0.1
episodes = 500

env = gym.make("CliffWalking-v1")
state, _ = env.reset()

# print(env.observation_space.n)
env.close()

Q = np.zeros((48, 4))

def epsilon_greedy(state):
    if random.random() < epsilon:
        return env.action_space.sample()
    else:
        return np.argmax(Q[state])
    
# TRAINING...

for episode in range(episodes):

    render = (episode % 50 == 0)

    if render:
        env = gym.make("CliffWalking-v1", render_mode="human")
    else:
        env = gym.make("CliffWalking-v1")
    done = False
    state, _ = env.reset()

    total_rewards = 0
    episode_len = 0

    while not done:
        action = epsilon_greedy(state)

        next_state, reward, terminate, truncate, _ = env.step(action)
        done = terminate or truncate

        #Q-learning update.
        Q[state, action] += alpha * ((reward + gamma * np.max(Q[next_state] - Q[state, action])))

        state = next_state

        total_rewards += reward
        episode_len += 1

print(f"episode : {episode+1}/500 & total reward : {total_rewards} & episode len : {episode_len}")
env.close()


# TESTING...

env = gym.make("CliffWalking-v1", render_mode = "human")
state, _ = env.reset()
done = False
total_reward = 0
episode_len = 0

while not done:
    action = np.argmax(Q[state])
    state, reward, terminated, truncated, _ = env.step(action)
    done = terminated or truncated

    total_reward += reward
    episode_len += 1

print(f"total reward : {total_reward} & episode_len : {episode_len}")
env.close()

# print(Q[35])
# print(Q[36])