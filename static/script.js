/* Restaurant Management System - Custom JavaScript */

// Alert Auto-dismiss
document.addEventListener('DOMContentLoaded', function() {
    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        if (alert.classList.contains('alert-success') || alert.classList.contains('alert-warning')) {
            setTimeout(() => {
                alert.classList.remove('show');
                alert.style.display = 'none';
            }, 5000);
        }
    });
});

// Form Validation
function validateQuantity(input) {
    if (input.value < 1) {
        input.value = 1;
    }
    if (input.value > 10) {
        input.value = 10;
    }
}

// Confirm Delete
function confirmDelete(itemName = 'this item') {
    return confirm(`Are you sure you want to delete ${itemName}? This action cannot be undone.`);
}

// Format Currency
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

// Calculate Total
function calculateTotal() {
    const subtotal = parseFloat(document.getElementById('subtotal')?.textContent || 0);
    const tax = subtotal * 0.1;
    const total = subtotal + tax;
    
    if (document.getElementById('total')) {
        document.getElementById('total').textContent = formatCurrency(total);
    }
}

// Cart Item Counter
function updateCartCounter() {
    const cartCount = document.querySelector('.navbar .badge');
    if (cartCount) {
        const count = parseInt(cartCount.textContent) || 0;
        if (count > 0) {
            cartCount.style.display = 'inline-block';
        }
    }
}

// Image Preview
function previewImage(input) {
    if (input.files && input.files[0]) {
        const reader = new FileReader();
        reader.onload = function(e) {
            const preview = document.getElementById('imagePreview');
            if (preview) {
                preview.src = e.target.result;
                preview.style.display = 'block';
            }
        };
        reader.readAsDataURL(input.files[0]);
    }
}

// Initialize tooltips (Bootstrap 5)
document.addEventListener('DOMContentLoaded', function() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
});

// Search Filter for Tables
function filterTable(tableId, searchId) {
    const input = document.getElementById(searchId);
    const table = document.getElementById(tableId);
    const filter = input.value.toUpperCase();
    const rows = table.getElementsByTagName('tr');

    for (let i = 0; i < rows.length; i++) {
        const row = rows[i];
        let shouldShow = false;
        const cells = row.getElementsByTagName('td');
        
        for (let j = 0; j < cells.length; j++) {
            const cell = cells[j];
            if (cell.textContent.toUpperCase().indexOf(filter) > -1) {
                shouldShow = true;
                break;
            }
        }
        
        row.style.display = shouldShow ? '' : 'none';
    }
}

// Smooth Scroll
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});

// Session Warning
function setupSessionWarning(warningTime = 15 * 60 * 1000) {
    let sessionTimeout;
    
    const resetSessionTimer = () => {
        clearTimeout(sessionTimeout);
        sessionTimeout = setTimeout(() => {
            alert('Your session is about to expire. Please save your work.');
        }, warningTime);
    };
    
    // Reset timer on user activity
    ['mousedown', 'keydown', 'scroll', 'touchstart'].forEach(event => {
        document.addEventListener(event, resetSessionTimer, true);
    });
    
    resetSessionTimer();
}

// Prevent double form submission
document.addEventListener('DOMContentLoaded', function() {
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function() {
            const submitButtons = this.querySelectorAll('button[type="submit"]');
            submitButtons.forEach(btn => {
                btn.disabled = true;
                btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Processing...';
            });
        });
    });
});

// Export functions for use in HTML
window.validateQuantity = validateQuantity;
window.confirmDelete = confirmDelete;
window.formatCurrency = formatCurrency;
window.filterTable = filterTable;
