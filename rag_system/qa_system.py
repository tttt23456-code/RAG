"""
问答系统主类
整合文档处理、向量存储和问答功能
"""

import json
import os
from typing import List, Dict, Tuple

from .document_processor import load_all_documents
from .vector_store import VectorStoreManager
from .config import KNOWLEDGE_BASE_PATH, PROCESSED_DOCS_PATH

class QuestionAnsweringSystem:
    """问答系统主类"""
    
    def __init__(self):
        """初始化问答系统"""
        try:
            self.vector_store = VectorStoreManager()
        except Exception as e:
            print(f"初始化向量存储管理器时出错: {e}")
            raise e
        
        self.processed_docs = []
        
        # 加载已处理的文档（如果存在）
        self._load_processed_docs()
    
    def initialize_knowledge_base(self, force_rebuild: bool = False) -> None:
        """
        初始化知识库
        
        Args:
            force_rebuild (bool): 是否强制重新构建知识库
        """
        # 检查是否需要重新构建知识库
        if not force_rebuild and self.processed_docs and \
           os.path.exists(PROCESSED_DOCS_PATH):
            print("知识库已存在，跳过初始化...")
            return
        
        print("正在初始化知识库...")
        
        # 加载所有文档
        print("正在加载文档...")
        try:
            documents = load_all_documents(KNOWLEDGE_BASE_PATH)
        except Exception as e:
            print(f"加载文档时出错: {e}")
            return
        
        if not documents:
            print("未找到任何支持的文档文件")
            return
        
        print(f"成功加载 {len(documents)} 个文档")
        
        # 将文档添加到向量存储中
        print("正在构建向量存储...")
        try:
            self.vector_store.add_documents(documents)
        except Exception as e:
            print(f"构建向量存储时出错: {e}")
            return
        
        # 保存处理后的文档
        self.processed_docs = documents
        self._save_processed_docs()
        
        print("知识库初始化完成!")
    
    def _load_processed_docs(self) -> None:
        """加载已处理的文档"""
        if os.path.exists(PROCESSED_DOCS_PATH):
            try:
                with open(PROCESSED_DOCS_PATH, 'r', encoding='utf-8') as f:
                    self.processed_docs = json.load(f)
                print("已加载已处理的文档")
            except Exception as e:
                print(f"加载已处理文档时出错: {e}")
                self.processed_docs = []
    
    def _save_processed_docs(self) -> None:
        """保存已处理的文档"""
        try:
            with open(PROCESSED_DOCS_PATH, 'w', encoding='utf-8') as f:
                json.dump(self.processed_docs, f, ensure_ascii=False, indent=2)
            print("已保存处理后的文档")
        except Exception as e:
            print(f"保存处理后文档时出错: {e}")
    
    def answer_question(self, question: str, top_k: int = 4) -> Dict:
        """
        回答问题
        
        Args:
            question (str): 用户问题
            top_k (int): 检索的相关文档数量
            
        Returns:
            Dict: 包含答案和相关源信息的字典
        """
        try:
            # 搜索相关文档片段
            print(f"正在搜索与问题相关的文档: '{question}'")
            results = self.vector_store.search(question, top_k)
        except Exception as e:
            print(f"搜索文档时出错: {e}")
            return {
                "answer": "抱歉，搜索文档时出现错误。",
                "sources": []
            }
        
        if not results:
            return {
                "answer": "抱歉，我没有找到相关信息来回答您的问题。",
                "sources": []
            }
        
        # 构建上下文
        context = "\n\n".join([doc[0] for doc in results])
        sources = [doc[1]['source'] for doc in results]
        
        # 生成答案（这里简化为直接返回相关文档片段）
        # 在实际应用中，这里会调用大语言模型生成答案
        answer = f"根据知识库中的信息，相关的内容如下：\n\n{context}"
        
        return {
            "answer": answer,
            "sources": list(set(sources)),  # 去重
            "context": context
        }


# 测试代码
if __name__ == "__main__":
    try:
        qa_system = QuestionAnsweringSystem()
        qa_system.initialize_knowledge_base()
        
        # 测试问答
        question = "代码讲解视频有什么要求？"
        result = qa_system.answer_question(question)
        print(f"\n问题: {question}")
        print(f"答案: {result['answer']}")
        print(f"来源: {result['sources']}")
    except Exception as e:
        print(f"运行测试时出错: {e}")