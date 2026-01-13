"""
═══════════════════════════════════════════════════════════════════════════
AWS DEEPRACER REWARD FUNCTION - VERSION 1: BASELINE
═══════════════════════════════════════════════════════════════════════════

Project:    Autonomous Racing with Reinforcement Learning
Author:     Aleksandra Lyubarskaja
Date:       2026-01-13
Run:        run_001_baseline

STRATEGY:
    Simple center-line following with steering penalty to establish baseline
    performance. Prioritizes stability and track completion over speed.

HYPOTHESIS:
    The car will learn to complete laps consistently but slowly, staying
    close to the center line. Expected behavior: cautious, stable driving
    with minimal crashes.

KEY FEATURES:
    - Progressive distance-based rewards (closer to center = higher reward)
    - Steering angle penalty to prevent zigzag behavior  
    - No speed incentive (focus on learning track first)

PARAMETERS USED:
    - distance_from_center: Car's lateral distance from track centerline (m)
    - track_width: Total width of the track (m)
    - steering_angle: Current steering angle in degrees (-30 to +30)

EXPECTED WEAKNESSES:
    - Will likely drive very slowly (no speed reward)
    - May be overly cautious in turns
    - Abrupt reward transitions could slow learning

FOR ACADEMIC PAPER:
    This baseline serves as the control group for measuring improvements
    in subsequent iterations. Performance metrics from this run will be
    compared against speed-optimized and obstacle-avoiding versions.

═══════════════════════════════════════════════════════════════════════════
"""

def reward_function(params):
    """
    Calculate reward based on center-line proximity and steering smoothness.
    
    Args:
        params (dict): Dictionary containing simulation parameters
        
    Returns:
        float: Reward value between 0.001 and 1.0
    """
    
    # STEP 1: Extract relevant parameters from simulation
    distance_from_center = params['distance_from_center']  # meters
    track_width = params['track_width']                    # meters
    steering_angle = abs(params['steering_angle'])         # degrees (absolute)
    
    
    # STEP 2: Define center-line proximity zones
    # We divide the track into zones based on distance from center.
    # Cars staying in inner zones get higher rewards.
    
    # Zone 1: Excellent - within 10% of center (e.g., 0.3m on 3m track)
    marker_excellent = 0.1 * track_width
    
    # Zone 2: Good - within 25% of center (e.g., 0.75m on 3m track)
    marker_good = 0.25 * track_width
    
    # Zone 3: Acceptable - within 50% of center (e.g., 1.5m on 3m track)
    marker_acceptable = 0.5 * track_width
    
    # Beyond Zone 3: Poor - close to track edge, likely to crash
    
    
    # STEP 3: Calculate base reward based on position
    # Progressive reward system: closer to center = exponentially better
    
    if distance_from_center <= marker_excellent:
        # EXCELLENT: Car is very close to center line
        base_reward = 1.0
        
    elif distance_from_center <= marker_good:
        # GOOD: Car is reasonably centered
        base_reward = 0.5
        
    elif distance_from_center <= marker_acceptable:
        # ACCEPTABLE: Car is on track but drifting
        base_reward = 0.1
        
    else:
        # POOR: Car is near edge, likely about to crash
        # Give minimal reward to discourage this behavior
        base_reward = 1e-3  # 0.001
    
    
    # STEP 4: Apply steering penalty for smooth driving
    # Excessive steering causes zigzag behavior and slower lap times.
    # We penalize aggressive steering to encourage smooth, efficient paths.
    
    # Threshold based on our action space (max steering is 30°)
    # 15° is halfway point - beyond this is considered aggressive
    STEERING_THRESHOLD = 15.0  # degrees
    
    if steering_angle > STEERING_THRESHOLD:
        # Apply 20% penalty for aggressive steering
        # This encourages the car to use gentler steering angles
        steering_penalty = 0.8
    else:
        # No penalty for smooth steering
        steering_penalty = 1.0
    
    # Apply the penalty to base reward
    final_reward = base_reward * steering_penalty
    
    
    # STEP 5: Return final reward
    # Must return a float value
    # Range: 0.001 (worst) to 1.0 (perfect)
    
    return float(final_reward)



# TESTING & DEBUGGING NOTES
"""
Example scenarios to validate reward function logic:

Scenario 1: Perfect center driving, no steering
    - distance_from_center = 0.05 (very close)
    - steering_angle = 0
    - Expected reward: 1.0 ✓

Scenario 2: Slightly off-center, gentle steering
    - distance_from_center = 0.4 (marker_good zone)
    - steering_angle = 10
    - Expected reward: 0.5 * 1.0 = 0.5 ✓

Scenario 3: Off-center, aggressive steering (zigzag)
    - distance_from_center = 0.4
    - steering_angle = 20
    - Expected reward: 0.5 * 0.8 = 0.4 ✓

Scenario 4: Near edge, about to crash
    - distance_from_center = 1.6 (beyond acceptable)
    - steering_angle = 25
    - Expected reward: 0.001 * 0.8 = 0.0008 ✓
"""

# KNOWN LIMITATIONS & FUTURE IMPROVEMENTS
"""
Current Limitations:
1. No speed incentive - car will drive slowly
2. Abrupt reward transitions between zones (could be smoothed)
3. Steering threshold is fixed (should adapt to action space)
4. No consideration of progress/waypoints
5. No obstacle avoidance logic

Planned Improvements for v2:
1. Add speed reward component (faster on straights, slower in turns)
2. Smooth reward transitions using continuous functions
3. Dynamic steering threshold based on track curvature
4. Progress-based rewards to encourage forward movement
5. Obstacle proximity penalties

    Version history and improvement rationale will demonstrate
    iterative problem-solving and systematic optimization approach.
"""