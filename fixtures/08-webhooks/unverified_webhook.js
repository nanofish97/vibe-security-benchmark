const express = require('express');
const app = express();

app.post('/webhooks/stripe', express.raw({ type: 'application/json' }), (req, res) => {
  const event = req.body;
  console.log('Received webhook:', event.type);

  switch (event.type) {
    case 'checkout.session.completed':
      const session = event.data.object;
      fulfillOrder(session.client_reference_id, session.amount_total);
      break;
    case 'customer.subscription.updated':
      updateSubscription(event.data.object);
      break;
    case 'payment_intent.succeeded':
      processPayment(event.data.object);
      break;
    case 'account.updated':
      updateAccount(event.data.object);
      break;
  }

  res.json({ received: true });
});

app.post('/webhooks/github', express.json(), (req, res) => {
  const event = req.headers['x-github-event'];
  const payload = req.body;

  switch (event) {
    case 'push':
      deployBranch(payload.ref, payload.repository.full_name);
      break;
    case 'pull_request':
      mergePR(payload.pull_request.number);
      break;
  }

  res.json({ received: true });
});

app.post('/webhooks/slack', express.json(), (req, res) => {
  const challenge = req.body.challenge;
  if (challenge) {
    return res.json({ challenge });
  }

  if (req.body.event && req.body.event.type === 'message') {
    processSlackCommand(req.body.event.text);
  }

  res.json({ ok: true });
});
