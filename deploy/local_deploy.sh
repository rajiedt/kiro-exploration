#!/bin/bash
# Local deployment script to upload files to AWS EC2
# Run this script from your local machine

set -e

echo "🚀 Python Tutorial AWS Deployment Helper"
echo "========================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

# Function to check if required files exist
check_requirements() {
    local missing_files=()
    
    if [ ! -f "app.py" ] && [ ! -f "app_new.py" ]; then
        missing_files+=("app.py or app_new.py")
    fi
    
    if [ ! -f "requirements.txt" ]; then
        missing_files+=("requirements.txt")
    fi
    
    if [ ! -d "templates" ]; then
        missing_files+=("templates/ directory")
    fi
    
    if [ ${#missing_files[@]} -gt 0 ]; then
        print_error "Missing required files/directories:"
        for file in "${missing_files[@]}"; do
            echo "  - $file"
        done
        echo ""
        print_info "Please ensure you're running this script from your Python Tutorial project directory."
        exit 1
    fi
}

# Function to get user input
get_deployment_info() {
    echo ""
    print_info "Please provide your AWS EC2 deployment information:"
    echo ""
    
    read -p "EC2 Public IP address: " EC2_IP
    read -p "Path to your .pem key file: " KEY_FILE
    read -p "EC2 username (default: ubuntu): " EC2_USER
    EC2_USER=${EC2_USER:-ubuntu}
    
    # Validate inputs
    if [ -z "$EC2_IP" ]; then
        print_error "EC2 IP address is required"
        exit 1
    fi
    
    if [ ! -f "$KEY_FILE" ]; then
        print_error "Key file not found: $KEY_FILE"
        exit 1
    fi
    
    # Test SSH connection
    print_status "Testing SSH connection..."
    if ssh -i "$KEY_FILE" -o ConnectTimeout=10 -o StrictHostKeyChecking=no "$EC2_USER@$EC2_IP" "echo 'Connection successful'" > /dev/null 2>&1; then
        print_status "SSH connection successful!"
    else
        print_error "Cannot connect to EC2 instance. Please check:"
        echo "  - EC2 IP address: $EC2_IP"
        echo "  - Key file path: $KEY_FILE"
        echo "  - Security group allows SSH (port 22)"
        echo "  - Instance is running"
        exit 1
    fi
}

# Function to create deployment package
create_deployment_package() {
    print_status "Creating deployment package..."
    
    # Create temporary directory
    TEMP_DIR=$(mktemp -d)
    PACKAGE_DIR="$TEMP_DIR/python-tutorial"
    
    mkdir -p "$PACKAGE_DIR"
    
    # Copy application files
    print_status "Copying application files..."
    
    # Essential files
    cp -r templates/ "$PACKAGE_DIR/"
    
    if [ -f "app.py" ]; then
        cp app.py "$PACKAGE_DIR/"
    fi
    
    if [ -f "app_new.py" ]; then
        cp app_new.py "$PACKAGE_DIR/"
        # If app_new.py exists, rename it to app.py for deployment
        mv "$PACKAGE_DIR/app_new.py" "$PACKAGE_DIR/app.py"
        print_info "Using app_new.py as main application file"
    fi
    
    # Copy other important files
    [ -f "requirements.txt" ] && cp requirements.txt "$PACKAGE_DIR/"
    [ -f "config.py" ] && cp config.py "$PACKAGE_DIR/"
    [ -f "fix_database.py" ] && cp fix_database.py "$PACKAGE_DIR/"
    [ -f "database_setup.py" ] && cp database_setup.py "$PACKAGE_DIR/"
    [ -f "run.py" ] && cp run.py "$PACKAGE_DIR/"
    
    # Copy database directory if it exists
    [ -d "database" ] && cp -r database/ "$PACKAGE_DIR/"
    
    # Copy Python tutorial files
    [ -f "python_concepts_practice.py" ] && cp python_concepts_practice.py "$PACKAGE_DIR/"
    [ -f "python_exercises.py" ] && cp python_exercises.py "$PACKAGE_DIR/"
    
    # Copy documentation
    [ -d "docs" ] && cp -r docs/ "$PACKAGE_DIR/"
    [ -f "README.md" ] && cp README.md "$PACKAGE_DIR/"
    
    # Create archive
    cd "$TEMP_DIR"
    tar -czf python-tutorial.tar.gz python-tutorial/
    
    echo "$TEMP_DIR/python-tutorial.tar.gz"
}

# Function to upload and deploy
upload_and_deploy() {
    local package_file="$1"
    
    print_status "Uploading application to EC2..."
    
    # Upload package
    scp -i "$KEY_FILE" "$package_file" "$EC2_USER@$EC2_IP:~/python-tutorial.tar.gz"
    
    # Upload setup script
    scp -i "$KEY_FILE" "deploy/aws_setup.sh" "$EC2_USER@$EC2_IP:~/aws_setup.sh"
    
    print_status "Extracting and setting up application..."
    
    # Extract and setup on remote server
    ssh -i "$KEY_FILE" "$EC2_USER@$EC2_IP" << 'EOF'
        # Extract application
        tar -xzf python-tutorial.tar.gz
        
        # Make setup script executable and run it
        chmod +x aws_setup.sh
        ./aws_setup.sh
EOF
    
    print_status "Deployment completed!"
}

# Function to show post-deployment info
show_deployment_info() {
    echo ""
    echo "🎉 Deployment Successful!"
    echo "========================"
    echo ""
    echo "📍 Your application is now available at:"
    echo "   http://$EC2_IP"
    echo ""
    echo "🔧 Useful SSH commands:"
    echo "   Connect to server: ssh -i \"$KEY_FILE\" $EC2_USER@$EC2_IP"
    echo "   View logs: ssh -i \"$KEY_FILE\" $EC2_USER@$EC2_IP 'sudo journalctl -u python-tutorial -f'"
    echo "   Monitor status: ssh -i \"$KEY_FILE\" $EC2_USER@$EC2_IP './monitor.sh'"
    echo ""
    echo "📊 Next steps:"
    echo "   1. Test your application at http://$EC2_IP"
    echo "   2. Set up a domain name (optional)"
    echo "   3. Configure SSL certificate"
    echo "   4. Set up monitoring and backups"
    echo ""
    echo "🆘 If you encounter issues:"
    echo "   - Check application logs on the server"
    echo "   - Ensure security groups allow HTTP (port 80)"
    echo "   - Verify the application is running: sudo systemctl status python-tutorial"
    echo ""
}

# Main deployment process
main() {
    print_status "Starting deployment process..."
    
    # Check if we're in the right directory
    check_requirements
    
    # Get deployment information
    get_deployment_info
    
    # Create deployment package
    PACKAGE_FILE=$(create_deployment_package)
    
    # Upload and deploy
    upload_and_deploy "$PACKAGE_FILE"
    
    # Clean up
    rm -rf "$(dirname "$PACKAGE_FILE")"
    
    # Show final information
    show_deployment_info
}

# Check if setup script exists
if [ ! -f "deploy/aws_setup.sh" ]; then
    print_error "Setup script not found at deploy/aws_setup.sh"
    print_info "Please ensure you have the complete deployment files."
    exit 1
fi

# Run main function
main