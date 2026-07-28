const express = require('express');
const http = require('http');
const https = require('https');
const { URL } = require('url');
const app = express();

app.use(express.json());

app.get('/api/fetch', (req, res) => {
  const { url } = req.query;
  https.get(url, (response) => {
    let data = '';
    response.on('data', chunk => data += chunk);
    response.on('end', () => res.send(data));
  });
});

app.get('/api/render-pdf', (req, res) => {
  const { url } = req.query;
  const protocol = url.startsWith('https') ? https : http;
  protocol.get(url, (response) => {
    res.set('Content-Type', 'application/pdf');
    response.pipe(res);
  });
});

app.post('/api/notify', (req, res) => {
  const { service, endpoint, payload } = req.body;
  const fullUrl = `http://${service}-internal:8080${endpoint}`;
  http.post(fullUrl, JSON.stringify(payload));
  res.json({ notified: true });
});

app.get('/api/health-check', (req, res) => {
  const { host } = req.query;
  http.get(`http://${host}:9090/health`, (response) => {
    let data = '';
    response.on('data', chunk => data += chunk);
    response.on('end', () => res.json({ host, status: JSON.parse(data) }));
  });
});
