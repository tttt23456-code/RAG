// DOM元素
const initBtn = document.getElementById('initBtn');
const askBtn = document.getElementById('askBtn');
const questionInput = document.getElementById('questionInput');
const chatHistory = document.getElementById('chatHistory');
const documentList = document.getElementById('documentList');
const loadingOverlay = document.getElementById('loadingOverlay');

// 添加消息到聊天历史
function addMessage(content, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.textContent = content;
    
    messageDiv.appendChild(contentDiv);
    chatHistory.appendChild(messageDiv);
    
    // 滚动到底部
    chatHistory.scrollTop = chatHistory.scrollHeight;
}

// 显示加载遮罩
function showLoading() {
    loadingOverlay.style.display = 'flex';
}

// 隐藏加载遮罩
function hideLoading() {
    loadingOverlay.style.display = 'none';
}

// 初始化知识库
async function initializeKnowledgeBase() {
    showLoading();
    
    try {
        const response = await fetch('/api/initialize', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            addMessage('知识库初始化成功！');
            // 加载文档列表
            loadDocumentList();
        } else {
            addMessage(`初始化失败: ${data.message}`);
        }
    } catch (error) {
        addMessage(`初始化过程中出现错误: ${error.message}`);
    } finally {
        hideLoading();
    }
}

// 加载文档列表
async function loadDocumentList() {
    try {
        const response = await fetch('/api/documents');
        const data = await response.json();
        
        if (data.status === 'success') {
            documentList.innerHTML = '';
            
            if (data.documents && data.documents.length > 0) {
                data.documents.forEach(doc => {
                    const docItem = document.createElement('div');
                    docItem.className = 'document-item';
                    docItem.innerHTML = `
                        <i class="fas fa-file-alt"></i>
                        <span>${doc}</span>
                    `;
                    documentList.appendChild(docItem);
                });
            } else {
                documentList.innerHTML = '<p class="placeholder">暂无文档</p>';
            }
        } else {
            documentList.innerHTML = `<p class="placeholder">加载文档列表失败: ${data.message}</p>`;
        }
    } catch (error) {
        documentList.innerHTML = `<p class="placeholder">加载文档列表时出现错误: ${error.message}</p>`;
    }
}

// 提问
async function askQuestion() {
    const question = questionInput.value.trim();
    
    if (!question) {
        alert('请输入问题');
        return;
    }
    
    // 添加用户问题到聊天历史
    addMessage(question, true);
    
    // 清空输入框
    questionInput.value = '';
    
    showLoading();
    
    try {
        const response = await fetch('/api/query', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ question: question })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            addMessage(data.answer);
        } else {
            addMessage(`回答问题时出现错误: ${data.message}`);
        }
    } catch (error) {
        addMessage(`网络错误: ${error.message}`);
    } finally {
        hideLoading();
    }
}

// 事件监听器
initBtn.addEventListener('click', initializeKnowledgeBase);

askBtn.addEventListener('click', askQuestion);

questionInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        askQuestion();
    }
});

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    // 添加欢迎消息
    addMessage('您好！我是您的智能文档问答助手。请点击"初始化知识库"开始使用。');
});