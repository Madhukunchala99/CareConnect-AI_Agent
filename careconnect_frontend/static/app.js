(() => {
  const launcher = document.getElementById('aiLauncher');
  const widget = document.getElementById('chatWidget');
  const closeButton = document.getElementById('closeChat');
  const newButton = document.getElementById('newChat');
  const form = document.getElementById('chatForm');
  const input = document.getElementById('chatInput');
  const messages = document.getElementById('chatMessages');
  const suggestions = document.getElementById('chatSuggestions');
  const sendButton = document.getElementById('sendButton');
  const API_URL = '/chat';
  let sessionId = createSessionId();
  let busy = false;

  function createSessionId() {
    return (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : `cc-${Date.now()}-${Math.random().toString(16).slice(2)}`;
  }

  function openChat() {
    widget.classList.add('open');
    widget.setAttribute('aria-hidden', 'false');
    launcher.setAttribute('aria-expanded', 'true');
    window.setTimeout(() => input.focus(), 180);
  }

  function closeChat() {
    widget.classList.remove('open');
    widget.setAttribute('aria-hidden', 'true');
    launcher.setAttribute('aria-expanded', 'false');
  }

  document.querySelectorAll('[data-open-chat]').forEach(button => button.addEventListener('click', openChat));
  launcher.addEventListener('click', () => widget.classList.contains('open') ? closeChat() : openChat());
  closeButton.addEventListener('click', closeChat);
  newButton.addEventListener('click', resetConversation);

  function addMessage(role, text, metadata = {}) {
    const row = document.createElement('div');
    row.className = role === 'user' ? 'user-message' : 'assistant-message';
    if (role === 'assistant') {
      const avatar = document.createElement('div');
      avatar.className = 'message-avatar';
      avatar.textContent = '✧';
      row.appendChild(avatar);
    }
    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';
    const paragraph = document.createElement('p');
    paragraph.textContent = text;
    bubble.appendChild(paragraph);
    const time = document.createElement('small');
    time.textContent = new Date().toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'});
    bubble.appendChild(time);
    row.appendChild(bubble);
    messages.appendChild(row);

    if (metadata.priority === 'emergency') {
      const alert = document.createElement('div');
      alert.className = 'chat-alert';
      alert.textContent = 'Emergency safety alert: seek immediate medical help. In India, call 112 or go to the nearest emergency department. This prototype does not contact emergency services.';
      messages.appendChild(alert);
    }
    if (Array.isArray(metadata.sources) && metadata.sources.length) {
      const sourceLine = document.createElement('div');
      sourceLine.className = 'sources';
      const names = metadata.sources.map(source => {
        if (typeof source === 'string') return source;
        return source?.source || source?.metadata?.source || 'Knowledge source';
      });
      sourceLine.textContent = `Knowledge sources: ${names.join(', ')}`;
      messages.appendChild(sourceLine);
    }
    messages.scrollTop = messages.scrollHeight;
  }

  function showTyping() {
    const typing = document.createElement('div');
    typing.className = 'assistant-message';
    typing.id = 'typingIndicator';
    typing.innerHTML = '<div class="message-avatar">✧</div><div class="message-bubble typing"><span></span><span></span><span></span></div>';
    messages.appendChild(typing);
    messages.scrollTop = messages.scrollHeight;
  }

  function removeTyping() {
    document.getElementById('typingIndicator')?.remove();
  }

  async function sendMessage(rawText) {
    const question = rawText.trim();
    if (!question || busy) return;
    busy = true;
    sendButton.disabled = true;
    input.disabled = true;
    suggestions.hidden = true;
    addMessage('user', question);
    input.value = '';
    showTyping();

    try {
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({session_id: sessionId, message: question})
      });
      if (!response.ok) {
        let detail = 'The AI service could not process your question.';
        try { const body = await response.json(); if (body.detail) detail = body.detail; } catch (_) {}
        throw new Error(detail);
      }
      const result = await response.json();
      removeTyping();
      addMessage('assistant', result.response || 'I could not generate a response.', {
        priority: result.priority,
        sources: result.sources,
        latency: result.latency_ms
      });
    } catch (error) {
      removeTyping();
      addMessage('assistant', error.message || 'I could not connect to the AI service. Please try again.');
    } finally {
      busy = false;
      sendButton.disabled = false;
      input.disabled = false;
      input.focus();
    }
  }

  form.addEventListener('submit', event => {
    event.preventDefault();
    sendMessage(input.value);
  });

  document.querySelectorAll('[data-ask]').forEach(button => {
    button.addEventListener('click', () => {
      openChat();
      sendMessage(button.dataset.ask || '');
    });
  });


  function resetConversation() {
    sessionId = createSessionId();
    messages.innerHTML = '';
    const welcome = document.createElement('div');
    welcome.className = 'assistant-message';
    welcome.innerHTML = '<div class="message-avatar">✧</div><div class="message-bubble"><strong>New conversation started.</strong><p>What would you like help with?</p></div>';
    messages.appendChild(welcome);
    suggestions.hidden = false;
    input.focus();
  }

  // Mobile navigation
  const mobileMenu = document.getElementById('mobileMenu');
  const mobileNav = document.getElementById('mobileNav');
  mobileMenu?.addEventListener('click', () => mobileNav.classList.toggle('open'));
  mobileNav?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => mobileNav.classList.remove('open')));

  // Filter example health topics; selecting a topic starts a real agent conversation.
  const topicSearch = document.getElementById('topicSearch');
  const topicChips = document.getElementById('topicChips');
  const searchNote = document.getElementById('searchNote');
  topicSearch?.addEventListener('input', () => {
    const term = topicSearch.value.trim().toLowerCase();
    let visible = 0;
    topicChips.querySelectorAll('button').forEach(button => {
      const match = button.textContent.toLowerCase().includes(term);
      button.hidden = !match;
      if (match) visible++;
    });
    searchNote.textContent = visible ? 'Select a topic to ask the AI assistant about it.' : 'No matching example topics. Try a different search or ask the AI assistant.';
  });
  topicChips?.querySelectorAll('button').forEach(button => {
    button.addEventListener('click', () => {
      openChat();
      sendMessage(`Please share general information about ${button.textContent}.`);
    });
  });
})();
