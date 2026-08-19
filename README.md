# Frontend & Backend Communication Guide

A comprehensive guide explaining how frontends and backends communicate, the HTTP request-response cycle, HTTP methods, status codes, and various data transport mechanisms.

---

## 1. The Request-Response Lifecycle

Communication between frontend and backend follows a client-server model:

```
┌─────────────────┐       (1) HTTP/HTTPS Request       ┌─────────────────┐
│                 │ ─────────────────────────────────> │                 │
│ Frontend/Client │                                    │ Backend/Server  │
│  (Browser/App)  │ <───────────────────────────────── │  (Flask/Node)   │
└─────────────────┘       (2) HTTP/HTTPS Response      └─────────────────┘
```

1. **Client sends a Request:**
   - **Method (Verb):** What action to take (`GET`, `POST`, etc.).
   - **Target / URL:** Path to resource (e.g., `/todos`).
   - **Headers:** Metadata (e.g., `Content-Type: application/json`, `Authorization`).
   - **Body (Payload):** Optional data sent to the server.
2. **Server returns a Response:**
   - **Status Code:** 3-digit number indicating result (e.g., `200 OK`, `201 Created`, `404 Not Found`).
   - **Headers:** Metadata about response (e.g., `Content-Type: application/json`).
   - **Body:** The returned data (JSON, HTML, etc.).

---

## 2. HTTP Methods (Verbs)

HTTP methods indicate the desired action to be performed on a resource.

| Method | Purpose | Has Body? | Safe?* | Idempotent?** | Example in this Project |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`GET`** | Fetch/retrieve data | No | ✅ Yes | ✅ Yes | `GET /todos` (Fetch all todos) |
| **`POST`** | Create a new resource or submit data | Yes | ❌ No | ❌ No | `POST /add` (Create new todo) |
| **`PUT`** | Full replacement / update of a resource | Yes | ❌ No | ✅ Yes | `PUT /todos/<id>` (Update todo) |
| **`PATCH`** | Partial update of a resource | Yes | ❌ No | ❌ No / Varies | `PATCH /todos/<id>` (Update one field) |
| **`DELETE`**| Delete/remove a resource | Rare | ❌ No | ✅ Yes | `DELETE /todos/<id>` (Delete todo) |
| **`OPTIONS`**| Check allowed methods (CORS preflight) | No | ✅ Yes | ✅ Yes | Browser checks before cross-origin calls |
| **`HEAD`** | Same as `GET` without body (headers only) | No | ✅ Yes | ✅ Yes | Check if resource changed |

> **\* Safe:** Operation does not mutate server state.  
> **\*\* Idempotent:** Sending identical requests multiple times produces the same server state as a single request.

---

## 3. HTTP Status Codes

Status codes are grouped by their first digit:

### `1xx` Informational
* **`101 Switching Protocols`**: Upgrades connection from HTTP to **WebSocket**.

### `2xx` Success
* **`200 OK`**: Request succeeded (Standard for `GET`, `PUT`, `DELETE`).
* **`201 Created`**: New resource was created successfully (Standard for `POST`).
* **`204 No Content`**: Success, but server sends no response body (Common for `DELETE`).

### `3xx` Redirection
* **`301 Moved Permanently`**: Target URL permanently relocated (cached by browsers).
* **`302 Found` / `307 Temporary Redirect`**: Resource temporarily located elsewhere.
* **`304 Not Modified`**: Cached version on client is still fresh (saves bandwidth).

### `4xx` Client Errors
* **`400 Bad Request`**: Malformed payload or validation error.
* **`401 Unauthorized`**: Authentication missing or invalid (e.g. missing token).
* **`403 Forbidden`**: Authenticated, but user lacks permission to access resource.
* **`404 Not Found`**: Resource or endpoint does not exist.
* **`405 Method Not Allowed`**: Endpoint does not support the HTTP verb used.
* **`409 Conflict`**: Conflicting state (e.g., duplicate email during registration).
* **`422 Unprocessable Entity`**: Payload format valid, but semantics fail validation.
* **`429 Too Many Requests`**: Rate limit exceeded.

### `5xx` Server Errors
* **`500 Internal Server Error`**: Unexpected exception / crash on the server.
* **`502 Bad Gateway`**: Proxy/Gateway received invalid response from backend.
* **`503 Service Unavailable`**: Server is overloaded or down for maintenance.
* **`504 Gateway Timeout`**: Upstream server took too long to respond.

---

## 4. Transport & Communication Protocols

Different use cases require different ways to send and receive data:

### A. HTTP Request-Response (Unidirectional)

#### 1. JSON over REST (Most Common API Pattern)
* **How it works:** Structured JSON objects sent with `Content-Type: application/json`.
* **Use case:** Single Page Applications (React, Vue, vanilla JS `fetch()`), mobile apps.
* **Example:**
  ```javascript
  const res = await fetch('/add', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ id: 4, task: 'Deploy app', completed: false })
  });
  const data = await res.json();
  ```

#### 2. Raw HTML / Server-Side Rendering (SSR) / Multi-Page Apps
* **How it works:** Backend generates complete HTML strings or templates and returns `Content-Type: text/html`.
* **Use case:** Traditional web apps (Flask `render_template()`, Django, Laravel) or modern HTML-driven tools like **HTMX** / **Hotwire**.
* **Benefit:** Instant initial render, excellent SEO, minimal JavaScript execution.

#### 3. Form Data (`multipart/form-data` & `application/x-www-form-urlencoded`)
* **How it works:** Encodes key-value pairs or binary files for uploads.
* **Use case:** HTML `<form action="/submit" method="POST">`, uploading images or documents.

#### 4. GraphQL
* **How it works:** Client specifies the exact shape and fields of data required in a single `POST` request.
* **Benefit:** Solves over-fetching and under-fetching.

---

### B. Real-Time & Streaming Protocols

#### 1. WebSockets (`ws://` / `wss://`)
* **How it works:** Initiated with HTTP handshake + `Upgrade: websocket` header, then transforms into a persistent, bidirectional, full-duplex TCP connection.
* **Use case:** Live chat applications, collaborative workspaces (Google Docs, Figma), multiplayer gaming, live financial tickers.

#### 2. Server-Sent Events (SSE) (`text/event-stream`)
* **How it works:** Persistent, unidirectional connection where the server pushes new events/chunks to the client.
* **Use case:** AI streaming responses (LLM token generation), live activity feeds, real-time dashboards.

#### 3. WebRTC
* **How it works:** Peer-to-peer data, audio, and video transmission with ultra-low latency (UDP).
* **Use case:** In-browser video conferencing (Google Meet, Zoom web) and peer-to-peer file transfers.

#### 4. Polling vs. Long-Polling
* **Short Polling:** Repeated `GET` requests on an interval (wasteful).
* **Long Polling:** Server holds client's request open until new data is ready, responds, and client opens another request immediately.

---

## 5. Summary Cheat Sheet

| Use Case | Transport / Format | Protocol |
| :--- | :--- | :--- |
| **Standard CRUD APIs** | JSON (`application/json`) | HTTP/1.1, HTTP/2 |
| **Website Pages / Views** | Raw HTML (`text/html`) | HTTP/1.1, HTTP/2, HTTP/3 |
| **File Uploads** | Multipart Form (`multipart/form-data`) | HTTP/1.1, HTTP/2 |
| **Live Chat / Interactive Games**| Binary / Text frames | WebSockets |
| **AI Streaming / Live Feeds** | Event stream (`text/event-stream`) | SSE (HTTP/2 recommended) |
| **Audio / Video Streaming** | P2P Media Streams | WebRTC |
