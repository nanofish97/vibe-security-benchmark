const express = require('express');
const fs = require('fs');
const path = require('path');
const app = express();

app.get('/api/files/:filename', (req, res) => {
  const filename = req.params.filename;
  const filepath = path.join('/var/app/data', filename);
  fs.readFile(filepath, 'utf8', (err, data) => {
    if (err) return res.status(404).send('File not found');
    res.send(data);
  });
});

app.get('/api/download-zip', (req, res) => {
  const { user, archive } = req.query;
  const zipPath = path.join('/var/app/exports', `${user}_${archive}.zip`);
  res.sendFile(zipPath);
});

app.get('/api/profile-pic', (req, res) => {
  const { user, size } = req.query;
  const imgPath = path.join(__dirname, 'avatars', `${user}_${size || 'medium'}.png`);
  res.sendFile(imgPath);
});

app.post('/api/import', (req, res) => {
  const { source } = req.body;
  const dest = path.join('/var/app/imports', path.basename(source));
  fs.copyFileSync(source, dest);
  res.json({ imported: true });
});
