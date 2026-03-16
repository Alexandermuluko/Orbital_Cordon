"""Project-wide configuration constants for tuning."""

# Reward tuning
# Reward and tuning defaults adjusted per experiment
CATCH_WEIGHT = 25.0
FORMATION_WEIGHT = 2.0
CLOSURE_WEIGHT = 3.0
# default surround threshold (will be interpreted relative to capture radius)
# lower multiplier forces pursuers to be closer before encirclement triggers
SURROUND_THRESHOLD_MULT = 1.5

# Evader behavior (weaken evader default to favor capture during retrains)
EVADER_GAIN = 0.10

# Misc (scaled for low-Earth-orbit rendezvous realism)
DEFAULT_DV_MAX = 0.2
# Distance penalty weight (penalize being far from evader)
# can be overridden at training time
# final default used for training runs
DISTANCE_PENALTY_WEIGHT = 0.002
# Keep a relatively high default so approach shaping is meaningful.
APPROACH_WEIGHT = 15.0
# Range (meters) over which formation/closure rewards are meaningful.
FORMATION_RANGE = 50.0

# Capture radius (meters) used for terminal capture bonus and surround thresholds
# Temporarily increased for learning; tighten for final eval below
# (final default used for recent training runs)
CAPTURE_RADIUS = 4.0

# Optional environment curriculum settings
# Use a tighter realistic initial spawn radius by default (LEO-relative scale)
INITIAL_SPAWN_RADIUS = 50
CURRICULUM_EPOCHS = 80
# Stronger default distance penalty to encourage closing
# Stronger default distance penalty to encourage closing
# Potential shaping multiplier (scale of potential-based shaping term)
POTENTIAL_WEIGHT = 30.0
# Potential shaping gamma for potential-based reward shaping
POTENTIAL_GAMMA = 0.99
# Far-field closure penalty settings
# Far radius: hard gate for closure/formation reward when too far
FAR_RADIUS = 200.0
# far-field closure penalty (kept small since we hard-gate closure reward)
FAR_CLOSURE_DISTANCE = 2000.0
FAR_CLOSURE_PENALTY = 50.0
# Temporarily increase capture radius for learning, tighten later for final eval

# Require this many consecutive timesteps inside `CAPTURE_RADIUS` to register a capture
CAPTURE_HOLD_STEPS = 5

# NOTE: POTENTIAL_WEIGHT set above to scale potential-based shaping
