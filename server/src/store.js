function createNotesStore() {
  let nextId = 1;
  const notes = [];

  function createNote({ title, content }) {
    const note = { id: nextId++, title, content };
    notes.push(note);
    return note;
  }

  return {
    createNote,
  };
}

module.exports = { createNotesStore };
