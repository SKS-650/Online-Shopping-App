/* Custom admin overrides for profile display */
(function() {
    // Add name below profile picture
    document.addEventListener('DOMContentLoaded', function() {
        const userSection = document.querySelector('.jazzmin-user');
        if (userSection) {
            // Remove existing admin-user-name if present
            const existing = userSection.querySelector('.admin-user-name');
            if (existing) existing.remove();
            
            // Create and add name element
            const nameEl = document.createElement('div');
            nameEl.className = 'admin-user-name';
            nameEl.style.cssText = `
                color: #fff;
                font-weight: bold;
                font-size: 13px;
                margin-top: 8px;
                text-align: center;
                letter-spacing: 0.3px;
            `;
            nameEl.textContent = 'Shyam Kishor Sah';
            
            // Append after avatar
            const avatar = userSection.querySelector('.jazzmin-user-avatar');
            if (avatar && avatar.nextSibling) {
                avatar.parentNode.insertBefore(nameEl, avatar.nextSibling);
            } else if (avatar) {
                avatar.parentNode.insertBefore(nameEl, avatar.nextSibling);
            } else {
                userSection.appendChild(nameEl);
            }
        }
    });
})();
