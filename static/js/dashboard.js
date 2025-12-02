function dashboardApp() {
    return {
        statistics: [],
        lastUpdate: '',
        searchTerm: '',
        searchTimeout: null,
        isLoading: false,
        filters: {
            klant: ''
        },
        pagination: {
            page: 1,
            limit: 25,
            total: 0,
            pages: 0
        },
        sorting: {
            field: 'Statistics_datum_en_tijd',
            direction: 'desc'
        },
        stats: {
            totalClients: 0,
            totalUsers: 0,
            totalDoctors: 0,
            avgDbVersion: '0.00'
        },

        async init() {
            this.restoreSortState();
            await this.loadStatistics();
            this.updateLastUpdateTime();
        },

        restoreSortState() {
            const savedSortState = localStorage.getItem('dashboardSortState');
            if (savedSortState) {
                try {
                    const sortState = JSON.parse(savedSortState);
                    this.sorting.field = sortState.field || 'Statistics_datum_en_tijd';
                    this.sorting.direction = sortState.direction || 'desc';
                } catch (error) {
                    console.log('Error restoring sort state:', error);
                }
            }
        },

        saveSortState() {
            const sortState = {
                field: this.sorting.field,
                direction: this.sorting.direction
            };
            localStorage.setItem('dashboardSortState', JSON.stringify(sortState));
        },

        updateLastUpdateTime() {
            const now = new Date();
            this.lastUpdate = now.toLocaleString('nl-NL', {
                day: 'numeric',
                month: 'short',
                hour: '2-digit',
                minute: '2-digit'
            });
        },

        async loadStatistics() {
            this.isLoading = true;
            
            const params = new URLSearchParams({
                page: this.pagination.page,
                limit: this.pagination.limit,
                sort_field: this.sorting.field,
                sort_direction: this.sorting.direction
            });

            if (this.filters.klant) {
                params.append('klant', this.filters.klant);
            }

            const url = `/statistics?${params}`;
            
            try {
                const response = await fetch(url);
                const data = await response.json();
                this.statistics = data.data;
                this.pagination.total = data.total;
                this.pagination.pages = data.pages;
                
                // Calculate stats from data
                this.calculateStats(data.data);
            } catch (error) {
                console.error('Error loading statistics:', error);
            } finally {
                this.isLoading = false;
            }
        },

        calculateStats(data) {
            this.stats.totalClients = this.pagination.total;
            
            let totalUsers = 0;
            let totalDoctors = 0;
            let totalDbVersion = 0;
            let versionCount = 0;
            
            data.forEach(item => {
                totalUsers += item.UserCount || 0;
                totalDoctors += item.aantalArtsenMetRecenteBehandeling || 0;
                if (item.DatabaseVersie) {
                    totalDbVersion += parseFloat(item.DatabaseVersie);
                    versionCount++;
                }
            });
            
            this.stats.totalUsers = totalUsers;
            this.stats.totalDoctors = totalDoctors;
            this.stats.avgDbVersion = versionCount > 0 ? (totalDbVersion / versionCount).toFixed(2) : '0.00';
        },

        async refreshData() {
            await this.loadStatistics();
            this.updateLastUpdateTime();
        },

        onSearchInput() {
            if (this.searchTimeout) {
                clearTimeout(this.searchTimeout);
            }
            
            this.searchTimeout = setTimeout(() => {
                this.filters.klant = this.searchTerm.trim();
                this.pagination.page = 1;
                this.loadStatistics();
            }, 400);
        },

        clearSearch() {
            this.searchTerm = '';
            this.filters.klant = '';
            this.pagination.page = 1;
            this.loadStatistics();
        },

        sortBy(field) {
            if (this.sorting.field === field) {
                this.sorting.direction = this.sorting.direction === 'asc' ? 'desc' : 'asc';
            } else {
                this.sorting.field = field;
                this.sorting.direction = 'asc';
            }
            this.saveSortState();
            this.pagination.page = 1;
            this.loadStatistics();
        },

        goToPage(page) {
            if (page >= 1 && page <= this.pagination.pages) {
                this.pagination.page = page;
                this.loadStatistics();
            }
        },

        nextPage() {
            if (this.pagination.page < this.pagination.pages) {
                this.pagination.page++;
                this.loadStatistics();
            }
        },

        previousPage() {
            if (this.pagination.page > 1) {
                this.pagination.page--;
                this.loadStatistics();
            }
        },

        getVisiblePages() {
            const pages = [];
            const total = this.pagination.pages;
            const current = this.pagination.page;
            
            if (total <= 7) {
                for (let i = 1; i <= total; i++) {
                    pages.push(i);
                }
            } else {
                if (current <= 3) {
                    pages.push(1, 2, 3, 4, '...', total);
                } else if (current >= total - 2) {
                    pages.push(1, '...', total - 3, total - 2, total - 1, total);
                } else {
                    pages.push(1, '...', current - 1, current, current + 1, '...', total);
                }
            }
            
            return pages;
        },

        formatDateTime(dateTimeStr) {
            if (!dateTimeStr) return 'N/A';
            const date = new Date(dateTimeStr);
            return date.toLocaleString('nl-NL', {
                day: '2-digit',
                month: 'short',
                year: 'numeric',
                hour: '2-digit',
                minute: '2-digit'
            });
        },

        getInitials(name) {
            if (!name) return '?';
            const words = name.trim().split(/\s+/);
            if (words.length === 1) {
                return words[0].substring(0, 2).toUpperCase();
            }
            return (words[0][0] + words[1][0]).toUpperCase();
        },

        getAvatarColor(name) {
            if (!name) return '#94a3b8';
            const colors = [
                '#3b82f6', '#10b981', '#f59e0b', '#8b5cf6', 
                '#ef4444', '#06b6d4', '#ec4899', '#14b8a6',
                '#6366f1', '#84cc16', '#f97316', '#a855f7'
            ];
            let hash = 0;
            for (let i = 0; i < name.length; i++) {
                hash = name.charCodeAt(i) + ((hash << 5) - hash);
            }
            return colors[Math.abs(hash) % colors.length];
        }
    }
}
