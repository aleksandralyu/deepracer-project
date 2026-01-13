# AWS DeepRacer Autonomous Racing Project

**Author:** Aleksandra Lyubarskaja  
**Course:** DLBAIPCV01 - Project: Computer Vision  
**University:** IU International University of Applied Sciences

## Project Overview

Training a reinforcement learning model for autonomous racing using AWS DeepRacer. The goal is to complete 3 laps on a track with obstacles as quickly as possible while minimizing crashes.

## Technical Stack

- **Platform:** AWS DeepRacer for Cloud (Community Edition)
- **Infrastructure:** AWS EC2 (g4dn.2xlarge with GPU)
- **RL Algorithms:** PPO (Proximal Policy Optimization) / SAC (Soft Actor-Critic)
- **Simulation:** Gazebo + RoboMaker
- **Computer Vision:** CNN-based perception from camera feed (160x120 grayscale)
- **Languages:** Python, Bash
- **Tools:** Docker, Git, Jupyter Notebooks

## Project Structure
```
deepracer-autonomous-racing/
├── reward_functions/       # Custom reward function implementations
├── action_spaces/          # Action space configurations
├── hyperparameters/        # Training hyperparameters
├── analysis/               # Jupyter notebooks for log analysis
├── results/                # Training results and metrics
├── report/                 # Academic report and documentation
└── scripts/                # Deployment and utility scripts
```

## Progress Tracker

- [x] Project setup and repository initialization
- [ ] EC2 instance deployment
- [ ] Baseline model training
- [ ] Obstacle avoidance implementation
- [ ] Hyperparameter optimization
- [ ] Final evaluation (3 trials × 3 laps)
- [ ] Academic report completion

## Results

Coming soon...

## 🔗 Resources

- [AWS DeepRacer Community](https://github.com/aws-deepracer-community)
- [DeepRacer for Cloud Documentation](https://aws-deepracer-community.github.io/deepracer-for-cloud/)
- [Research Paper: Deep RL for Autonomous Driving](https://www.mdpi.com/2078-2489/15/2/113)

## License

This project is part of academic coursework at IU International University.

---

**Status:** In Development | **Last Updated:** January 2026