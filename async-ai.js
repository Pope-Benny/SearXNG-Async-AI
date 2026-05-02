(function() {
    console.log('Async AI script loaded');
    
    // Add spinner CSS
    const style = document.createElement('style');
    style.textContent = `
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        .ai-spinner {
            border: 3px solid #f3f3f3;
            border-top: 3px solid #3498db;
            border-radius: 50%;
            width: 30px;
            height: 30px;
            animation: spin 1s linear infinite;
            margin: 10px auto;
        }
        .ai-loading-text {
            text-align: center;
            color: #666;
            margin-top: 8px;
        }
        .infobox ai-box {
            line-height: 1.6;
        }
        .infobox ai-box ul, .infobox ai-box ol {
            margin-left: 20px;
        }
        .infobox ai-box b, .infobox ai-box strong {
            font-weight: bold;
        }
    `;
    document.head.appendChild(style);
    
    function initAsyncAI() {
        console.log('initAsyncAI called');
        const queryInput = document.querySelector('input[name="q"]');
        if (!queryInput || !queryInput.value) {
            console.log('No query input found or empty');
            return;
        }
        
        const query = queryInput.value;
        console.log('Query:', query);
        const sidebar = document.getElementById('sidebar');
        if (!sidebar) {
            console.log('Sidebar not found');
            return;
        }
        
        const loadingEl = document.createElement('aside');
        loadingEl.className = 'infobox';
        loadingEl.id = 'ai-loading';
        loadingEl.innerHTML = '<div class="ai-spinner"></div><p class="ai-loading-text"><bdi>Loading AI response...</bdi></p>';
        sidebar.appendChild(loadingEl);
        
        console.log('Fetching AI response...');
        fetch("/api/ai-query", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({query: query})
        })
        .then(r => r.json())
        .then(data => {
            console.log('AI response received:', data);
            loadingEl.remove();
            if (data.content) {
                const aiBox = document.createElement('aside');
                aiBox.className = 'infobox';
                aiBox.innerHTML = data.content;
                sidebar.appendChild(aiBox);
            }
        })
        .catch(err => {
            console.error('AI load error:', err);
            loadingEl.innerHTML = '<h2 class="title"><bdi>AI Response</bdi></h2><p><bdi>Failed to load</bdi></p>';
        });
    }
    
    if (document.readyState === 'loading') {
        console.log('Adding DOMContentLoaded listener');
        document.addEventListener('DOMContentLoaded', initAsyncAI);
    } else {
        console.log('Calling initAsyncAI directly');
        initAsyncAI();
    }
})();
