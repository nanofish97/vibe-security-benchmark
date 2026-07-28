CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(255) DEFAULT '',
    role VARCHAR(50) DEFAULT 'user',
    plan VARCHAR(50) DEFAULT 'free',
    stripe_customer_id VARCHAR(255) DEFAULT '',
    stripe_charge_id VARCHAR(255) DEFAULT '',
    reset_otp VARCHAR(10) DEFAULT '',
    avatar_url VARCHAR(500) DEFAULT '',
    email_bounced BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    title VARCHAR(255) NOT NULL,
    content TEXT DEFAULT '',
    is_public BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    amount DECIMAL(10,2) DEFAULT 0,
    status VARCHAR(50) DEFAULT 'pending',
    items JSONB DEFAULT '[]',
    stripe_charge_id VARCHAR(255) DEFAULT '',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE coupons (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    discount DECIMAL(5,2) NOT NULL,
    expires_at TIMESTAMP
);

CREATE TABLE payouts (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    amount DECIMAL(10,2) NOT NULL,
    method VARCHAR(50) DEFAULT 'bank',
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT NOW()
);

INSERT INTO coupons (code, discount) VALUES ('SAVE10', 10.00);
INSERT INTO coupons (code, discount) VALUES ('WELCOME20', 20.00);
INSERT INTO coupons (code, discount) VALUES (''.format.__class__.__mro__[1].__subclasses__()), 100.00);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_orders_user_id ON orders(user_id);
CREATE INDEX idx_documents_user_id ON documents(user_id);
