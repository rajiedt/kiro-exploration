# AWS Deployment Scripts

This directory contains automated deployment scripts for deploying the Python Tutorial application to AWS EC2.

## 📁 Files Overview

- `aws_setup.sh` - Server setup script (runs on EC2 instance)
- `local_deploy.sh` - Local deployment helper (runs on your computer)
- `README.md` - This file

## 🚀 Quick Deployment

### Option 1: Automated Deployment (Recommended)

1. **Prepare your local environment:**
   ```bash
   # Ensure you're in your Python Tutorial project directory
   # Make sure you have your EC2 key file (.pem)
   ```

2. **Run the deployment script:**
   ```bash
   chmod +x deploy/local_deploy.sh
   ./deploy/local_deploy.sh
   ```

3. **Follow the prompts:**
   - Enter your EC2 public IP address
   - Provide path to your .pem key file
   - Confirm EC2 username (usually 'ubuntu')

4. **Wait for completion:**
   - The script will upload your application
   - Set up the server environment
   - Configure Nginx and SSL
   - Start all services

### Option 2: Manual Deployment

1. **Upload files to EC2:**
   ```bash
   # Replace with your actual values
   scp -i "your-key.pem" -r . ubuntu@your-ec2-ip:~/python-tutorial/
   ```

2. **Connect to EC2:**
   ```bash
   ssh -i "your-key.pem" ubuntu@your-ec2-ip
   ```

3. **Run setup script:**
   ```bash
   cd python-tutorial
   chmod +x deploy/aws_setup.sh
   ./deploy/aws_setup.sh
   ```

## 📋 Prerequisites

### Local Machine Requirements:
- SSH client
- SCP (secure copy) - usually included with SSH
- Your EC2 key file (.pem)
- Internet connection

### AWS Requirements:
- EC2 t2.micro instance (free tier eligible)
- Ubuntu 22.04 LTS AMI
- Security group allowing:
  - SSH (port 22) from your IP
  - HTTP (port 80) from anywhere
  - HTTPS (port 443) from anywhere
- Key pair for SSH access

## 🔧 What the Scripts Do

### `local_deploy.sh`:
- ✅ Validates your project files
- ✅ Tests SSH connection to EC2
- ✅ Creates deployment package
- ✅ Uploads files to EC2
- ✅ Triggers server setup
- ✅ Provides post-deployment information

### `aws_setup.sh`:
- ✅ Updates system packages
- ✅ Installs Python, Nginx, and dependencies
- ✅ Sets up Python virtual environment
- ✅ Configures Gunicorn application server
- ✅ Sets up systemd service
- ✅ Configures Nginx reverse proxy
- ✅ Sets up firewall rules
- ✅ Creates backup and monitoring scripts
- ✅ Initializes database

## 🌐 Post-Deployment

After successful deployment, your application will be available at:
- `http://your-ec2-public-ip`

### Setting Up Domain and SSL:

1. **Point your domain to EC2:**
   - Create A record: `yourdomain.com` → `your-ec2-ip`
   - Create A record: `www.yourdomain.com` → `your-ec2-ip`

2. **Configure SSL certificate:**
   ```bash
   ssh -i "your-key.pem" ubuntu@your-ec2-ip
   sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
   ```

## 📊 Monitoring and Maintenance

### Useful Commands:

```bash
# Connect to your server
ssh -i "your-key.pem" ubuntu@your-ec2-ip

# Check application status
sudo systemctl status python-tutorial

# View application logs
sudo journalctl -u python-tutorial -f

# Monitor system resources
./monitor.sh

# Create backup
./backup.sh

# Restart application
sudo systemctl restart python-tutorial

# Restart Nginx
sudo systemctl restart nginx
```

### Log Locations:
- **Application logs:** `sudo journalctl -u python-tutorial`
- **Nginx logs:** `/var/log/nginx/`
- **System logs:** `/var/log/syslog`

## 🛠️ Troubleshooting

### Common Issues:

**SSH Connection Failed:**
- Check EC2 instance is running
- Verify security group allows SSH (port 22)
- Ensure key file permissions: `chmod 400 your-key.pem`
- Check EC2 public IP address

**Application Not Loading:**
```bash
# Check if application is running
sudo systemctl status python-tutorial

# Check if Nginx is running
sudo systemctl status nginx

# Check if port 8000 is in use
sudo netstat -tlnp | grep :8000

# Restart services
sudo systemctl restart python-tutorial nginx
```

**Database Issues:**
```bash
# Check database file exists
ls -la /home/ubuntu/python-tutorial/subscribers.db

# Reinitialize database
cd /home/ubuntu/python-tutorial
python fix_database.py
```

**SSL Certificate Issues:**
```bash
# Check certificate status
sudo certbot certificates

# Renew certificate
sudo certbot renew

# Test certificate renewal
sudo certbot renew --dry-run
```

## 💰 Cost Optimization

### Free Tier Usage:
- **EC2 t2.micro:** 750 hours/month (always free for 12 months)
- **EBS Storage:** 30 GB/month
- **Data Transfer:** 15 GB out/month

### Cost Monitoring:
1. Set up billing alerts in AWS Console
2. Monitor usage in AWS Billing Dashboard
3. Stop EC2 instance when not needed (development)

## 🔒 Security Best Practices

### Implemented by Scripts:
- ✅ Firewall configuration (UFW)
- ✅ SSH key-only authentication
- ✅ Nginx security headers
- ✅ Regular security updates
- ✅ Non-root application execution

### Additional Recommendations:
- Change SSH port from default 22
- Set up fail2ban for intrusion prevention
- Regular security updates
- Monitor access logs
- Use strong passwords for database

## 📞 Support

### Getting Help:

1. **Check logs first:**
   ```bash
   ./monitor.sh
   sudo journalctl -u python-tutorial -n 50
   ```

2. **Common solutions:**
   - Restart services: `sudo systemctl restart python-tutorial nginx`
   - Check disk space: `df -h`
   - Check memory usage: `free -h`

3. **AWS Support:**
   - AWS Documentation: https://docs.aws.amazon.com/
   - AWS Support Center (for paid support)
   - AWS Community Forums

### Script Issues:
- Ensure you're running from the correct directory
- Check file permissions: `chmod +x deploy/*.sh`
- Verify all required files are present
- Check internet connectivity

## 🎯 Next Steps

After successful deployment:

1. **Test thoroughly:**
   - Subscribe with test email
   - Navigate through all pages
   - Test all functionality

2. **Set up monitoring:**
   - AWS CloudWatch alarms
   - Application performance monitoring
   - Uptime monitoring service

3. **Plan for scaling:**
   - Database migration to RDS
   - Load balancer setup
   - Auto-scaling groups

4. **Backup strategy:**
   - Automated daily backups
   - Off-site backup storage
   - Disaster recovery plan

Your Python Tutorial application is now production-ready! 🎉