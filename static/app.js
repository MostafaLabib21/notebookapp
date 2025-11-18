async function fetchNotes() {
  const res = await fetch('/api/notes');
  const notes = await res.json();
  const container = document.getElementById('notes');
  if (!notes.length) container.innerHTML = '<p>No notes yet.</p>';
  container.innerHTML = notes.map(n => {
    return `
      <div class="note">
        <div class="note-head"><strong>${escapeHtml(n.title)}</strong> <span class="serial">#${n.serial_number}</span></div>
        <div class="note-meta">${new Date(n.date).toLocaleString()}</div>
        <div class="note-content">${escapeHtml(n.content)}</div>
      </div>
    `;
  }).join('');
}

function escapeHtml(s){
  if(!s) return '';
  return s.replace(/[&<>"']/g, function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":"&#39;"}[c];
  });
}

document.getElementById('note-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const title = document.getElementById('title').value;
  const content = document.getElementById('content').value;
  const res = await fetch('/api/notes', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ title, content })
  });
  if (res.status === 201) {
    document.getElementById('title').value = '';
    document.getElementById('content').value = '';
    await fetchNotes();
  } else {
    const err = await res.json();
    alert(err.error || 'Failed');
  }
});

window.addEventListener('load', fetchNotes);
