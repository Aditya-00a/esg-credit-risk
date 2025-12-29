# ESG Risk Assessment & Credit Impact

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive ESG (Environmental, Social, Governance) scoring framework with credit rating impact analysis, transition risk modeling, and scenario analysis.

![ESG Dashboard](outputs/esg_dashboard.png)

## 🎯 Project Overview

This platform provides institutional-grade ESG analysis with direct credit risk implications:

- **45+ ESG Metrics** across Environmental, Social, and Governance pillars
- **Industry-Adjusted Scoring** with sector-specific weightings
- **Credit Rating Impact** quantification (notch adjustments)
- **Credit Spread Analysis** (basis points impact)
- **Transition Risk Modeling** for climate-related risks
- **Scenario Analysis** for stress testing

## 📊 ESG Framework

### Environmental Metrics (15+)
| Metric | Unit | Description |
|--------|------|-------------|
| Carbon Intensity | tCO2e/$M | GHG emissions per revenue |
| Scope 1/2/3 Emissions | tCO2e | Direct & indirect emissions |
| Renewable Energy % | % | Clean energy usage |
| Water Intensity | m³/$M | Water consumption efficiency |
| Waste Recycling Rate | % | Circular economy practices |
| Environmental Fines | $M | Compliance track record |

### Social Metrics (12+)
| Metric | Unit | Description |
|--------|------|-------------|
| Gender Diversity (Board) | % | Board composition |
| Gender Diversity (Mgmt) | % | Management representation |
| Employee Turnover | % | Workforce stability |
| Safety Incident Rate | per 200k hrs | Workplace safety |
| Training Hours | hrs/employee | Development investment |
| Data Privacy Incidents | count | Cybersecurity track record |

### Governance Metrics (12+)
| Metric | Unit | Description |
|--------|------|-------------|
| Board Independence | % | Independent directors |
| CEO Duality | binary | Chair/CEO separation |
| Audit Committee Independence | % | Committee composition |
| ESG-Linked Compensation | % | Executive incentives |
| Ethics Violations | count | Compliance history |
| Shareholder Rights | score | Investor protection |

## 🏭 Industry Weightings

ESG pillar weights vary by sector:

| Industry | Environmental | Social | Governance |
|----------|--------------|--------|------------|
| Energy | 50% | 25% | 25% |
| Utilities | 45% | 25% | 30% |
| Financials | 20% | 35% | 45% |
| Technology | 25% | 40% | 35% |
| Healthcare | 25% | 45% | 30% |

## 📈 Credit Impact Model

### Rating Adjustment Scale
| ESG Score | Rating Impact |
|-----------|---------------|
| ≥85 | +2 notches |
| 75-84 | +1 notch |
| 55-74 | No change |
| 40-54 | -1 notch |
| 25-39 | -2 notches |
| <25 | -3 notches |

### Spread Impact Formula
```
Spread Impact = E_impact + S_impact + G_impact

Where:
  E_impact = (50 - E_score) × 0.8
  S_impact = (50 - S_score) × 0.5
  G_impact = (50 - G_score) × 0.7
```

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/esg-credit-risk.git
cd esg-credit-risk

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Run the Platform

```bash
python main.py
```

### Expected Output

```
======================================================================
  ESG RISK ASSESSMENT & CREDIT IMPACT PLATFORM
======================================================================

----------------------------------------------------------------------
  2. ESG SCORING
----------------------------------------------------------------------

  GreenTech Solutions:
    Overall Score: 78.5/100 (AA)
    Environmental: 82.3
    Social:        76.8
    Governance:    75.2
    Risk Level:    Low

  MidWest Manufacturing:
    Overall Score: 48.2/100 (BB)
    Environmental: 42.1
    Social:        51.5
    Governance:    52.8
    Risk Level:    Medium

----------------------------------------------------------------------
  3. CREDIT IMPACT ANALYSIS
----------------------------------------------------------------------

  GreenTech Solutions:
    Base Rating:      A
    ESG-Adjusted:     A+ (+1 notch)
    Spread Impact:    -18 bps

  Legacy Oil & Gas:
    Base Rating:      BBB-
    ESG-Adjusted:     BB+ (-2 notches)
    Spread Impact:    +42 bps
```

## 📁 Project Structure

```
esg-credit-risk/
├── main.py              # Main entry point
├── esg_scoring.py       # ESG scoring framework
├── credit_impact.py     # Credit impact analysis
├── requirements.txt     # Dependencies
├── README.md           # This file
├── LICENSE             # MIT License
└── outputs/            # Generated reports
    ├── esg_dashboard.png
    ├── esg_credit_analysis.csv
    └── esg_report.json
```

## 🔧 Usage Examples

### Score a Company

```python
from esg_scoring import Company, Industry, ESGMetric, ESGPillar, ESGScorer

# Create company
company = Company(
    name="My Company",
    ticker="MYC",
    industry=Industry.TECHNOLOGY,
    market_cap=50.0,
    revenue=20.0,
    employees=5000,
    headquarters="New York, NY"
)

# Add metrics
company.metrics = [
    ESGMetric("carbon_intensity", ESGPillar.ENVIRONMENTAL, "Climate", 100, "tCO2e/$M"),
    ESGMetric("gender_diversity_board", ESGPillar.SOCIAL, "Diversity", 35, "%"),
    ESGMetric("board_independence", ESGPillar.GOVERNANCE, "Board", 80, "%"),
    # ... add more metrics
]

# Score
scorer = ESGScorer()
score = scorer.score_company(company)

print(f"ESG Score: {score.overall_score:.1f}")
print(f"Rating: {score.rating}")
```

### Analyze Credit Impact

```python
from credit_impact import CreditImpactAnalyzer

analyzer = CreditImpactAnalyzer()
assessment = analyzer.assess_credit_impact(company, base_rating='BBB')

print(f"Rating Change: {assessment.rating_change:+d} notches")
print(f"Spread Impact: {assessment.spread_impact:+.0f} bps")
print(f"Adjusted Rating: {assessment.esg_adjusted_rating}")
```

### Run Scenario Analysis

```python
from credit_impact import run_scenario_analysis

scenarios_df = run_scenario_analysis(company, 'BBB')
print(scenarios_df)
```

## 🌡️ Transition Risk Model

The platform assesses climate transition risk across multiple dimensions:

| Risk Factor | Weight | Description |
|-------------|--------|-------------|
| Regulatory | 30% | Carbon pricing, emissions regulations |
| Technology | 25% | Ability to adopt clean tech |
| Market | 25% | Demand shifts, stranded assets |
| Reputation | 20% | Brand and stakeholder perception |

### Carbon Price Exposure
```
Exposure ($M) = Total Emissions (tCO2e) × Carbon Price ($100/ton) / 1,000,000
```

## 📊 ESG Rating Scale

| Rating | Score Range | Risk Level | Description |
|--------|-------------|------------|-------------|
| AAA | ≥85 | Minimal | Industry leader |
| AA | 75-84 | Low | Strong performer |
| A | 65-74 | Low | Above average |
| BBB | 55-64 | Medium | Average performer |
| BB | 45-54 | Medium | Below average |
| B | 35-44 | High | Weak performer |
| CCC | <35 | Severe | ESG laggard |

## 📚 Methodology References

- **MSCI ESG Ratings** methodology
- **Sustainalytics** ESG Risk Ratings
- **S&P Global** ESG Scores
- **TCFD** (Task Force on Climate-related Financial Disclosures)
- **SASB** (Sustainability Accounting Standards Board)

## 🛠️ Future Enhancements

- [ ] Real ESG data integration (Bloomberg, Refinitiv)
- [ ] Machine learning ESG prediction
- [ ] Portfolio-level ESG analysis
- [ ] Regulatory compliance reporting (SFDR, EU Taxonomy)
- [ ] Web dashboard interface
- [ ] API endpoints for integration

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Aditya Sakhale**
- GitHub: [@Aditya-00a](https://github.com/Aditya-00a)
- LinkedIn: [Aditya Sakhale](https://www.linkedin.com/in/adityasakhale/)

---

⭐ If you found this project helpful, please consider giving it a star!
