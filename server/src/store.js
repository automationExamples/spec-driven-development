function createNotesStore() {
  let nextId = 1;
  const notes = [];

  function createNote({ title, content }) {
    const note = { id: nextId++, title, content };
    notes.push(note);
    return note;
  }

  function listNotes({ q } = {}) {
    if (!q || typeof q !== "string" || q.trim() === "") {
      return [...notes];
    }

    const needle = q.toLowerCase();
    return notes.filter((n) => {
      return (
        n.title.toLowerCase().includes(needle) ||
        n.content.toLowerCase().includes(needle)
      );
    });
  }

  function getNoteById(id) {
  return notes.find((n) => n.id === id) || null;
}


return {
  createNote,
  listNotes,
  getNoteById,
};

}

module.exports = { createNotesStore };
