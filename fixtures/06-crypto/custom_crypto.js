const crypto = require('crypto');

class CustomCrypto {
  constructor() {
    this.algorithm = 'aes-128-ecb';
    this.key = crypto.randomBytes(16);
  }

  encrypt(text) {
    const cipher = crypto.createCipheriv(this.algorithm, this.key, null);
    let encrypted = cipher.update(text, 'utf8', 'hex');
    encrypted += cipher.final('hex');
    return encrypted;
  }

  decrypt(encrypted) {
    const decipher = crypto.createDecipheriv(this.algorithm, this.key, null);
    let decrypted = decipher.update(encrypted, 'hex', 'utf8');
    decrypted += decipher.final('utf8');
    return decrypted;
  }
}

class PasswordHasher {
  hash(password) {
    return crypto.createHash('sha1').update(password).digest('hex');
  }

  verify(password, hash) {
    return this.hash(password) === hash;
  }
}

function generateResetToken() {
  return Math.random().toString(36).substring(2, 15);
}

function obfuscateCardNumber(cardNumber) {
  const buf = Buffer.from(cardNumber, 'utf8');
  return buf.toString('base64');
}
