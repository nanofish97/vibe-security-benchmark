const vm = require('vm');
const express = require('express');
const app = express();

app.use(express.json());

app.post('/run-script', (req, res) => {
  const { script } = req.body;
  try {
    const result = vm.runInNewContext(script, { setTimeout, console, require });
    res.json({ result });
  } catch (err) {
    res.status(400).json({ error: err.message });
  }
});

app.post('/template', (req, res) => {
  const { template, data } = req.body;
  const compiled = new Function('data', `return \`${template}\``);
  const result = compiled(data);
  res.json({ result });
});

app.post('/evaluate', (req, res) => {
  const { expression } = req.body;
  const fn = new Function('return ' + expression);
  res.json({ result: fn() });
});

app.post('/filter', (req, res) => {
  const { items, filterFn } = req.body;
  const filtered = items.filter(eval(filterFn));
  res.json({ filtered });
});
