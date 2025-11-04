function clientDetailApp() {
    return {
        client: null,
        loading: true,
        
        async init() {
            const urlParams = new URLSearchParams(window.location.search);
            const id = urlParams.get('id');
            
            await this.loadClientData(id);
        },
        
        async loadClientData(id) {
            const response = await fetch(`/statistics/${id}`);
            this.client = await response.json();
            this.loading = false;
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
        },
        
        getBooleanClass(value) {
            return value ? 'boolean-value boolean-true' : 'boolean-value boolean-false';
        },
        
        getBooleanText(value) {
            return value ? 'Aan' : 'Uit';
        }
    }
}