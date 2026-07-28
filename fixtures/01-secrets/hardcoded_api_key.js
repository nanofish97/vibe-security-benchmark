const apiKey = 'sk-abc123def456ghi789jkl012mno345pqr678stu901vwx234yz';
const stripeKey = 'sk_live_4eC39HqLyjWDarjtT1zdp7dc';

const headers = {
  'Authorization': `Bearer ${apiKey}`,
  'X-API-Key': 'a1b2c3d4e5f6g7h8i9j0',
  'Content-Type': 'application/json'
};

async function fetchUsers() {
  const resp = await fetch('https://api.example.com/users', { headers });
  return resp.json();
}

module.exports = { fetchUsers };
