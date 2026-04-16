"""
Configuration settings for Email Generation Assistant
"""

# Model settings
DEFAULT_MODEL = "gpt-3.5-turbo"
EVALUATION_MODEL = "gpt-3.5-turbo"

# Temperature settings
GENERATION_TEMPERATURE = 0.7  # Higher for more creative, varied outputs
EVALUATION_TEMPERATURE = 0.3  # Lower for consistent evaluation

# Token limits
MAX_EMAIL_TOKENS = 500
MAX_EVALUATION_TOKENS = 100

# Evaluation settings
METRICS_TO_USE = [
    "metric_1_fact_incorporation",
    "metric_2_tone_consistency", 
    "metric_3_clarity_effectiveness"
]

# Scenario count
TOTAL_SCENARIOS = 10

# Output directories
OUTPUT_DIR = "/Users/apple/Desktop/chat\ assisstant/output"
DATA_DIR = "/Users/apple/Desktop/chat\ assisstant/data"
METRICS_DIR = "/Users/apple/Desktop/chat\ assisstant/metrics"
SRC_DIR = "/Users/apple/Desktop/chat\ assisstant/src"
