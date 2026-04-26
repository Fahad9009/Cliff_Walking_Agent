CliffWalking Agent (SARSA & Q-Learning)

This repository contains reinforcement learning agents built to solve the CliffWalking-v1 environment from OpenAI Gym. Both SARSA (on-policy TD control) and Q-learning (off-policy TD control) are implemented, with modular training and testing scripts.

📌 Features

SARSA agent implementation

Q-learning agent implementation

Training and testing loops

Reward tracking and episode length logging

Modular code structure for easy extension

🚀 Installation

Clone the repository and install dependencies:

git clone https://github.com/your-username/cliffwalking-agent.git
cd cliffwalking-agent
pip install -r requirements.txt


📊 Results

SARSA learns a safer path avoiding the cliff.

Q-learning converges to the optimal path but risks falling off the cliff during exploration.

📂 Project Structure

cliffwalking-agent/
│── train_sarsa.py
│── train_qlearning.py
│── requirements.txt
│── README.md
│── .gitignore



📜 License

MIT License