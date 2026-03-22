document.addEventListener('DOMContentLoaded', () => {
    // 1. Setup Current Date on Hero Section
    const dateOptions = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
    document.getElementById('current-date').textContent = new Date().toLocaleDateString('en-US', dateOptions);

    const scheduleContainer = document.getElementById('schedule-container');
    const searchInput = document.getElementById('searchInput');
    const talkCount = document.getElementById('talk-count');
    
    let scheduleData = [];

    // 2. Fetch data from backend
    fetch('/api/schedule')
        .then(response => response.json())
        .then(data => {
            scheduleData = data;
            renderSchedule(scheduleData);
        })
        .catch(err => {
            console.error('Error fetching schedule APIs:', err);
            scheduleContainer.innerHTML = '<p style="color:var(--accent-red); text-align:center;">Failed to load schedule from the server. Ensure the Flask backend is running.</p>';
        });

    // 3. Implement search functionality
    searchInput.addEventListener('input', (e) => {
        const query = e.target.value.toLowerCase().trim();
        
        if (!query) {
            renderSchedule(scheduleData);
            return;
        }

        const filtered = scheduleData.filter(item => {
            // If it's a break, just check title
            if (item.type === 'break') {
                return item.title.toLowerCase().includes(query);
            }
            
            // Check Title
            const matchTitle = item.title.toLowerCase().includes(query);
            
            // Check Category
            const matchCategory = item.category.some(c => c.toLowerCase().includes(query));
            
            // Check Speakers
            const matchSpeaker = item.speakers.some(speaker => 
                `${speaker.firstName} ${speaker.lastName}`.toLowerCase().includes(query)
            );
            
            return matchTitle || matchCategory || matchSpeaker;
        });
        
        renderSchedule(filtered);
    });

    // Helper to render cards based on data
    function renderSchedule(data) {
        scheduleContainer.innerHTML = '';
        talkCount.textContent = data.length;

        if (data.length === 0) {
            scheduleContainer.innerHTML = '<p style="text-align:center; color:var(--text-secondary); padding: 2rem;">No talks found matching your search criteria.</p>';
            return;
        }

        data.forEach((item, index) => {
            const card = document.createElement('div');
            card.className = `card ${item.type === 'break' ? 'break' : ''}`;
            // Add animation delay for staggered entrance on re-render
            card.style.animationDelay = `${index * 0.05}s`;
            
            if (item.type === 'break') {
                card.innerHTML = `
                    <div class="talk-title">${item.title}</div>
                    <div class="talk-time" style="color:var(--accent-yellow)">⏰ ${item.time}</div>
                    <div class="description">${item.description}</div>
                `;
            } else {
                const cats = item.category.map(c => `<span class="cat-badge">${c}</span>`).join('');
                
                let speakersHtml = '';
                if (item.speakers && item.speakers.length > 0) {
                    const speakersList = item.speakers.map(s => `
                        <div class="speaker">
                            <span>👤 ${s.firstName} ${s.lastName}</span>
                            <a href="${s.linkedin}" target="_blank" title="${s.firstName}'s LinkedIn">🔗</a>
                        </div>
                    `).join('');
                    speakersHtml = `<div class="speakers">${speakersList}</div>`;
                }

                card.innerHTML = `
                    <div class="card-header">
                        <div class="talk-time">${item.time}</div>
                        <div style="color:var(--text-secondary); font-size: 0.85rem;">Session ID: ${item.id}</div>
                    </div>
                    <div class="talk-title">${item.title}</div>
                    <div class="talk-category">${cats}</div>
                    <div class="description">${item.description}</div>
                    ${speakersHtml}
                `;
            }
            
            scheduleContainer.appendChild(card);
        });
    }
});
