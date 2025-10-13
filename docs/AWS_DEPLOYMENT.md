# AWS Free Tier Deployment Guide

Complete step-by-step guide to deploy the Python Tutorial application to AWS using free tier services.

## 🎯 Overview

This guide will help you deploy your Python Tutorial web application to AWS using:
- **EC2 t2.micro** (Free tier eligible)
- **RDS MySQL t3.micro** (Free tier eligible - optional)
- **Route 53** for domain management (optional)
- **Application Load Balancer** (optional for HTTPS)

**Estimated monthly cost**: $0 (within free tier limits)

## 📋 Prerequisites

- AWS account (we'll create this)
- Basic command line knowledge
- Your Python Tutorial application code
- Domain name (optional, but recommended)

## 🆓 Step 1: Create AWS Free Tier Account

### 1.1 Sign Up for AWS Account

1. **Go to AWS website**: https://aws.amazon.com/
2. **Click "Create an AWS Account"**
3. **Fill in account details**:
   - Email address
   - Password
   - AWS account name (e.g., "MyPythonTutorial")

4. **Choose account type**: Personal
5. **Enter contact information**:
   - Full name
   - Phone number
   - Address

6. **Payment information**:
   - Enter credit/debit card details
   - AWS won't charge for free tier usage
   - Small verification charge (~$1) may appear and be refunded

7. **Identity verification**:
   - Phone verification via SMS or call
   - Enter verification code

8. **Choose support plan**: Basic (Free)

9. **Complete sign-up**
   - Wait for account activation (can take a few minutes)
   - Check email for confirmation

### 1.2 Initial AWS Setup

1. **Sign in to AWS Console**: https://console.aws.amazon.com/
2. **Set up billing alerts** (recommended):
   - Go to Billing Dashboard
   - Set up billing alert for $5-10 to avoid unexpected charges
3. **Choose your region**: Select closest region (e.g., us-east-1, eu-west-1)

## 🖥️ Step 2: Launch EC2 Instance

### 2.1 Create EC2 Instance

1. **Navigate to EC2**:
   - In AWS Console, search for "EC2"
   - Click "EC2" service

2. **Launch Instance**:
   - Click "Launch Instance"
   - Name: "python-tutorial-server"

3. **Choose AMI (Amazon Machine Image)**:
   - Select "Ubuntu Server 22.04 LTS"
   - Ensure it says "Free tier eligible"

4. **Choose Instance Type**:
   - Select "t2.micro" (Free tier eligible)
   - 1 vCPU, 1 GB RAM

5. **Key Pair**:
   - Click "Create new key pair"
   - Name: "python-tutorial-key"
   - Type: RSA
   - Format: .pem (for SSH)
   - Download and save the .pem file securely

6. **Network Settings**:
   - Create security group: "python-tutorial-sg"
   - Allow SSH (port 22) from your IP
   - Allow HTTP (port 80) from anywhere
   - Allow HTTPS (port 443) from anywhere
   - Allow Custom TCP (port 5000) from anywhere (for testing)

7. **Storage**:
   - 8 GB gp3 (Free tier eligible)
   - Keep default settings

8. **Launch Instance**:
   - Review settings
   - Click "Launch Instance"
   - Wait for instance to be "Running"

### 2.2 Connect to Your Instance

#### On Windows:
```bash
# Using PowerShell or Command Prompt
# Navigate to where you downloaded the .pem file
ssh -i "python-tutorial-key.pem" ubuntu@YOUR_INSTANCE_PUBLIC_IP
```

#### On macOS/Linux:
```bash
# Set correct permissions for key file
chmod 400 python-tutorial-key.pem

# Connect to instance
ssh -i "python-tutorial-key.pem" ubuntu@YOUR_INSTANCE_PUBLIC_IP
```

**Note**: Replace `YOUR_INSTANCE_PUBLIC_IP` with the actual public IP from EC2 console.

## 🔧 Step 3: Server Setup

### 3.1 Update System and Install Dependencies

```bash
# Update system packages
sudo apt update && sudo apt upgrade -y

# Install Python and required packages
sudo apt install python3 python3-pip python3-venv nginx supervisor git -y

# Install additional tools
sudo apt install htop curl wget unzip -y
```

### 3.2 Clone Your Application

```bash
# Clone your repository (replace with your actual repo URL)
git clone https://github.com/yourusername/python-tutorial.git
cd python-tutorial

# Or upload files manually if no git repo
# You can use scp to copy files:
# scp -i "python-tutorial-key.pem" -r /path/to/your/project ubuntu@YOUR_INSTANCE_PUBLIC_IP:~/
```

### 3.3 Set Up Python Environment

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Install production server
pip install gunicorn

# Test the application
python app.py
# Press Ctrl+C to stop after testing
```

## 🗄️ Step 4: Database Setup (Choose One)

### Option A: SQLite (Simplest - Recommended for start)

```bash
# SQLite is already set up, just initialize
python fix_database.py
```

### Option B: RDS MySQL (Free Tier)

#### 4.1 Create RDS Instance

1. **Go to RDS in AWS Console**
2. **Create Database**:
   - Engine: MySQL
   - Version: MySQL 8.0
   - Template: Free tier
   - DB instance identifier: python-tutorial-db
   - Master username: admin
   - Master password: (create strong password)
   - DB instance class: db.t3.micro
   - Storage: 20 GB gp2
   - VPC: Default
   - Security group: Create new (allow port 3306 from EC2 security group)

#### 4.2 Configure Application for RDS

```bash
# Install MySQL client
sudo apt install mysql-client-core-8.0 -y

# Set environment variables
export DATABASE_TYPE=mysql
export MYSQL_HOST=your-rds-endpoint.region.rds.amazonaws.com
export MYSQL_DATABASE=python_tutorial
export MYSQL_USER=admin
export MYSQL_PASSWORD=your-password

# Create database
python database_setup.py --setup mysql
```

## 🌐 Step 5: Production Configuration

### 5.1 Create Production Configuration

```bash
# Create production environment file
nano .env.production
```

Add the following content:
```bash
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=your-super-secret-production-key-here
DATABASE_TYPE=sqlite
# Or for MySQL:
# DATABASE_TYPE=mysql
# MYSQL_HOST=your-rds-endpoint
# MYSQL_DATABASE=python_tutorial
# MYSQL_USER=admin
# MYSQL_PASSWORD=your-password
```

### 5.2 Create Gunicorn Configuration

```bash
# Create Gunicorn config
nano gunicorn.conf.py
```

Add this content:
```python
bind = "127.0.0.1:8000"
workers = 2
worker_class = "sync"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 100
timeout = 30
keepalive = 2
preload_app = True
user = "ubuntu"
group = "ubuntu"
```

### 5.3 Create Systemd Service

```bash
# Create service file
sudo nano /etc/systemd/system/python-tutorial.service
```

Add this content:
```ini
[Unit]
Description=Python Tutorial Gunicorn Application
After=network.target

[Service]
User=ubuntu
Group=ubuntu
WorkingDirectory=/home/ubuntu/python-tutorial
Environment="PATH=/home/ubuntu/python-tutorial/venv/bin"
EnvironmentFile=/home/ubuntu/python-tutorial/.env.production
ExecStart=/home/ubuntu/python-tutorial/venv/bin/gunicorn -c gunicorn.conf.py app:app
ExecReload=/bin/kill -s HUP $MAINPID
Restart=always

[Install]
WantedBy=multi-user.target
```

### 5.4 Start the Service

```bash
# Reload systemd and start service
sudo systemctl daemon-reload
sudo systemctl enable python-tutorial
sudo systemctl start python-tutorial

# Check status
sudo systemctl status python-tutorial
```

## 🔒 Step 6: Nginx Configuration

### 6.1 Create Nginx Configuration

```bash
# Create Nginx site configuration
sudo nano /etc/nginx/sites-available/python-tutorial
```

Add this content:
```nginx
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;  # Replace with your domain or IP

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
}
```

### 6.2 Enable the Site

```bash
# Enable the site
sudo ln -s /etc/nginx/sites-available/python-tutorial /etc/nginx/sites-enabled/

# Remove default site
sudo rm /etc/nginx/sites-enabled/default

# Test Nginx configuration
sudo nginx -t

# Restart Nginx
sudo systemctl restart nginx
```

## 🌍 Step 7: Domain and SSL (Optional)

### 7.1 Point Domain to Your Server

1. **Get your EC2 public IP** from AWS Console
2. **In your domain registrar** (GoDaddy, Namecheap, etc.):
   - Create an A record pointing to your EC2 IP
   - `@` (root domain) → Your EC2 IP
   - `www` → Your EC2 IP

### 7.2 Set Up SSL with Let's Encrypt

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx -y

# Get SSL certificate (replace with your domain)
sudo certbot --nginx -d your-domain.com -d www.your-domain.com

# Test automatic renewal
sudo certbot renew --dry-run
```

## 🔍 Step 8: Testing and Monitoring

### 8.1 Test Your Application

1. **Open browser** and go to:
   - `http://your-ec2-ip` or `http://your-domain.com`
   - Test subscription functionality
   - Test all pages and features

### 8.2 Set Up Basic Monitoring

```bash
# Create log monitoring script
nano ~/monitor.sh
```

Add this content:
```bash
#!/bin/bash
# Simple monitoring script

echo "=== System Status ===" 
date
echo "Disk Usage:"
df -h
echo "Memory Usage:"
free -h
echo "Application Status:"
sudo systemctl status python-tutorial --no-pager
echo "Nginx Status:"
sudo systemctl status nginx --no-pager
echo "Recent Application Logs:"
sudo journalctl -u python-tutorial --no-pager -n 10
```

Make it executable:
```bash
chmod +x ~/monitor.sh
```

### 8.3 Set Up Automated Backups

```bash
# Create backup script
nano ~/backup.sh
```

Add this content:
```bash
#!/bin/bash
# Backup script for Python Tutorial

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/home/ubuntu/backups"
APP_DIR="/home/ubuntu/python-tutorial"

# Create backup directory
mkdir -p $BACKUP_DIR

# Backup database
if [ -f "$APP_DIR/subscribers.db" ]; then
    cp $APP_DIR/subscribers.db $BACKUP_DIR/subscribers_$DATE.db
    echo "Database backed up to $BACKUP_DIR/subscribers_$DATE.db"
fi

# Backup application files
tar -czf $BACKUP_DIR/app_$DATE.tar.gz -C $APP_DIR .
echo "Application backed up to $BACKUP_DIR/app_$DATE.tar.gz"

# Keep only last 7 days of backups
find $BACKUP_DIR -name "*.db" -mtime +7 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete

echo "Backup completed: $DATE"
```

Make it executable and add to cron:
```bash
chmod +x ~/backup.sh

# Add to crontab (daily backup at 2 AM)
crontab -e
# Add this line:
# 0 2 * * * /home/ubuntu/backup.sh >> /home/ubuntu/backup.log 2>&1
```

## 🚀 Step 9: Final Steps

### 9.1 Security Hardening

```bash
# Update SSH configuration for better security
sudo nano /etc/ssh/sshd_config

# Add/modify these lines:
# PermitRootLogin no
# PasswordAuthentication no
# PubkeyAuthentication yes

# Restart SSH
sudo systemctl restart ssh

# Set up firewall
sudo ufw allow ssh
sudo ufw allow 'Nginx Full'
sudo ufw enable
```

### 9.2 Performance Optimization

```bash
# Optimize Nginx
sudo nano /etc/nginx/nginx.conf

# Add in http block:
# gzip on;
# gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript;

# Restart Nginx
sudo systemctl restart nginx
```

## 📊 Step 10: Monitoring and Maintenance

### 10.1 AWS CloudWatch (Optional)

1. **Go to CloudWatch in AWS Console**
2. **Set up alarms for**:
   - CPU utilization > 80%
   - Memory utilization > 80%
   - Disk space < 20%

### 10.2 Regular Maintenance Tasks

```bash
# Weekly maintenance script
nano ~/maintenance.sh
```

Add this content:
```bash
#!/bin/bash
# Weekly maintenance

echo "Starting maintenance: $(date)"

# Update system packages
sudo apt update && sudo apt upgrade -y

# Clean up logs
sudo journalctl --vacuum-time=7d

# Clean up old backups (already in backup script)
# Restart services to clear memory
sudo systemctl restart python-tutorial
sudo systemctl restart nginx

echo "Maintenance completed: $(date)"
```

## 💰 Cost Management

### Free Tier Limits (12 months):
- **EC2**: 750 hours/month of t2.micro
- **RDS**: 750 hours/month of db.t2.micro
- **EBS**: 30 GB of storage
- **Data Transfer**: 15 GB out per month

### Cost Optimization Tips:
1. **Stop EC2 when not needed** (development)
2. **Use CloudWatch billing alerts**
3. **Monitor usage in AWS Billing Dashboard**
4. **Delete unused resources**

## 🆘 Troubleshooting

### Common Issues:

**Application won't start:**
```bash
# Check logs
sudo journalctl -u python-tutorial -f

# Check if port is in use
sudo netstat -tlnp | grep :8000

# Restart service
sudo systemctl restart python-tutorial
```

**Nginx errors:**
```bash
# Check Nginx logs
sudo tail -f /var/log/nginx/error.log

# Test configuration
sudo nginx -t

# Restart Nginx
sudo systemctl restart nginx
```

**Database connection issues:**
```bash
# For SQLite, check file permissions
ls -la subscribers.db

# For MySQL, test connection
mysql -h your-rds-endpoint -u admin -p
```

**SSL certificate issues:**
```bash
# Renew certificate
sudo certbot renew

# Check certificate status
sudo certbot certificates
```

## 🎉 Congratulations!

Your Python Tutorial application is now deployed to AWS! 

**Your application is accessible at**:
- `http://your-ec2-ip` (HTTP)
- `https://your-domain.com` (HTTPS with SSL)

**Next steps**:
1. Test all functionality thoroughly
2. Set up monitoring and alerts
3. Create regular backups
4. Consider scaling options as your user base grows

**Support and maintenance**:
- Monitor AWS billing dashboard
- Keep system updated
- Regular backups
- Monitor application logs

Your application is now production-ready and scalable! 🚀