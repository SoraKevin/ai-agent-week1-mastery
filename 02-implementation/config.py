"""
Configuration file for AI Agent Week 1 Learning
配置文件：API Keys, 模型设置, 日志等
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ========== Project Paths ==========
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
LOGS_DIR = PROJECT_ROOT / "06-debug" / "logs"
CACHE_DIR = PROJECT_ROOT / ".cache"

# Create directories if not exist
for directory in [DATA_DIR, LOGS_DIR, CACHE_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# ========== LLM Models Configuration ==========

# Minimax Configuration (Main Model)
MINIMAX_API_KEY = os.getenv("MINIMAX_API_KEY", "")
MINIMAX_MODEL = "minimax-01"

# OpenAI Configuration (Optional)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = "gpt-4"

# Claude Configuration (Optional)
CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY", "")
CLAUDE_MODEL = "claude-3-opus-20240229"

# Ollama Configuration (Local)
OLLAMA_MODEL = "mistral"
OLLAMA_URL = "http://localhost:11434"

# ========== LLM Parameters ==========

class LLMConfig:
    """LLM调用的通用参数"""
    temperature = 0.7
    max_tokens = 2000
    top_p = 0.9

# ========== Agent Configuration ==========

class AgentConfig:
    """Agent通用配置"""
    MAX_ITERATIONS = 10
    TIMEOUT = 300
    VERBOSE = True
    OPS_AGENT_OUTPUT_COUNT = 3

# ========== Validation Function ==========

def validate_config():
    """验证配置有效性"""
    warnings = []
    
    if not MINIMAX_API_KEY:
        warnings.append("⚠️  MINIMAX_API_KEY not set")
    
    if not OPENAI_API_KEY:
        warnings.append("ℹ️  OPENAI_API_KEY not set (optional)")
    
    return warnings

if __name__ == "__main__":
    print("🔧 Configuration Validation")
    print("=" * 50)
    
    warnings = validate_config()
    
    if warnings:
        for w in warnings:
            print(w)
    else:
        print("✅ All configurations valid!")
