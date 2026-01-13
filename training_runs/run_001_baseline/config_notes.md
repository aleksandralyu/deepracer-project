# Training Run 001 - Baseline Configuration

## Date
2026-01-13

## Objective
Establish baseline performance with documented center-line following strategy.

## Configuration Details

### Reward Function Strategy
- **Focus:** Center-line proximity + steering smoothness
- **No speed incentive:** Car will prioritize stability over speed
- **Expected behavior:** Slow, cautious, stable driving

### Action Space
- **15 discrete actions** (3 speeds × 5 steering angles)
- **Speeds:** 0.6 m/s (slow), 1.0 m/s (moderate), 1.5 m/s (fast)
- **Steering:** -30°, -15°, 0°, +15°, +30°
- **Rationale:** Provides variety for learning speed adaptation

### Hyperparameters
- **Algorithm:** PPO (Proximal Policy Optimization)
- **Episodes:** Max 1000 (~8-10 hours on c7i-flex.large CPU)
- **Batch size:** 64 (optimized for CPU)
- **Learning rate:** 0.0003 (standard)

## Hypothesis
Car will learn to complete laps consistently but slowly, staying near center line with minimal crashes.

## Expected Results
- **Completion rate:** High (>90%)
- **Average speed:** Low (~0.8 m/s)
- **Crashes per trial:** <5
- **Lap time:** Slow (>2 minutes per lap)

## Results
*[To be filled after training completes]*

## Next Steps
*[To be determined based on results]*