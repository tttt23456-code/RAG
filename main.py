#!/usr/bin/env python3
"""
问答系统主程序
提供命令行界面与用户交互
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from rag_system.qa_system import QuestionAnsweringSystem


def main():
    """主函数"""
    print("欢迎使用基于本地文件的问答系统！")
    print("=" * 50)
    
    # 初始化问答系统
    qa_system = QuestionAnsweringSystem()
    
    # 初始化知识库
    print("正在初始化知识库...")
    qa_system.initialize_knowledge_base()
    print("知识库初始化完成！")
    print("=" * 50)
    
    # 进入问答循环
    while True:
        print("\n请输入您的问题（输入 'quit' 或 'exit' 退出）:")
        question = input("> ").strip()
        
        if question.lower() in ['quit', 'exit', '退出']:
            print("感谢使用问答系统，再见！")
            break
        
        if not question:
            continue
        
        # 获取答案
        print("\n正在思考中...")
        result = qa_system.answer_question(question)
        
        # 显示答案
        print("\n" + "=" * 50)
        print("答案:")
        print(result['answer'])
        
        if result['sources']:
            print("\n相关信息来源:")
            for source in result['sources']:
                print(f"- {source}")
        
        print("=" * 50)


if __name__ == "__main__":
    main()