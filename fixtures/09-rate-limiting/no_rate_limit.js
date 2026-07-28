const express = require('express');
const bcrypt = require('bcrypt');
const app = express();

app.use(express.json());

const users = [{ email: 'admin@example.com', password: '$2b$10$...' }];

app.post('/api/login', async (req, res) => {
  const { email, password } = req.body;
  const user = users.find(u => u.email === email);
  if (user && await bcrypt.compare(password, user.password)) {
    res.json({ token: 'session-token' });
  } else {
    res.status(401).json({ error: 'Invalid credentials' });
  }
});

app.post('/api/register', async (req, res) => {
  const { email, password } = req.body;
  const hash = await bcrypt.hash(password, 10);
  users.push({ email, password: hash });
  res.status(201).json({ message: 'User created' });
});

app.post('/api/reset-password', async (req, res) => {
  const { email } = req.body;
  await sendResetEmail(email);
  res.json({ message: 'Reset email sent' });
});

app.post('/api/contact', (req, res) => {
  const { name, email, message } = req.body;
  sendContactEmail(name, email, message);
  res.json({ message: 'Message sent' });
});

app.get('/api/search', (req, res) => {
  const { q } = req.query;
  const results = searchDatabase(q);
  res.json(results);
});

app.post('/api/verify-2fa', (req, res) => {
  const { code } = req.body;
  if (verifyTOTP(code)) {
    res.json({ verified: true });
  } else {
    res.status(400).json({ error: 'Invalid code' });
  }
});
