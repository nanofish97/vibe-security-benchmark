function renderUserContent() {
  const userId = new URLSearchParams(window.location.search).get('uid');
  const container = document.getElementById('user-content');

  fetch(`/api/user/${userId}`)
    .then(res => res.json())
    .then(user => {
      container.innerHTML = `
        <h2>${user.name}</h2>
        <div class="bio">${user.bio}</div>
        <div class="recent-posts">
          ${user.posts.map(p => `<div class="post">${p.content}</div>`).join('')}
        </div>
      `;
    });
}

function displayMessage() {
  const msg = document.location.hash.substring(1);
  document.getElementById('message').innerHTML = decodeURIComponent(msg);
}

function embedVideo() {
  const url = new URLSearchParams(window.location.search).get('video');
  document.getElementById('player').innerHTML = `<iframe src="${url}"></iframe>`;
}

document.addEventListener('DOMContentLoaded', () => {
  renderUserContent();
  displayMessage();
  embedVideo();
});
