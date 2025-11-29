"""
Web应用入口
使用Flask提供Web服务
"""

import os
import sys
from flask import Flask, request, jsonify, render_template
from rag_system.qa_system import QuestionAnsweringSystem

# 将当前目录添加到Python路径中
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__, template_folder='templates', static_folder='static')

# 初始化问答系统
qa_system = QuestionAnsweringSystem()


@app.route('/')
def index():
    """主页路由"""
    return render_template('index.html')


@app.route('/api/initialize', methods=['POST'])
def initialize_knowledge_base():
    """初始化知识库API"""
    try:
        # 初始化知识库
        qa_system.initialize_knowledge_base()
        return jsonify({"status": "success", "message": "知识库初始化成功"})
    except Exception as e:
        return jsonify({"status": "error", "message": f"初始化失败: {str(e)}"})


@app.route('/api/query', methods=['POST'])
def answer_question():
    """回答问题API"""
    try:
        data = request.json
        question = data.get('question', '')
        
        if not question:
            return jsonify({"status": "error", "message": "问题不能为空"})
        
        # 获取答案
        answer = qa_system.answer_question(question)
        return jsonify({"status": "success", "answer": answer})
    except Exception as e:
        return jsonify({"status": "error", "message": f"回答问题时出错: {str(e)}"})


@app.route('/api/documents', methods=['GET'])
def get_documents():
    """获取文档列表API"""
    try:
        documents = qa_system.get_document_list()
        return jsonify({"status": "success", "documents": documents})
    except Exception as e:
        return jsonify({"status": "error", "message": f"获取文档列表时出错: {str(e)}"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)