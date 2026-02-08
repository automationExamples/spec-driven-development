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
