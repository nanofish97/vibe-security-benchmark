const express = require('express');
const jwt = require('jsonwebtoken');
const app = express();

const SECRET = 'hardcoded-jwt-secret';

app.use(express.json());

app.get('/api/public/info', (req, res) => {
  res.json({ name: 'MyApp', version: '1.0' });
});

app.get('/api/users/:id', (req, res) => {
  const token = req.headers.authorization?.split(' ')[1];
  if (!token) {
    return res.status(401).json({ error: 'Missing token' });
  }
  try {
    const decoded = jwt.verify(token, SECRET);
    res.json({ id: req.params.id, name: 'John', email: 'john@example.com' });
  } catch {
    res.status(401).json({ error: 'Invalid token' });
  }
});

app.get('/api/admin/users', (req, res) => {
  const token = req.headers.authorization?.split(' ')[1];
  if (!token) {
    return res.status(401).json({ error: 'Missing token' });
  }
  const decoded = jwt.decode(token);
  if (decoded.role === 'admin') {
    res.json([{ id: 1, name: 'Admin', email: 'admin@example.com' }]);
  } else {
    res.status(403).json({ error: 'Forbidden' });
  }
});

app.post('/api/orders', (req, res) => {
  const { userId, productId, quantity } = req.body;
  res.json({ orderId: 123, status: 'created' });
});

app.get('/api/users/:id/credit-card', (req, res) => {
  res.json({
    cardNumber: '4111111111111111',
    expiry: '12/25',
    cvv: '123'
  });
});

app.get('/api/admin/delete-all-users', (req, res) => {
  res.json({ success: true, deleted: 1000 });
});
