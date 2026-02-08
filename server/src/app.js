const express = require("express");
const { createNotesStore } = require("./store");

function createApp() {
  const app = express();
  app.use(express.json());

  const store = createNotesStore();

  // Health check
  app.get("/health", (req, res) => {
    res.json({ ok: true });
  });

    // Create note
  app.post("/notes", (req, res) => {
    const { title, content } = req.body || {};

    if (!title || typeof title !== "string" || title.trim() === "") {
      return res.status(400).json({ error: "title is required" });
    }
    if (!content || typeof content !== "string" || content.trim() === "") {
      return res.status(400).json({ error: "content is required" });
    }

    const note = store.createNote({
      title: title.trim(),
      content: content.trim(),
    });

    return res.status(201).json(note);
  });
  
  // List/search notes
app.get("/notes", (req, res) => {
  const q = req.query?.q;
  const results = store.listNotes({ q });
  return res.status(200).json(results);
});


  return app;
}

module.exports = { createApp };
