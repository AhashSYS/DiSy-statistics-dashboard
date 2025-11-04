function dashboardApp() {
    return {
        statistics: [],
        lastUpdate: '',
        searchTerm: '',
        searchTimeout: null,
        filters: {
            klant: ''
        },
        pagination: {
            page: 1,
            limit: 50,
            total: 0,
            pages: 0
        },
        sorting: {
            field: 'Statistics_datum_en_tijd',
            direction: 'desc'
        },

        async init() {
            this.restoreSortState();
            this.updateTime();
            this.startTimeUpdater();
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
                    // Keep default values if parsing fails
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

        updateTime() {
            const now = new Date();
            const timeString = now.toLocaleTimeString('en-US', { 
                hour12: false,
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit'
            });
            const timeElement = document.getElementById('currentTime');
            if (timeElement) {
                timeElement.textContent = timeString;
            }
        },

        startTimeUpdater() {
            setInterval(() => {
                this.updateTime();
            }, 1000);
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
            
            const response = await fetch(url);
            const data = await response.json();
            this.statistics = data.data;
            this.pagination.total = data.total;
            this.pagination.pages = data.pages;
        },

        async refreshData() {
            await this.loadStatistics();
            this.updateLastUpdateTime();
        },

        onSearchInput() {
            // Clear any existing timeout
            if (this.searchTimeout) {
                clearTimeout(this.searchTimeout);
            }
            
            // Trigger search after 500ms
            this.searchTimeout = setTimeout(() => {
                this.filters.klant = this.searchTerm.trim();
                this.pagination.page = 1; // Reset to first page when searching
                this.loadStatistics();
            }, 500);
        },

        clearSearch() {
            this.searchTerm = '';
            this.filters.klant = '';
            this.pagination.page = 1;
            this.loadStatistics();
        },

        sortBy(field) {
            if (this.sorting.field === field) {
                // Toggle direction if same field
                this.sorting.direction = this.sorting.direction === 'asc' ? 'desc' : 'asc';
            } else {
                // Set new field with default direction
                this.sorting.field = field;
                this.sorting.direction = 'asc';
            }
            this.saveSortState(); // Save the new sort state
            this.pagination.page = 1; // Reset to first page when sorting
            this.loadStatistics();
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

        formatDateTime(dateTimeStr) {
            if (!dateTimeStr) return 'N/A';
            const date = new Date(dateTimeStr);
            return date.toLocaleString('nl-NL', {
                year: 'numeric',
                month: '2-digit',
                day: '2-digit',
                hour: '2-digit',
                minute: '2-digit'
            });
        }
    }
}
