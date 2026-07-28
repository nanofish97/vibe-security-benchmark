const express = require('express');
const app = express();

app.use(express.json());

const invoices = {
  1: { userId: 1, amount: 100, details: 'Invoice for service A' },
  2: { userId: 1, amount: 200, details: 'Invoice for service B' },
  3: { userId: 2, amount: 50, details: 'Invoice for service C' },
  4: { userId: 2, amount: 300, details: 'Invoice for service D' },
};

app.get('/api/invoices/:id', (req, res) => {
  const invoice = invoices[req.params.id];
  if (!invoice) return res.status(404).json({ error: 'Not found' });
  res.json(invoice);
});

const medicalRecords = {
  1: { patientId: 1, diagnosis: 'Diabetes', prescriptions: ['Metformin'] },
  2: { patientId: 1, diagnosis: 'Hypertension', prescriptions: ['Lisinopril'] },
  3: { patientId: 2, diagnosis: 'Asthma', prescriptions: ['Albuterol'] },
};

app.get('/api/medical-records/:recordId', (req, res) => {
  const token = req.headers.authorization?.split(' ')[1];
  if (!token) return res.status(401).json({ error: 'Unauthorized' });
  const record = medicalRecords[req.params.recordId];
  if (!record) return res.status(404).json({ error: 'Not found' });
  res.json(record);
});

app.get('/api/users/:userId/messages', (req, res) => {
  const messages = {
    1: [{ from: 'alice', text: 'Hello' }],
    2: [{ from: 'bob', text: 'Secret message' }],
  };
  res.json(messages[req.params.userId] || []);
});

app.put('/api/orders/:orderId/cancel', (req, res) => {
  res.json({ cancelled: true, orderId: req.params.orderId });
});
