import gymnasium as gym
import numpy as np
import random

env = gym.make("CliffWalking-v1")

print(env.observation_space.n)
print(env.action_space.n)

starting_state, _ = env.reset()
print(starting_state)

env.close()


gamma = 0.99
alpha = 0.5
epsilon = 0.1 # 10% eplore 90% exploit
episodes = 500


# Q-table => stores Q-values
Q = np.zeros((48, 4)) # cuz cliff grid has 48 rows, 4 cols

# Policy - epsilon-greedy : state -> action
def epsilon_greedy(state):
  if random.random() < epsilon:
    return env.action_space.sample() # random action => EXPLORE
  else:
    return np.argmax(Q[state]) # max(best) value => EXPLOIT
  
print(env.observation_space.n)
print(env.action_space.n)

starting_state, _ = env.reset()
print(starting_state)

env.close()

#TRAINING...

for episode in range(episodes):

    render = (episode % 50 == 0)
    
    if render:
        env = gym.make("CliffWalking-v1", render_mode="human")
        print(f"rendering env for episode{episode+1}")
    else:
        env = gym.make("CliffWalking-v1")
        
    done = False # terminate 
    state, _ = env.reset() # curr state
    action = epsilon_greedy(state)

    total_reward = 0 #per eps
    episode_len = 0 #total moves

    while not done:
        next_state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated
        next_action = epsilon_greedy(next_state)

        #SARSA UPDATE
        Q[state, action] += alpha*(reward + gamma * (Q[next_state, next_action] - Q[state, action]))

        state = next_state
        action = next_action

        total_reward += reward
        episode_len += 1

    print(f"episode={episode+1}/500: Total reward : {total_reward} & episode_len : {episode_len}")
    env.close()

# TESTING...

env = gym.make("CliffWalking-v1", render_mode = "human")
state, _ = env.reset()
done = False
total_reward = 0
episode_len = 0

while not done:
  action = np.argmax(Q[state])
  state, reward, terminated, truncated, _ = env.step(action) # here we wrote new_state as state so that state gets updated after 1loop
  done = terminated or truncated

  total_reward += reward
  episode_len += 1

print(f"total reward : {total_reward} & episode_len : {episode_len}")
env.close()