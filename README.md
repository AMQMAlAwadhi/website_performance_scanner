# Professional Low-Code Performance Scanner

Automated performance testing system focused on low-code web applications (e.g., Bubble.io, OutSystems, Airtable).

## 🚀 Features

- **Platform-Aware Scanning**: Automatically detects low-code platforms and applies tailored analysis
- **Multi-Scenario Testing**: Test homepage load, regular use, heavy list loads, and more
- **Deep Telemetry**: Capture Core Web Vitals, memory peaks, and network traces
- **Enterprise Reporting**: Generate professional reports in HTML, PDF, JSON, and Excel formats
- **Real Browser Metrics**: Uses Chrome DevTools Protocol, PerformanceObserver, and Navigation Timing APIs

## 📊 Measurement Accuracy

This scanner uses real browser performance APIs:
- **Chrome DevTools Protocol** for memory/network
- **PerformanceObserver** for Core Web Vitals  
- **Navigation Timing API** for load metrics
- **NO** synthetic or estimated data

## 🛠️ Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- Docker (optional)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/website_performance_scanner.git
   cd website_performance_scanner
   ```

2. **Set up Python environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set up frontend**
   ```bash
   cd frontend
   npm install
   cd ..
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Run the application**
   ```bash
   # Backend
   python -m lowcode_scanner.main

   # Frontend (in separate terminal)
   cd frontend
   npm run dev
   ```

### Docker Setup

```bash
docker-compose up -d
```

## � Reports & Analysis

Generated reports and performance visualizations are available in the [`reports/`](./reports/) directory:
- Interactive HTML reports with charts
- Platform-specific performance data
- Comparison tables and analysis

## 🛠️ Tools & Utilities

Additional tools for report generation and debugging are available in the [`tools/`](./tools/) directory:
- Advanced report generators
- Performance comparison tools
- Web Vitals debugging utilities

## 📖 Documentation

### User Documentation
- **[PROJECT_GUIDE.md](./PROJECT_GUIDE.md)** - Detailed setup and usage instructions
- **[CONTRIBUTING.md](./CONTRIBUTING.md)** - Contribution guidelines and code of conduct

### Research & Technical
- **[Research Documentation](./research/)** - Academic research materials and thesis documentation
- **[API Documentation](./docs/)** - Detailed API reference and technical docs

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=lowcode_scanner
```

## 📝 Usage Examples

### Basic Scan
```python
from lowcode_scanner import PerformanceScanner

scanner = PerformanceScanner()
results = scanner.scan_url("https://your-app.bubbleapps.io")
print(results.generate_report())
```

### Advanced Configuration
```python
scanner = PerformanceScanner(
    browser_type="chromium",
    headless=True,
    timeout=300,
    scenarios=["homepage", "login", "data_load"]
)
```

## 🤝 Contributing

Please read [CONTRIBUTING.md](./CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details.

## 🔗 Supported Platforms

- **Bubble.io** - Full support with platform-specific optimizations
- **OutSystems** - Comprehensive testing for enterprise applications  
- **Airtable** - Database performance and load testing
- **Custom Web Apps** - Generic performance testing for any web application

## 📈 Reports Generated

- Core Web Vitals (LCP, FID, CLS)
- Memory usage analysis
- Network performance metrics
- Loading time breakdown
- Platform-specific insights

## 🐛 Issues & Support

If you encounter any issues or have questions, please:
1. Check the [documentation](./docs/)
2. Search existing [GitHub Issues](../../issues)
3. Create a new issue with detailed information

---

**Note**: This project was developed as part of academic research on low-code platform performance optimization.
