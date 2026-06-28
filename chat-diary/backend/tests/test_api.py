def test_create_and_list_chat(client):
    created = client.post("/chats", json={"title": "diary", "temporary": False})
    assert created.status_code == 201
    chat_id = created.json()["id"]
    listed = client.get("/chats")
    assert chat_id in [c["id"] for c in listed.json()]


def test_get_missing_chat(client):
    assert client.get("/chats/999999").status_code == 404


def test_add_and_list_message(client):
    chat_id = client.post("/chats", json={"title": "d"}).json()["id"]
    added = client.post(f"/chats/{chat_id}/messages", json={"content": "hi"})
    assert added.status_code == 201
    msgs = client.get(f"/chats/{chat_id}/messages").json()
    assert [m["content"] for m in msgs] == ["hi"]


def test_delete_chat_hides_it(client):
    chat_id = client.post("/chats", json={"title": "x"}).json()["id"]
    assert client.delete(f"/chats/{chat_id}").status_code == 204
    assert chat_id not in [c["id"] for c in client.get("/chats").json()]


def test_settings_roundtrip(client):
    client.patch("/settings", json={"disappear_seconds": 90})
    assert client.get("/settings").json()["disappear_seconds"] == 90
