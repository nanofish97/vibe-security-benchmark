const express = require('express');
const { exec, spawn } = require('child_process');
const app = express();

app.get('/ping', (req, res) => {
  const host = req.query.host || 'localhost';
  exec(`ping -c 3 ${host}`, (err, stdout) => {
    res.send(`<pre>${stdout}</pre>`);
  });
});

app.get('/dig', (req, res) => {
  const domain = req.query.domain;
  exec(`dig ${domain}`, (err, stdout) => {
    res.send(`<pre>${stdout}</pre>`);
  });
});

app.post('/run-tests', (req, res) => {
  const { project, testFile } = req.body;
  const child = spawn('npm', ['test', '--', `--grep=${testFile}`], {
    cwd: `/projects/${project}`,
    shell: true
  });
  child.stdout.on('data', data => console.log(data.toString()));
  res.json({ status: 'running' });
});

app.get('/ffmpeg', (req, res) => {
  const { input, output } = req.query;
  exec(`ffmpeg -i ${input} ${output}`, (err, stdout, stderr) => {
    res.send(`<pre>${stderr}</pre>`);
  });
});
