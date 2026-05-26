# Makefile for AI Content Creator

.PHONY: help install setup test run clean deploy

help:
	@echo "AI Content Creator - Available Commands:"
	@echo ""
	@echo "Setup & Installation:"
	@echo "  make install     Install dependencies and set up environment"
	@echo "  make setup       Run initial setup (same as install)"
	@echo ""
	@echo "Development:"
	@echo "  make test        Run tests"
	@echo "  make clean       Clean temporary files and caches"
	@echo "  make lint        Run code linting"
	@echo ""
	@echo "Content Generation:"
	@echo "  make generate    Generate content (interactive)"
	@echo "  make analyze     Analyze performance"
	@echo "  make optimize    Run ML optimization"
	@echo ""
	@echo "Services:"
	@echo "  make run         Run the main application"
	@echo "  make scheduler   Start the scheduler service"
	@echo "  make web         Start web interface (if available)"
	@echo ""
	@echo "Deployment:"
	@echo "  make deploy      Deploy to production"
	@echo "  make docker      Build Docker container"

install: setup

setup:
	@echo "🚀 Setting up AI Content Creator..."
	@chmod +x scripts/setup.sh
	@bash scripts/setup.sh

test:
	@echo "🧪 Running tests..."
	@if [ -d "venv" ]; then \
		. venv/bin/activate && python -m pytest tests/ -v; \
	else \
		echo "❌ Virtual environment not found. Run 'make setup' first."; \
		exit 1; \
	fi

lint:
	@echo "🔍 Running code linting..."
	@if [ -d "venv" ]; then \
		. venv/bin/activate && \
		flake8 src/ --max-line-length=100 --ignore=E501,W503 && \
		black src/ --check && \
		echo "✅ Code linting passed"; \
	else \
		echo "❌ Virtual environment not found. Run 'make setup' first."; \
		exit 1; \
	fi

format:
	@echo "🎨 Formatting code..."
	@if [ -d "venv" ]; then \
		. venv/bin/activate && \
		black src/ && \
		echo "✅ Code formatted"; \
	else \
		echo "❌ Virtual environment not found. Run 'make setup' first."; \
		exit 1; \
	fi

clean:
	@echo "🧹 Cleaning temporary files..."
	@find . -type f -name "*.pyc" -delete
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	@rm -rf .pytest_cache
	@rm -rf build/ dist/
	@echo "✅ Cleanup completed"

run:
	@echo "🤖 Starting AI Content Creator..."
	@if [ -d "venv" ]; then \
		. venv/bin/activate && python -m src.main; \
	else \
		echo "❌ Virtual environment not found. Run 'make setup' first."; \
		exit 1; \
	fi

generate:
	@echo "📝 Content Generation Tool..."
	@if [ -d "venv" ]; then \
		. venv/bin/activate && python scripts/generate_content.py --help; \
		echo ""; \
		echo "Example usage:"; \
		echo "  python scripts/generate_content.py --platform instagram --content-type post --topic mindfulness"; \
	else \
		echo "❌ Virtual environment not found. Run 'make setup' first."; \
		exit 1; \
	fi

analyze:
	@echo "📊 Performance Analysis Tool..."
	@if [ -d "venv" ]; then \
		. venv/bin/activate && python scripts/analyze_performance.py --days 30; \
	else \
		echo "❌ Virtual environment not found. Run 'make setup' first."; \
		exit 1; \
	fi

optimize:
	@echo "🤖 Running ML Optimization..."
	@if [ -d "venv" ]; then \
		. venv/bin/activate && python scripts/analyze_performance.py --optimize --days 30; \
	else \
		echo "❌ Virtual environment not found. Run 'make setup' first."; \
		exit 1; \
	fi

scheduler:
	@echo "⏰ Starting Scheduler Service..."
	@if [ -d "venv" ]; then \
		. venv/bin/activate && python scripts/scheduler.py; \
	else \
		echo "❌ Virtual environment not found. Run 'make setup' first."; \
		exit 1; \
	fi

update-metrics:
	@echo "🔄 Updating Performance Metrics..."
	@if [ -d "venv" ]; then \
		. venv/bin/activate && python scripts/scheduler.py --task update_metrics; \
	else \
		echo "❌ Virtual environment not found. Run 'make setup' first."; \
		exit 1; \
	fi

docker:
	@echo "🐳 Building Docker container..."
	@docker build -t ai-content-creator .

docker-run:
	@echo "🐳 Running Docker container..."
	@docker run -it --env-file .env ai-content-creator

deploy:
	@echo "🚀 Deploying to production..."
	@echo "⚠️  Make sure you have configured your deployment settings"
	@# Add your deployment commands here
	@echo "Deployment commands should be added based on your hosting platform"

backup:
	@echo "💾 Creating backup..."
	@mkdir -p backups
	@tar -czf backups/backup_$(shell date +%Y%m%d_%H%M%S).tar.gz data/ models/ config/ .env 2>/dev/null || true
	@echo "✅ Backup created in backups/ directory"

restore:
	@echo "📥 To restore from backup:"
	@echo "  1. List available backups: ls backups/"
	@echo "  2. Extract backup: tar -xzf backups/backup_YYYYMMDD_HHMMSS.tar.gz"

check-env:
	@echo "🔍 Checking environment configuration..."
	@if [ -f ".env" ]; then \
		echo "✅ .env file exists"; \
		if grep -q "OPENAI_API_KEY=your_openai_api_key_here" .env; then \
			echo "⚠️  Please set your OpenAI API key in .env"; \
		else \
			echo "✅ OpenAI API key configured"; \
		fi; \
		if grep -q "WEBSITE_URL=https://your-mindfulness-website.com" .env; then \
			echo "⚠️  Please set your website URL in .env"; \
		else \
			echo "✅ Website URL configured"; \
		fi; \
	else \
		echo "❌ .env file not found. Run 'make setup' first."; \
	fi

demo:
	@echo "🎯 Running Demo..."
	@echo "This will generate sample content for demonstration"
	@if [ -d "venv" ]; then \
		. venv/bin/activate && python scripts/generate_content.py \
		--platform instagram \
		--content-type post \
		--topic "mindfulness meditation" \
		--analyze-website; \
	else \
		echo "❌ Virtual environment not found. Run 'make setup' first."; \
		exit 1; \
	fi