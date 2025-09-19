# Deployment Guide

Production deployment guide for the Python Learning Repository web application.

## Overview

This guide covers deploying the Flask application to production environments with proper security, performance, and reliability considerations.

## Pre-Deployment Checklist

### Security Requirements
- [ ] Set strong `SECRET_KEY` environment variable
- [ ] Disable Flask debug mode (`FLASK_DEBUG=False`)
- [ ] Configure HTTPS/SSL certificates
- [ ] Set up proper database permissions
- [ ] Review and secure file permissions
- [ ] Configure firewall rules

### Performance Requirements
- [ ] Choose appropriate WSGI server (Gunicorn recommended)
- [ ] Configure database connection pooling
- [ ] Set up static file serving
- [ ] Configure caching if needed
- [ ] Plan for backup strategy

### Infrastructure Requirements
- [ ] Server with Python 3.7+ support
- [ ] Sufficient disk space for database growth
- [ ] Network connectivity and domain configuration
- [ ] SSL certificate for HTTPS
- [ ] Monitoring and logging setup

## Deployment Options

### Option 1: Traditional VPS/Server Deployment

#### 1. Server Preparation

```bash
# Update system packages
sudo apt update && sudo apt upgrade -y

# Install Python and required packages
sudo apt install python3 python3-pip python3-venv nginx supervisor -y

# Create application user
sudo useradd -m -s /bin/bash pytutor
sudo su - pytutor
```

#### 2. Application Setup

```bash
# Clone repository
git clone <repository-url> python-tutorial
cd python-tutorial

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn
```

#### 3. Production Configuration

Create production configuration file:

```bash
# config/production.py
import os

class ProductionConfig:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-production-secret-key'
    FLASK_ENV = 'production'
    DEBUG = False
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'sqlite:///production.db'
```

#### 4. Gunicorn Configuration

```bash
# gunicorn.conf.py
bind = "127.0.0.1:8000"
workers = 4
worker_class = "sync"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 100
timeout = 30
keepalive = 2
preload_app = True
```

#### 5. Supervisor Configuration

```bash
# /etc/supervisor/conf.d/python-tutorial.conf
[program:python-tutorial]
command=/home/pytutor/python-tutorial/venv/bin/gunicorn -c gunicorn.conf.py app:app
directory=/home/pytutor/python-tutorial
user=pytutor
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/python-tutorial.log
environment=SECRET_KEY="your-production-secret-key",FLASK_ENV="production"
```

#### 6. Nginx Configuration

```nginx
# /etc/nginx/sites-available/python-tutorial
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com www.your-domain.com;

    ssl_certificate /path/to/your/certificate.crt;
    ssl_certificate_key /path/to/your/private.key;
    
    # SSL configuration
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-RSA-AES256-GCM-SHA512:DHE-RSA-AES256-GCM-SHA512:ECDHE-RSA-AES256-GCM-SHA384:DHE-RSA-AES256-GCM-SHA384;
    ssl_prefer_server_ciphers off;
    ssl_session_cache shared:SSL:10m;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;
    add_header Content-Security-Policy "default-src 'self' http: https: data: blob: 'unsafe-inline'" always;
}
```

### Option 2: Docker Deployment

#### 1. Create Dockerfile

```dockerfile
# Dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install gunicorn

# Copy application code
COPY . .

# Create non-root user
RUN useradd --create-home --shell /bin/bash app \
    && chown -R app:app /app
USER app

# Expose port
EXPOSE 8000

# Run application
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "4", "app:app"]
```

#### 2. Docker Compose Configuration

```yaml
# docker-compose.yml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - SECRET_KEY=${SECRET_KEY}
      - FLASK_ENV=production
      - DATABASE_URL=sqlite:///data/production.db
    volumes:
      - ./data:/app/data
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - web
    restart: unless-stopped
```

### Option 3: Cloud Platform Deployment

#### Heroku Deployment

1. **Create Heroku app:**
```bash
heroku create your-app-name
```

2. **Add Procfile:**
```bash
# Procfile
web: gunicorn app:app
```

3. **Configure environment:**
```bash
heroku config:set SECRET_KEY=your-secret-key
heroku config:set FLASK_ENV=production
```

4. **Deploy:**
```bash
git push heroku main
```

#### DigitalOcean App Platform

1. **Create app specification:**
```yaml
# .do/app.yaml
name: python-tutorial
services:
- name: web
  source_dir: /
  github:
    repo: your-username/python-tutorial
    branch: main
  run_command: gunicorn --worker-tmp-dir /dev/shm app:app
  environment_slug: python
  instance_count: 1
  instance_size_slug: basic-xxs
  envs:
  - key: SECRET_KEY
    value: your-secret-key
  - key: FLASK_ENV
    value: production
```

## Database Considerations

### SQLite (Development/Small Scale)
- **Pros**: Simple setup, no additional services
- **Cons**: Limited concurrent access, not suitable for high traffic
- **Recommendation**: Use for development and small deployments

### PostgreSQL (Production Recommended)

#### 1. Install PostgreSQL
```bash
sudo apt install postgresql postgresql-contrib
```

#### 2. Create database and user
```sql
CREATE DATABASE python_tutorial;
CREATE USER tutorial_user WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE python_tutorial TO tutorial_user;
```

#### 3. Update application configuration
```python
# Update DATABASE_URL
DATABASE_URL = 'postgresql://tutorial_user:secure_password@localhost/python_tutorial'
```

#### 4. Install PostgreSQL adapter
```bash
pip install psycopg2-binary
```

## Security Hardening

### Application Security
```python
# app.py security enhancements
from flask_talisman import Talisman

# Add security headers
Talisman(app, force_https=True)

# Configure session security
app.config.update(
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax',
)
```

### Server Security
```bash
# Configure firewall
sudo ufw allow ssh
sudo ufw allow 80
sudo ufw allow 443
sudo ufw enable

# Disable root login
sudo sed -i 's/PermitRootLogin yes/PermitRootLogin no/' /etc/ssh/sshd_config
sudo systemctl restart ssh

# Configure automatic updates
sudo apt install unattended-upgrades
sudo dpkg-reconfigure -plow unattended-upgrades
```

## Monitoring & Logging

### Application Logging
```python
# logging_config.py
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    file_handler = RotatingFileHandler('logs/python-tutorial.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
```

### System Monitoring
```bash
# Install monitoring tools
sudo apt install htop iotop nethogs

# Set up log rotation
sudo nano /etc/logrotate.d/python-tutorial
```

## Backup Strategy

### Database Backup
```bash
#!/bin/bash
# backup.sh
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backups"

# SQLite backup
cp /path/to/subscribers.db $BACKUP_DIR/subscribers_$DATE.db

# PostgreSQL backup
pg_dump python_tutorial > $BACKUP_DIR/python_tutorial_$DATE.sql

# Compress and clean old backups
gzip $BACKUP_DIR/*_$DATE.*
find $BACKUP_DIR -name "*.gz" -mtime +30 -delete
```

### Automated Backups
```bash
# Add to crontab
0 2 * * * /path/to/backup.sh
```

## Performance Optimization

### Application Optimization
- Use connection pooling for database
- Implement caching for static content
- Optimize database queries
- Use CDN for static assets

### Server Optimization
```bash
# Optimize Nginx
worker_processes auto;
worker_connections 1024;
keepalive_timeout 65;
gzip on;
gzip_types text/plain text/css application/json application/javascript;
```

## Troubleshooting

### Common Issues
1. **Permission errors**: Check file ownership and permissions
2. **Database connection issues**: Verify database configuration and credentials
3. **SSL certificate problems**: Check certificate validity and configuration
4. **High memory usage**: Monitor and optimize worker processes

### Log Locations
- Application logs: `/var/log/python-tutorial.log`
- Nginx logs: `/var/log/nginx/`
- System logs: `/var/log/syslog`

## Maintenance

### Regular Tasks
- Monitor disk space and clean logs
- Update system packages and dependencies
- Review security logs
- Test backup restoration procedures
- Monitor application performance

### Update Procedure
1. Test updates in staging environment
2. Create backup before deployment
3. Deploy during low-traffic periods
4. Monitor application after deployment
5. Have rollback plan ready

## Support & Monitoring

### Health Checks
```python
@app.route('/health')
def health_check():
    return {'status': 'healthy', 'timestamp': datetime.utcnow().isoformat()}
```

### Monitoring Services
- **Uptime monitoring**: UptimeRobot, Pingdom
- **Application monitoring**: New Relic, DataDog
- **Log aggregation**: ELK Stack, Splunk

This deployment guide provides a comprehensive approach to production deployment. Choose the option that best fits your infrastructure requirements and technical expertise.