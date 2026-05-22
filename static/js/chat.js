// Chat interface interactions and typing animation behavior
const chatForm = document.getElementById('chatForm');
const messageStream = document.getElementById('messageStream');
const chatInput = document.getElementById('chatInput');
const aiTyping = document.getElementById('aiTyping');
const uploadButton = document.getElementById('uploadButton');

// Prevent actual submission in this frontend-only prototype
chatForm.addEventListener('submit', (event) => {
  event.preventDefault();
  const message = chatInput.value.trim();
  if (!message) return;

  addUserMessage(message);
  chatInput.value = '';
  simulateAiThinking();
});

uploadButton.addEventListener('click', () => {
  alert('Upload document UI is ready for integration with the backend.');
});

function addUserMessage(text) {
  const row = document.createElement('div');
  row.className = 'message-row message-user';
  row.innerHTML = `
    <div class="message-bubble">
      <p>${text}</p>
      <span class="message-meta">You • just now</span>
    </div>
  `;
  messageStream.appendChild(row);
  row.scrollIntoView({ behavior: 'smooth', block: 'end' });
}

function simulateAiThinking() {
  aiTyping.style.display = 'grid';
  aiTyping.scrollIntoView({ behavior: 'smooth', block: 'end' });

  setTimeout(() => {
    aiTyping.style.display = 'none';
    addAiMessage('Processing your mission request and gathering the most relevant context from documents.');
  }, 1800);
}

function addAiMessage(text) {
  const row = document.createElement('div');
  row.className = 'message-row message-agent';
  row.innerHTML = `
    <div class="message-bubble">
      <p>${text}</p>
      <span class="message-meta">Assistant • now</span>
    </div>
  `;
  messageStream.appendChild(row);
  row.scrollIntoView({ behavior: 'smooth', block: 'end' });
}
