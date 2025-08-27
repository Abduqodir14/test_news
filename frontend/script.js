class NewsPortal {
    constructor() {
        this.apiUrl = 'http://localhost:8000/api/v1';
        this.currentPage = 0;
        this.pageSize = 20;
        this.currentCategory = '';
        this.allNews = [];
        this.pollingInterval = null;
        this.lastNewsId = null;
        
        this.initializeElements();
        this.bindEvents();
        this.loadInitialNews();
        this.startPolling();
    }

    initializeElements() {
        this.newsGrid = document.getElementById('newsGrid');
        this.loading = document.getElementById('loading');
        this.categoryFilter = document.getElementById('categoryFilter');
        this.generateNewsBtn = document.getElementById('generateNewsBtn');
        this.loadMoreBtn = document.getElementById('loadMoreBtn');
        this.newsCount = document.getElementById('newsCount');
        this.connectionStatus = document.getElementById('connectionStatus');
        this.notification = document.getElementById('notification');
    }

    bindEvents() {
        this.categoryFilter.addEventListener('change', (e) => {
            this.currentCategory = e.target.value;
            this.resetAndLoadNews();
        });

        this.generateNewsBtn.addEventListener('click', () => {
            this.generateNews();
        });

        this.loadMoreBtn.addEventListener('click', () => {
            this.loadMoreNews();
        });

        // Close notification
        this.notification.querySelector('.notification-close').addEventListener('click', () => {
            this.hideNotification();
        });
    }

    async loadInitialNews() {
        try {
            this.showLoading();
            const news = await this.fetchNews();
            this.allNews = news;
            this.renderNews(news);
            this.updateNewsCount();
            this.showLoadMoreButton();
            
            // Set last news ID for polling
            if (news.length > 0) {
                this.lastNewsId = news[0].id;
            }
        } catch (error) {
            this.showNotification('Ошибка загрузки новостей', 'error');
            console.error('Error loading news:', error);
        } finally {
            this.hideLoading();
        }
    }

    async resetAndLoadNews() {
        this.currentPage = 0;
        this.allNews = [];
        this.newsGrid.innerHTML = '';
        this.lastNewsId = null;
        await this.loadInitialNews();
    }

    async fetchNews(page = 0) {
        const skip = page * this.pageSize;
        let url = `${this.apiUrl}/news/?skip=${skip}&limit=${this.pageSize}`;
        
        if (this.currentCategory) {
            url = `${this.apiUrl}/news/category/${this.currentCategory}?skip=${skip}&limit=${this.pageSize}`;
        }

        const response = await fetch(url);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    }

    async checkForNewNews() {
        try {
            // Get latest news to check for updates
            const latestNews = await this.fetchNews(0);
            
            if (latestNews.length > 0 && this.lastNewsId) {
                const newNewsItems = [];
                
                // Find new news items
                for (const news of latestNews) {
                    if (news.id > this.lastNewsId) {
                        newNewsItems.push(news);
                    } else {
                        break; // Stop when we reach old news
                    }
                }
                
                // Add new news to the beginning
                if (newNewsItems.length > 0) {
                    this.lastNewsId = newNewsItems[0].id;
                    
                    // Add to allNews array
                    this.allNews = [...newNewsItems, ...this.allNews];
                    
                    // Render new news at the top
                    newNewsItems.reverse().forEach(news => {
                        const newsCard = this.createNewsCard(news);
                        newsCard.classList.add('new-article');
                        this.newsGrid.insertBefore(newsCard, this.newsGrid.firstChild);
                    });
                    
                    this.updateNewsCount();
                    this.showNotification(`Добавлено ${newNewsItems.length} новых новостей`);
                }
            }
            
            this.updateConnectionStatus(true);
        } catch (error) {
            console.error('Error checking for new news:', error);
            this.updateConnectionStatus(false);
        }
    }

    startPolling() {
        // Check for new news every 10 seconds
        this.pollingInterval = setInterval(() => {
            this.checkForNewNews();
        }, 10000);
        
        this.updateConnectionStatus(true);
    }

    stopPolling() {
        if (this.pollingInterval) {
            clearInterval(this.pollingInterval);
            this.pollingInterval = null;
        }
        this.updateConnectionStatus(false);
    }

    async loadMoreNews() {
        try {
            this.loadMoreBtn.disabled = true;
            this.loadMoreBtn.textContent = 'Загрузка...';
            
            this.currentPage++;
            const newNews = await this.fetchNews(this.currentPage);
            
            if (newNews.length === 0) {
                this.loadMoreBtn.style.display = 'none';
                this.showNotification('Больше новостей нет');
                return;
            }

            this.allNews.push(...newNews);
            this.renderNews(newNews, true);
            this.updateNewsCount();
        } catch (error) {
            this.showNotification('Ошибка загрузки новостей', 'error');
            console.error('Error loading more news:', error);
        } finally {
            this.loadMoreBtn.disabled = false;
            this.loadMoreBtn.textContent = 'Загрузить еще';
        }
    }

    renderNews(newsArray, append = false) {
        if (!append) {
            this.newsGrid.innerHTML = '';
        }

        if (newsArray.length === 0 && !append) {
            this.showEmptyState();
            return;
        }

        newsArray.forEach(news => {
            const newsCard = this.createNewsCard(news);
            this.newsGrid.appendChild(newsCard);
        });
    }

    createNewsCard(news) {
        const card = document.createElement('div');
        card.className = 'news-card';
        card.dataset.newsId = news.id;

        const createdDate = new Date(news.created_at);
        const formattedDate = this.formatDate(createdDate);

        card.innerHTML = `
            <div class="news-meta">
                <span class="news-category">${news.category}</span>
                <span class="news-date">${formattedDate}</span>
            </div>
            <h3 class="news-title">${this.escapeHtml(news.title)}</h3>
            <p class="news-content">${this.escapeHtml(news.content)}</p>
            <div class="news-author">Автор: ${this.escapeHtml(news.author)}</div>
        `;

        return card;
    }

    showEmptyState() {
        this.newsGrid.innerHTML = `
            <div class="empty-state">
                <h3>Новостей не найдено</h3>
                <p>Попробуйте выбрать другую категорию или сгенерировать новые новости</p>
                <button onclick="newsPortal.generateNews()" class="generate-btn">
                    Генерировать новости
                </button>
            </div>
        `;
    }

    async generateNews() {
        try {
            this.generateNewsBtn.disabled = true;
            this.generateNewsBtn.textContent = 'Генерация...';

            const response = await fetch(`${this.apiUrl}/admin/generate-news`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                }
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const newNews = await response.json();
            this.showNotification('Новая новость создана!');
            
            // Update last news ID
            this.lastNewsId = newNews.id;
            
            // Add new news to the beginning of the list
            this.allNews.unshift(newNews);
            const newsCard = this.createNewsCard(newNews);
            newsCard.classList.add('new-article');
            this.newsGrid.insertBefore(newsCard, this.newsGrid.firstChild);
            this.updateNewsCount();

        } catch (error) {
            this.showNotification('Ошибка генерации новости', 'error');
            console.error('Error generating news:', error);
        } finally {
            this.generateNewsBtn.disabled = false;
            this.generateNewsBtn.textContent = 'Генерировать новости';
        }
    }

    updateConnectionStatus(connected) {
        const indicator = this.connectionStatus.querySelector('.status-indicator');
        const text = this.connectionStatus.querySelector('.status-text');
        
        if (connected) {
            indicator.classList.add('connected');
            text.textContent = 'Обновляется';
        } else {
            indicator.classList.remove('connected');
            text.textContent = 'Ошибка обновления';
        }
    }

    showLoading() {
        this.loading.style.display = 'flex';
        this.newsGrid.style.display = 'none';
    }

    hideLoading() {
        this.loading.style.display = 'none';
        this.newsGrid.style.display = 'grid';
    }

    showLoadMoreButton() {
        this.loadMoreBtn.style.display = 'block';
    }

    updateNewsCount() {
        const count = this.allNews.length;
        this.newsCount.textContent = `Показано новостей: ${count}`;
    }

    showNotification(message, type = 'success') {
        const notificationText = this.notification.querySelector('.notification-text');
        notificationText.textContent = message;
        
        this.notification.className = `notification ${type}`;
        this.notification.classList.add('show');
        
        // Auto-hide after 5 seconds
        setTimeout(() => {
            this.hideNotification();
        }, 5000);
    }

    hideNotification() {
        this.notification.classList.remove('show');
    }

    formatDate(date) {
        const now = new Date();
        const diffMs = now - date;
        const diffMins = Math.floor(diffMs / 60000);
        const diffHours = Math.floor(diffMs / 3600000);
        const diffDays = Math.floor(diffMs / 86400000);

        if (diffMins < 1) {
            return 'только что';
        } else if (diffMins < 60) {
            return `${diffMins} мин назад`;
        } else if (diffHours < 24) {
            return `${diffHours} ч назад`;
        } else if (diffDays < 7) {
            return `${diffDays} дн назад`;
        } else {
            return date.toLocaleDateString('ru-RU');
        }
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    // Cleanup method
    destroy() {
        this.stopPolling();
    }
}

// Initialize the news portal when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.newsPortal = new NewsPortal();
});

// Cleanup on page unload
window.addEventListener('beforeunload', () => {
    if (window.newsPortal) {
        window.newsPortal.destroy();
    }
});
