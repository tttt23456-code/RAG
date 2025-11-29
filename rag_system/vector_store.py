"""
向量存储管理器
负责文档的向量化存储和检索
"""

import json
import os
import numpy as np
import faiss
from typing import List, Dict, Tuple

from .config import CHUNK_SIZE, CHUNK_OVERLAP


class VectorStoreManager:
    """向量存储管理器类"""
    
    def __init__(self):
        """初始化向量存储管理器"""
        # 使用简单的哈希向量化方法作为备选方案
        print("使用简化向量化方法初始化向量存储管理器")
        
        # 初始化FAISS索引，使用128维向量
        self.dimension = 128
        self.index = faiss.IndexFlatL2(self.dimension)
        
        # 存储文档元数据
        self.documents = []
        self.metadatas = []
    
    def _simple_hash_vector(self, text: str) -> np.ndarray:
        """
        使用简单哈希方法将文本转换为向量
        
        Args:
            text (str): 输入文本
            
        Returns:
            np.ndarray: 向量表示
        """
        # 创建一个128维的向量
        vector = np.zeros(self.dimension, dtype=np.float32)
        
        # 使用字符的ASCII值创建哈希
        for i, char in enumerate(text[:self.dimension]):
            vector[i] = ord(char) / 255.0
            
        # 对于较长的文本，使用简单哈希
        if len(text) > self.dimension:
            hash_val = hash(text) % (2**32)
            for i in range(self.dimension):
                vector[i] = (hash_val >> i) & 1
                
        return vector
    
    def add_documents(self, documents: List[Dict[str, str]]) -> None:
        """
        将文档添加到向量存储中
        
        Args:
            documents (List[Dict[str, str]]): 文档列表，每个元素包含filename和content
        """
        texts = []
        metadatas = []
        
        for doc in documents:
            # 将长文档分割成块
            chunks = self._split_text(doc['content'])
            
            for j, chunk in enumerate(chunks):
                texts.append(chunk)
                metadatas.append({
                    "source": doc['filename'],
                    "chunk": j
                })
        
        try:
            # 生成向量表示
            embeddings = []
            for text in texts:
                vector = self._simple_hash_vector(text)
                embeddings.append(vector)
            
            embeddings = np.array(embeddings)
            
            # 添加到FAISS索引
            self.index.add(embeddings.astype('float32'))
            
            # 存储文档和元数据
            self.documents.extend(texts)
            self.metadatas.extend(metadatas)
            
            print(f"成功添加 {len(texts)} 个文档块到向量存储中")
        except Exception as e:
            print(f"添加文档时出错: {e}")
    
    def _split_text(self, text: str) -> List[str]:
        """
        将文本分割成块
        
        Args:
            text (str): 要分割的文本
            
        Returns:
            List[str]: 分割后的文本块列表
        """
        sentences = text.split('.')
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            if len(current_chunk) + len(sentence) <= CHUNK_SIZE:
                current_chunk += sentence + "."
            else:
                if current_chunk:
                    chunks.append(current_chunk)
                current_chunk = sentence + "."
                
                # 如果当前块太长，强制分割
                if len(current_chunk) > CHUNK_SIZE:
                    chunks.append(current_chunk[:CHUNK_SIZE])
                    current_chunk = current_chunk[CHUNK_SIZE:]
        
        if current_chunk:
            chunks.append(current_chunk)
            
        return chunks
    
    def search(self, query: str, top_k: int = 4) -> List[Tuple[str, Dict, float]]:
        """
        搜索与查询最相关的文档片段
        
        Args:
            query (str): 查询文本
            top_k (int): 返回结果数量
            
        Returns:
            List[Tuple[str, Dict, float]]: 相关文档片段列表，每个元素包含文本、元数据和相似度得分
        """
        try:
            # 生成查询向量
            query_vector = self._simple_hash_vector(query)
            
            # 执行搜索
            distances, indices = self.index.search(query_vector.reshape(1, -1).astype('float32'), top_k)
            
            # 整理结果
            formatted_results = []
            for i in range(len(indices[0])):
                idx = indices[0][i]
                if idx < len(self.documents):
                    formatted_results.append((
                        self.documents[idx],
                        self.metadatas[idx],
                        float(distances[0][i])
                    ))
                
            return formatted_results
        except Exception as e:
            print(f"搜索时出错: {e}")
            return []


# 测试代码
if __name__ == "__main__":
    vsm = VectorStoreManager()
    print("向量存储管理器初始化成功")