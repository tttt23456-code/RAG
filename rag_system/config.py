"""
项目配置文件
"""

# 模型配置
MODEL_NAME = "gpt-oss:20b"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LOCAL_EMBEDDING_MODEL_PATH = "./models/all-MiniLM-L6-v2"

# 文件路径配置
KNOWLEDGE_BASE_PATH = "../file"
PROCESSED_DOCS_PATH = "./processed_docs.json"

# 文本分割配置
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# 检索配置
TOP_K_RESULTS = 4