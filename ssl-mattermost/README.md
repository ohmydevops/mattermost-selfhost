# SSL Setup

There are two ways to create an SSL certificate for the server.

## 1. Self-Signed Certificate (Quick and Simple)

Create a folder for certificates:

```bash
mkdir -p ssl-mattermost
cd ssl-mattermost
```

Generate the certificate:

```bash
openssl req -x509 -nodes -days 365 \
-newkey rsa:2048 \
-keyout privkey.pem \
-out fullchain.pem
```

When prompted, set your domain as the **Common Name (CN)**.

Restart the containers:

```bash
docker compose up -d
```

Note: Browsers will show a warning because the certificate is not trusted.

---

## 2. Certbot (Let's Encrypt – Recommended)

Install certbot:

```bash
sudo apt update
sudo apt install certbot
```

Stop nginx:

```bash
docker stop mattermost-nginx
```

Generate a certificate:

```bash
sudo certbot certonly --standalone -d chat.example.com
```

Copy certificates:

```bash
sudo cp /etc/letsencrypt/live/chat.example.com/fullchain.pem ssl-mattermost/
sudo cp /etc/letsencrypt/live/chat.example.com/privkey.pem ssl-mattermost/
```

Start nginx again:

```bash
docker start mattermost-nginx
```

Replace `chat.example.com` with your domain.
