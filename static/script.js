async function uploadImage() {
    const input = document.getElementById('image-input');
    if (!input.files.length) {
        alert('Please upload an image!');
        return;
    }

    const formData = new FormData();
    formData.append('file', input.files[0]);

    const response = await fetch('/upload', {
        method: 'POST',
        body: formData
    });

    const data = await response.json();
    addMessage('bot', `Recognition Result: ${data.result}`);
}

function addMessage(sender, text) {
    const chatBox = document.getElementById('chat-box');
    const message = document.createElement('div');
    message.className = `chat-message ${sender}`;
    message.textContent = text;
    chatBox.appendChild(message);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// File name display
document.addEventListener('DOMContentLoaded', function() {
    const imageInput = document.getElementById('imageInput');
    if (imageInput) {
        imageInput.addEventListener('change', function() {
            const fileName = this.files[0] ? this.files[0].name : 'No file selected';
            const fileNameDisplay = document.getElementById('fileName');
            if (fileNameDisplay) {
                fileNameDisplay.textContent = fileName;
            }
        });
    }

    // Auto-scroll chat to bottom
    const chatBox = document.getElementById('chatBox');
    if (chatBox) {
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    // Form validation
    const uploadForm = document.getElementById('uploadForm');
    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            const fileInput = this.querySelector('input[type="file"]');
            if (fileInput && (!fileInput.files || fileInput.files.length === 0)) {
                e.preventDefault();
                alert('Please select an image to upload');
            }
        });
    }

    // Question form validation
    const questionForm = document.getElementById('questionForm');
    if (questionForm) {
        questionForm.addEventListener('submit', function(e) {
            const questionInput = this.querySelector('input[name="question"]');
            if (questionInput && (!questionInput.value || questionInput.value.trim() === '')) {
                e.preventDefault();
                alert('Please enter a question');
            }
        });
    }

    // Add loading indicators
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';
            }
        });
    });

    // Add event listeners for close buttons on flash messages
    const closeButtons = document.querySelectorAll('.close-btn');
    closeButtons.forEach(button => {
        button.addEventListener('click', function() {
            const flashContainer = this.closest('.flash-container');
            if (flashContainer) {
                flashContainer.style.height = flashContainer.offsetHeight + 'px';
                flashContainer.style.opacity = '1';
                
                // Trigger reflow
                flashContainer.offsetHeight;
                
                // Add transition properties
                flashContainer.style.transition = 'all 0.3s ease';
                flashContainer.style.height = '0';
                flashContainer.style.opacity = '0';
                flashContainer.style.marginBottom = '0';
                
                // Remove the element after animation completes
                setTimeout(() => {
                    flashContainer.remove();
                }, 300);
            }
        });
    });
});
