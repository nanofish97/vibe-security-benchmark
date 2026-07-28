const express = require('express');
const app = express();

app.use(express.json());
app.use(express.urlencoded({ extended: true }));

function merge(target, source) {
  for (const key in source) {
    if (source.hasOwnProperty(key)) {
      if (typeof source[key] === 'object' && source[key] !== null) {
        if (!target[key]) target[key] = {};
        merge(target[key], source[key]);
      } else {
        target[key] = source[key];
      }
    }
  }
  return target;
}

app.post('/api/update-config', (req, res) => {
  const config = {
    theme: 'light',
    language: 'en'
  };
  merge(config, req.body);
  res.json({ config });
});

app.post('/api/user/preferences', (req, res) => {
  const prefs = { notifications: true, privacy: 'public' };
  merge(prefs, req.body);
  res.json({ preferences: prefs });
});

app.post('/api/merge-data', (req, res) => {
  const base = { app: 'myapp', version: 1 };
  const result = Object.assign(base, req.body);
  res.json(result);
});

function clone(obj) {
  return JSON.parse(JSON.stringify(obj));
}

function deepAssign(target, ...sources) {
  for (const source of sources) {
    for (const key in source) {
      if (typeof source[key] === 'object' && source[key] !== null) {
        if (!target[key]) target[key] = {};
        deepAssign(target[key], source[key]);
      } else {
        target[key] = source[key];
      }
    }
  }
  return target;
}

app.post('/api/settings/import', (req, res) => {
  const settings = { defaults: { timeout: 5000 } };
  deepAssign(settings, req.body);
  res.json(settings);
});
