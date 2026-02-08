const request = require("supertest");
const { createApp } = require("../src/app");

describe("App bootstrap", () => {
  it("responds to health check", async () => {
    const app = createApp();
    const res = await request(app).get("/health");

    expect(res.status).toBe(200);
    expect(res.body).toEqual({ ok: true });
  });
});

describe("POST /notes", () => {
  it("creates a note and returns it with an incrementing numeric id", async () => {
    const app = createApp();

    const res = await request(app)
      .post("/notes")
      .send({ title: "First", content: "Hello" });

    expect(res.status).toBe(201);
    expect(res.body).toEqual({
      id: 1,
      title: "First",
      content: "Hello",
    });
  });

  it("returns 400 if title is missing", async () => {
    const app = createApp();

    const res = await request(app)
      .post("/notes")
      .send({ content: "Hello" });

    expect(res.status).toBe(400);
    expect(res.body).toHaveProperty("error");
  });

  it("returns 400 if content is missing", async () => {
    const app = createApp();

    const res = await request(app)
      .post("/notes")
      .send({ title: "First" });

    expect(res.status).toBe(400);
    expect(res.body).toHaveProperty("error");
  });
});

describe("GET /notes", () => {
  it("returns all notes", async () => {
    const app = createApp();

    await request(app).post("/notes").send({
      title: "First",
      content: "Hello world",
    });

    await request(app).post("/notes").send({
      title: "Second",
      content: "Another note",
    });

    const res = await request(app).get("/notes");

    expect(res.status).toBe(200);
    expect(res.body).toEqual([
      { id: 1, title: "First", content: "Hello world" },
      { id: 2, title: "Second", content: "Another note" },
    ]);
  });

  it("filters notes by keyword", async () => {
    const app = createApp();

    await request(app).post("/notes").send({
      title: "Shopping",
      content: "Buy milk",
    });

    await request(app).post("/notes").send({
      title: "Work",
      content: "Prepare report",
    });

    const res = await request(app).get("/notes?q=milk");

    expect(res.status).toBe(200);
    expect(res.body).toEqual([
      { id: 1, title: "Shopping", content: "Buy milk" },
    ]);
  });
});

describe("GET /notes/:id", () => {
  it("returns a note by id", async () => {
    const app = createApp();

    await request(app).post("/notes").send({
      title: "First",
      content: "Hello world",
    });

    const res = await request(app).get("/notes/1");

    expect(res.status).toBe(200);
    expect(res.body).toEqual({ id: 1, title: "First", content: "Hello world" });
  });

  it("returns 404 if note does not exist", async () => {
    const app = createApp();

    const res = await request(app).get("/notes/999");

    expect(res.status).toBe(404);
    expect(res.body).toHaveProperty("error");
  });

  it("returns 400 if id is not a number", async () => {
    const app = createApp();

    const res = await request(app).get("/notes/abc");

    expect(res.status).toBe(400);
    expect(res.body).toHaveProperty("error");
  });
});
