#!/bin/bash
# AWS EC2 Server Setup Script for Python Tutorial Application
# Run this script on your EC2 instance after connecting via SSH

set -e  # Exit on any error

echo "🐍 Python Tutorial AWS Deployment Setup"
echo "======================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if running as root
if [ "$EUID" -eq 0 ]; then
    print_error "Please don't run this script as root. Run as ubuntu user."
    exit 1
fi

print_status "Starting server setup..."

# Update system packages
print_status "Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install required packages
print_status "Installing required packages..."
sudo apt install -y \
    python3 \
    python3-pip \
    python3-venv \
    nginx \
    supervisor \
    git \
    htop \
    curl \
    wget \
    unzip \
    mysql-client-core-8.0 \
    certbot \
    python3-certbot-nginx

# Create application directory
print_status "Setting up application directory..."
cd /home/ubuntu

# Check if application already exists
if [ -d "python-tutorial" ]; then
    print_warning "Application directory already exists. Backing up..."
    mv python-tutorial python-tutorial-backup-$(date +%Y%m%d_%H%M%S)
fi

# Clone or create application directory
if [ -n "$1" ]; then
    print_status "Cloning repository from $1..."
    git clone "$1" python-tutorial
else
    print_status "Creating application directory (you'll need to upload your files)..."
    mkdir -p python-tutorial
    echo "Please upload your application files to /home/ubuntu/python-tutorial/"
fi

cd python-tutorial

# Create virtual environment
print_status "Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
if [ -f "requirements.txt" ]; then
    print_status "Installing Python dependencies..."
    pip install -r requirements.txt
    pip install gunicorn
else
    print_warning "requirements.txt not found. Installing basic dependencies..."
    pip install flask gunicorn
fi

# Create production environment file
print_status "Creating production environment configuration..."
cat > .env.production << EOF
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_hex(32))")
DATABASE_TYPE=sqlite
SQLITE_DATABASE=/home/ubuntu/python-tutorial/subscribers.db
EOF

print_status "Generated secure secret key for production"

# Create Gunicorn configuration
print_status "Creating Gunicorn configuration..."
cat > gunicorn.conf.py << EOF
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
pidfile = "/home/ubuntu/python-tutorial/gunicorn.pid"
EOF

# Initialize database
print_status "Initializing database..."
if [ -f "fix_database.py" ]; then
    python fix_database.py --interactive <<< "y"
elif [ -f "app.py" ]; then
    python -c "from app import init_db; init_db(); print('Database initialized successfully!')"
else
    print_warning "No database initialization script found"
fi

# Create systemd service
print_status "Creating systemd service..."
sudo tee /etc/systemd/system/python-tutorial.service > /dev/null << EOF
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
ExecReload=/bin/kill -s HUP \$MAINPID
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

# Enable and start the service
print_status "Starting Python Tutorial service..."
sudo systemctl daemon-reload
sudo systemctl enable python-tutorial
sudo systemctl start python-tutorial

# Check service status
if sudo systemctl is-active --quiet python-tutorial; then
    print_status "Python Tutorial service started successfully!"
else
    print_error "Failed to start Python Tutorial service. Check logs with: sudo journalctl -u python-tutorial"
fi

# Configure Nginx
print_status "Configuring Nginx..."

# Get the public IP
PUBLIC_IP=$(curl -s http://169.254.169.254/latest/meta-data/public-ipv4)

sudo tee /etc/nginx/sites-available/python-tutorial > /dev/null << EOF
server {
    listen 80;
    server_name $PUBLIC_IP _;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        proxy_redirect off;
    }

    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;

    # Gzip compression
    gzip on;
    gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript;
}
EOF

# Enable the site
sudo ln -sf /etc/nginx/sites-available/python-tutorial /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default

# Test Nginx configuration
if sudo nginx -t; then
    print_status "Nginx configuration is valid"
    sudo systemctl restart nginx
    print_status "Nginx restarted successfully"
else
    print_error "Nginx configuration test failed"
    exit 1
fi

# Set up firewall
print_status "Configuring firewall..."
sudo ufw allow ssh
sudo ufw allow 'Nginx Full'
echo "y" | sudo ufw enable

# Create backup script
print_status "Creating backup script..."
cat > /home/ubuntu/backup.sh << 'EOF'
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
EOF

chmod +x /home/ubuntu/backup.sh

# Create monitoring script
print_status "Creating monitoring script..."
cat > /home/ubuntu/monitor.sh << 'EOF'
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
EOF

chmod +x /home/ubuntu/monitor.sh

# Create maintenance script
print_status "Creating maintenance script..."
cat > /home/ubuntu/maintenance.sh << 'EOF'
#!/bin/bash
# Weekly maintenance

echo "Starting maintenance: $(date)"

# Update system packages
sudo apt update && sudo apt upgrade -y

# Clean up logs
sudo journalctl --vacuum-time=7d

# Restart services to clear memory
sudo systemctl restart python-tutorial
sudo systemctl restart nginx

echo "Maintenance completed: $(date)"
EOF

chmod +x /home/ubuntu/maintenance.sh

# Set up cron job for daily backups
print_status "Setting up automated backups..."
(crontab -l 2>/dev/null; echo "0 2 * * * /home/ubuntu/backup.sh >> /home/ubuntu/backup.log 2>&1") | crontab -

# Final status check
print_status "Performing final status check..."

echo ""
echo "=== Service Status ==="
sudo systemctl status python-tutorial --no-pager
echo ""
sudo systemctl status nginx --no-pager

echo ""
echo "=== Application Test ==="
if curl -s http://localhost:8000 > /dev/null; then
    print_status "Application is responding on port 8000"
else
    print_warning "Application may not be responding on port 8000"
fi

if curl -s http://localhost > /dev/null; then
    print_status "Nginx is serving the application"
else
    print_warning "Nginx may not be serving the application correctly"
fi

echo ""
echo "🎉 Setup Complete!"
echo "=================="
echo ""
echo "Your Python Tutorial application has been deployed!"
echo ""
echo "📍 Access your application at:"
echo "   http://$PUBLIC_IP"
echo ""
echo "🔧 Useful commands:"
echo "   Monitor application: ./monitor.sh"
echo "   Backup data: ./backup.sh"
echo "   View logs: sudo journalctl -u python-tutorial -f"
echo "   Restart app: sudo systemctl restart python-tutorial"
echo ""
echo "📁 Important files:"
echo "   Application: /home/ubuntu/python-tutorial/"
echo "   Database: /home/ubuntu/python-tutorial/subscribers.db"
echo "   Logs: sudo journalctl -u python-tutorial"
echo "   Nginx config: /etc/nginx/sites-available/python-tutorial"
echo ""
echo "🔒 Next steps:"
echo "   1. Test your application thoroughly"
echo "   2. Set up a domain name (optional)"
echo "   3. Configure SSL with: sudo certbot --nginx -d yourdomain.com"
echo "   4. Set up monitoring and alerts"
echo ""
echo "💡 Need help? Check the logs or run ./monitor.sh"
echo ""
</EOF>

chmod +x /home/ubuntu/aws_setup.sh
print_status "Setup script completed successfully!"