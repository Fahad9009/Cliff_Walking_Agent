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

git clone https://github.com/Fahad9009/Cliff_Walking_Agent.git
cd Cliff_Walking_Agent
pip install -r requirements.txt


📊 Results

SARSA learns a safer path avoiding the cliff.

Q-learning converges to the optimal path but risks falling off the cliff during exploration.

📂 Project Structure

cliffwalking-agent/
│── SARSA.py
│── Q_learning.py
│── requirements.txt
│── README.md
│── .gitignore



📜 License

MIT License
