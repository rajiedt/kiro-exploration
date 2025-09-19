# Setup Guide

Complete installation and configuration guide for the Python Learning Repository web application.

## Prerequisites

### System Requirements
- **Python 3.7+** (Python 3.8+ recommended)
- **pip** (Python package installer)
- **Git** (for cloning the repository)

### Operating System Support
- Windows 10/11
- macOS 10.14+
- Linux (Ubuntu 18.04+, CentOS 7+, etc.)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd python-learning-repository
```

### 2. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python -c "import flask; print('Flask version:', flask.__version__)"
```

## Configuration

### Database Setup
The application automatically creates a SQLite database (`subscribers.db`) on first run. No manual configuration required.

### Environment Variables (Optional)

Create a `.env` file for custom configuration:

```bash
# .env file
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///subscribers.db
```

### Security Configuration

For production use, ensure you:
1. Set a strong `SECRET_KEY`
2. Disable debug mode (`FLASK_DEBUG=False`)
3. Use HTTPS in production
4. Configure proper database permissions

## Running the Application

### Development Mode

```bash
# Method 1: Using the run script
python run.py

# Method 2: Direct Flask execution
python app.py

# Method 3: Flask CLI
flask run
```

### Production Mode

```bash
# Set production environment
export FLASK_ENV=production
export FLASK_DEBUG=False

# Run with Gunicorn (install separately)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Accessing the Application

1. **Start the server** using one of the methods above
2. **Open your browser** to `http://localhost:5000`
3. **Subscribe** with your email address
4. **Start learning** Python!

## Troubleshooting

### Common Issues

**Port Already in Use:**
```bash
# Use a different port
python run.py --port 8000
# Or modify run.py to use a different port
```

**Permission Errors:**
```bash
# On Linux/macOS, ensure proper permissions
chmod +x run.py
```

**Module Not Found:**
```bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt
```

**Database Issues:**
```bash
# Delete and recreate database
rm subscribers.db
python app.py  # Will recreate database
```

### Getting Help

1. Check the error messages in the terminal
2. Ensure all dependencies are installed correctly
3. Verify Python version compatibility
4. Check file permissions and paths

## Development Setup

### Code Style
The project follows PEP 8 Python style guidelines. Install development tools:

```bash
pip install black flake8 pytest
```

### Running Tests
```bash
# Run basic functionality tests
python -c "from app import init_db; init_db(); print('Database test passed')"
```

### File Structure for Development
```
project/
├── app.py              # Main Flask application
├── run.py              # Development server runner
├── requirements.txt    # Python dependencies
├── subscribers.db      # SQLite database (auto-created)
├── templates/          # HTML templates
├── docs/              # Documentation
└── .env               # Environment variables (optional)
```

## Next Steps

After successful setup:
1. Read the [API Reference](API.md) for technical details
2. Check the [Deployment Guide](DEPLOYMENT.md) for production setup
3. Explore the Python tutorial content
4. Customize the application for your needs

## Support

For setup issues:
- Check this documentation first
- Review error messages carefully
- Ensure all prerequisites are met
- Verify file permissions and paths