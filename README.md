# 本地文件问答系统

这是一个基于本地文档的问答系统，可以对您自己的文件进行智能问答。

## 功能特点

- 支持多种文档格式：PDF、TXT、DOCX、PNG/JPG图片
- 基于向量检索的问答系统（RAG）
- 提供Web界面和命令行两种交互方式
- 支持中文和英文文档

## 系统架构

```
graph TD
    A[用户问题] --> B{选择接口}
    B --> C[Web界面]
    B --> D[命令行界面]
    C --> E[Flask后端]
    D --> F[Main程序]
    E --> G[问答系统核心]
    F --> G[问答系统核心]
    G --> H[文档处理器]
    G --> I[向量存储]
    G --> J[Ollama模型]
    H --> K[知识库文件]
    I --> L[Chroma向量数据库]
```

## 安装步骤

1. 确保已安装Ollama和gpt-oss模型：
   ```
   ollama list
   ```

2. 安装Python依赖项：
   ```
   pip3 install -r requirements.txt
   ```

3. 安装系统依赖项：
   - 对于图片OCR功能，需要安装Tesseract：
     ```
     brew install tesseract
     ```
   - 安装中文语言包：
     ```
     brew install tesseract-lang
     ```

## 使用方法

### Web界面方式（推荐）

1. 启动Web服务：
   ```
   python3 app.py
   ```

2. 在浏览器中访问：http://localhost:5000

### 命令行方式

运行主程序：
```
python3 main.py
```

## 项目结构

```
├── app.py              # Web应用入口
├── main.py             # 命令行应用入口
├── requirements.txt    # Python依赖项
├── file/               # 知识库文件目录
├── rag_system/         # 核心代码目录
│   ├── __init__.py
│   ├── config.py       # 配置文件
│   ├── document_processor.py  # 文档处理器
│   ├── vector_store.py # 向量存储管理器
│   └── qa_system.py    # 问答系统主类
├── templates/          # Web模板目录
└── static/             # 静态文件目录
    ├── css/
    └── js/
```

## 配置说明

在 `rag_system/config.py` 文件中可以修改以下配置：

- MODEL_NAME: 使用的Ollama模型名称
- CHUNK_SIZE: 文档分块大小
- TOP_K_RESULTS: 检索结果数量

## 注意事项

1. 首次运行时会自动处理知识库文件并建立向量索引
2. 支持的文件格式：.pdf, .txt, .docx, .png, .jpg, .jpeg
3. 图片文件需要通过OCR提取文本，准确率取决于图片质量