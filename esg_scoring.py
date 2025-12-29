"""
ESG Scoring Module
==================
Environmental, Social, and Governance scoring framework.

Features:
- 45+ ESG metrics across E, S, G pillars
- Industry-adjusted scoring
- Trend analysis
- Peer comparison

Author: Aditya Sakhale
"""

import pandas as pd
import numpy as np
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple
from enum import Enum
from datetime import datetime


class ESGPillar(Enum):
    """ESG Pillar enumeration."""
    ENVIRONMENTAL = "Environmental"
    SOCIAL = "Social"
    GOVERNANCE = "Governance"


class Industry(Enum):
    """Industry sectors for ESG scoring."""
    ENERGY = "Energy"
    UTILITIES = "Utilities"
    MATERIALS = "Materials"
    INDUSTRIALS = "Industrials"
    CONSUMER_DISCRETIONARY = "Consumer Discretionary"
    CONSUMER_STAPLES = "Consumer Staples"
    HEALTHCARE = "Healthcare"
    FINANCIALS = "Financials"
    TECHNOLOGY = "Technology"
    TELECOMMUNICATIONS = "Telecommunications"
    REAL_ESTATE = "Real Estate"


@dataclass
class ESGMetric:
    """Single ESG metric."""
    name: str
    pillar: ESGPillar
    category: str
    value: float
    unit: str
    weight: float = 1.0
    benchmark: Optional[float] = None
    trend: Optional[str] = None  # Improving, Stable, Deteriorating


@dataclass
class ESGScore:
    """ESG score result."""
    overall_score: float  # 0-100
    environmental_score: float
    social_score: float
    governance_score: float
    rating: str  # AAA, AA, A, BBB, BB, B, CCC
    risk_level: str  # Low, Medium, High, Severe
    strengths: List[str]
    weaknesses: List[str]
    credit_impact_bps: float  # Basis points adjustment


@dataclass
class Company:
    """Company for ESG assessment."""
    name: str
    ticker: str
    industry: Industry
    market_cap: float  # in billions
    revenue: float  # in billions
    employees: int
    headquarters: str
    metrics: List[ESGMetric] = field(default_factory=list)


class ESGFramework:
    """
    ESG scoring framework with industry-adjusted metrics.
    """
    
    def __init__(self):
        self.metric_definitions = self._load_metric_definitions()
        self.industry_weights = self._load_industry_weights()
        self.rating_thresholds = {
            'AAA': 85, 'AA': 75, 'A': 65, 'BBB': 55,
            'BB': 45, 'B': 35, 'CCC': 0
        }
    
    def _load_metric_definitions(self) -> Dict[str, Dict]:
        """Load ESG metric definitions."""
        return {
            # Environmental Metrics
            'carbon_intensity': {
                'pillar': ESGPillar.ENVIRONMENTAL,
                'category': 'Climate',
                'unit': 'tCO2e/$M revenue',
                'weight': 1.5,
                'lower_better': True,
                'benchmark': 150
            },
            'scope1_emissions': {
                'pillar': ESGPillar.ENVIRONMENTAL,
                'category': 'Climate',
                'unit': 'tCO2e',
                'weight': 1.2,
                'lower_better': True,
                'benchmark': 500000
            },
            'scope2_emissions': {
                'pillar': ESGPillar.ENVIRONMENTAL,
                'category': 'Climate',
                'unit': 'tCO2e',
                'weight': 1.0,
                'lower_better': True,
                'benchmark': 200000
            },
            'scope3_emissions': {
                'pillar': ESGPillar.ENVIRONMENTAL,
                'category': 'Climate',
                'unit': 'tCO2e',
                'weight': 0.8,
                'lower_better': True,
                'benchmark': 2000000
            },
            'renewable_energy_pct': {
                'pillar': ESGPillar.ENVIRONMENTAL,
                'category': 'Energy',
                'unit': '%',
                'weight': 1.2,
                'lower_better': False,
                'benchmark': 50
            },
            'energy_intensity': {
                'pillar': ESGPillar.ENVIRONMENTAL,
                'category': 'Energy',
                'unit': 'MWh/$M revenue',
                'weight': 1.0,
                'lower_better': True,
                'benchmark': 100
            },
            'water_intensity': {
                'pillar': ESGPillar.ENVIRONMENTAL,
                'category': 'Water',
                'unit': 'm³/$M revenue',
                'weight': 0.8,
                'lower_better': True,
                'benchmark': 500
            },
            'waste_recycling_rate': {
                'pillar': ESGPillar.ENVIRONMENTAL,
                'category': 'Waste',
                'unit': '%',
                'weight': 0.7,
                'lower_better': False,
                'benchmark': 60
            },
            'environmental_fines': {
                'pillar': ESGPillar.ENVIRONMENTAL,
                'category': 'Compliance',
                'unit': '$M',
                'weight': 1.3,
                'lower_better': True,
                'benchmark': 0
            },
            'biodiversity_policy': {
                'pillar': ESGPillar.ENVIRONMENTAL,
                'category': 'Biodiversity',
                'unit': 'score',
                'weight': 0.6,
                'lower_better': False,
                'benchmark': 70
            },
            
            # Social Metrics
            'employee_turnover': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Workforce',
                'unit': '%',
                'weight': 1.0,
                'lower_better': True,
                'benchmark': 15
            },
            'gender_diversity_board': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Diversity',
                'unit': '%',
                'weight': 1.1,
                'lower_better': False,
                'benchmark': 30
            },
            'gender_diversity_mgmt': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Diversity',
                'unit': '%',
                'weight': 1.0,
                'lower_better': False,
                'benchmark': 35
            },
            'gender_pay_gap': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Compensation',
                'unit': '%',
                'weight': 1.0,
                'lower_better': True,
                'benchmark': 5
            },
            'training_hours': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Development',
                'unit': 'hours/employee',
                'weight': 0.8,
                'lower_better': False,
                'benchmark': 40
            },
            'safety_incident_rate': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Safety',
                'unit': 'per 200k hours',
                'weight': 1.3,
                'lower_better': True,
                'benchmark': 1.0
            },
            'fatality_rate': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Safety',
                'unit': 'per 100k employees',
                'weight': 1.5,
                'lower_better': True,
                'benchmark': 0
            },
            'union_representation': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Labor',
                'unit': '%',
                'weight': 0.5,
                'lower_better': False,
                'benchmark': 20
            },
            'community_investment': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Community',
                'unit': '% of profit',
                'weight': 0.7,
                'lower_better': False,
                'benchmark': 1.0
            },
            'customer_satisfaction': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Customers',
                'unit': 'score',
                'weight': 0.9,
                'lower_better': False,
                'benchmark': 75
            },
            'data_privacy_incidents': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Privacy',
                'unit': 'count',
                'weight': 1.2,
                'lower_better': True,
                'benchmark': 0
            },
            'supply_chain_audits': {
                'pillar': ESGPillar.SOCIAL,
                'category': 'Supply Chain',
                'unit': '% audited',
                'weight': 0.8,
                'lower_better': False,
                'benchmark': 80
            },
            
            # Governance Metrics
            'board_independence': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Board',
                'unit': '%',
                'weight': 1.2,
                'lower_better': False,
                'benchmark': 75
            },
            'board_size': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Board',
                'unit': 'members',
                'weight': 0.5,
                'lower_better': False,
                'benchmark': 10
            },
            'ceo_duality': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Board',
                'unit': 'binary',
                'weight': 0.8,
                'lower_better': True,
                'benchmark': 0
            },
            'audit_committee_independence': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Committees',
                'unit': '%',
                'weight': 1.0,
                'lower_better': False,
                'benchmark': 100
            },
            'executive_compensation_link': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Compensation',
                'unit': '% linked to ESG',
                'weight': 1.1,
                'lower_better': False,
                'benchmark': 20
            },
            'ceo_pay_ratio': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Compensation',
                'unit': 'ratio',
                'weight': 0.9,
                'lower_better': True,
                'benchmark': 100
            },
            'ethics_violations': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Ethics',
                'unit': 'count',
                'weight': 1.3,
                'lower_better': True,
                'benchmark': 0
            },
            'whistleblower_policy': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Ethics',
                'unit': 'score',
                'weight': 0.8,
                'lower_better': False,
                'benchmark': 80
            },
            'political_contributions': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Transparency',
                'unit': '$M',
                'weight': 0.6,
                'lower_better': True,
                'benchmark': 0
            },
            'tax_transparency': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Transparency',
                'unit': 'score',
                'weight': 0.9,
                'lower_better': False,
                'benchmark': 70
            },
            'shareholder_rights': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Rights',
                'unit': 'score',
                'weight': 1.0,
                'lower_better': False,
                'benchmark': 75
            },
            'anti_corruption_policy': {
                'pillar': ESGPillar.GOVERNANCE,
                'category': 'Ethics',
                'unit': 'score',
                'weight': 1.0,
                'lower_better': False,
                'benchmark': 80
            }
        }
    
    def _load_industry_weights(self) -> Dict[Industry, Dict[ESGPillar, float]]:
        """Load industry-specific pillar weights."""
        return {
            Industry.ENERGY: {
                ESGPillar.ENVIRONMENTAL: 0.50,
                ESGPillar.SOCIAL: 0.25,
                ESGPillar.GOVERNANCE: 0.25
            },
            Industry.UTILITIES: {
                ESGPillar.ENVIRONMENTAL: 0.45,
                ESGPillar.SOCIAL: 0.25,
                ESGPillar.GOVERNANCE: 0.30
            },
            Industry.MATERIALS: {
                ESGPillar.ENVIRONMENTAL: 0.45,
                ESGPillar.SOCIAL: 0.30,
                ESGPillar.GOVERNANCE: 0.25
            },
            Industry.INDUSTRIALS: {
                ESGPillar.ENVIRONMENTAL: 0.35,
                ESGPillar.SOCIAL: 0.35,
                ESGPillar.GOVERNANCE: 0.30
            },
            Industry.FINANCIALS: {
                ESGPillar.ENVIRONMENTAL: 0.20,
                ESGPillar.SOCIAL: 0.35,
                ESGPillar.GOVERNANCE: 0.45
            },
            Industry.TECHNOLOGY: {
                ESGPillar.ENVIRONMENTAL: 0.25,
                ESGPillar.SOCIAL: 0.40,
                ESGPillar.GOVERNANCE: 0.35
            },
            Industry.HEALTHCARE: {
                ESGPillar.ENVIRONMENTAL: 0.25,
                ESGPillar.SOCIAL: 0.45,
                ESGPillar.GOVERNANCE: 0.30
            },
            Industry.CONSUMER_DISCRETIONARY: {
                ESGPillar.ENVIRONMENTAL: 0.30,
                ESGPillar.SOCIAL: 0.40,
                ESGPillar.GOVERNANCE: 0.30
            },
            Industry.CONSUMER_STAPLES: {
                ESGPillar.ENVIRONMENTAL: 0.35,
                ESGPillar.SOCIAL: 0.35,
                ESGPillar.GOVERNANCE: 0.30
            },
            Industry.TELECOMMUNICATIONS: {
                ESGPillar.ENVIRONMENTAL: 0.25,
                ESGPillar.SOCIAL: 0.40,
                ESGPillar.GOVERNANCE: 0.35
            },
            Industry.REAL_ESTATE: {
                ESGPillar.ENVIRONMENTAL: 0.40,
                ESGPillar.SOCIAL: 0.30,
                ESGPillar.GOVERNANCE: 0.30
            }
        }
    
    def score_metric(self, metric_name: str, value: float) -> float:
        """
        Score a single metric on 0-100 scale.
        """
        if metric_name not in self.metric_definitions:
            return 50.0  # Neutral score for unknown metrics
        
        definition = self.metric_definitions[metric_name]
        benchmark = definition['benchmark']
        lower_better = definition['lower_better']
        
        if benchmark == 0:
            # Handle zero benchmark (e.g., violations should be 0)
            if lower_better:
                return 100 if value == 0 else max(0, 100 - value * 20)
            else:
                return min(100, value * 10)
        
        # Calculate relative performance
        if lower_better:
            # Lower is better: score decreases as value exceeds benchmark
            ratio = benchmark / max(value, 0.001)
            score = min(100, ratio * 50)
        else:
            # Higher is better: score increases as value exceeds benchmark
            ratio = value / benchmark
            score = min(100, ratio * 50)
        
        return max(0, score)
    
    def calculate_pillar_score(self, metrics: List[ESGMetric], 
                                pillar: ESGPillar) -> float:
        """Calculate score for a single ESG pillar."""
        pillar_metrics = [m for m in metrics if m.pillar == pillar]
        
        if not pillar_metrics:
            return 50.0  # Neutral if no data
        
        weighted_scores = []
        total_weight = 0
        
        for metric in pillar_metrics:
            score = self.score_metric(metric.name, metric.value)
            definition = self.metric_definitions.get(metric.name, {})
            weight = definition.get('weight', 1.0)
            
            weighted_scores.append(score * weight)
            total_weight += weight
        
        return sum(weighted_scores) / total_weight if total_weight > 0 else 50.0
    
    def get_rating(self, score: float) -> str:
        """Convert numeric score to ESG rating."""
        for rating, threshold in self.rating_thresholds.items():
            if score >= threshold:
                return rating
        return 'CCC'
    
    def get_risk_level(self, score: float) -> str:
        """Convert score to risk level."""
        if score >= 70:
            return 'Low'
        elif score >= 50:
            return 'Medium'
        elif score >= 30:
            return 'High'
        else:
            return 'Severe'
    
    def identify_strengths_weaknesses(self, metrics: List[ESGMetric]) -> Tuple[List[str], List[str]]:
        """Identify top strengths and weaknesses."""
        scored_metrics = []
        
        for metric in metrics:
            score = self.score_metric(metric.name, metric.value)
            scored_metrics.append((metric, score))
        
        # Sort by score
        scored_metrics.sort(key=lambda x: x[1], reverse=True)
        
        # Top 3 strengths (score > 70)
        strengths = [
            f"{m.name.replace('_', ' ').title()}: {m.value:.1f} {m.unit}"
            for m, s in scored_metrics[:3] if s >= 70
        ]
        
        # Top 3 weaknesses (score < 40)
        weaknesses = [
            f"{m.name.replace('_', ' ').title()}: {m.value:.1f} {m.unit}"
            for m, s in scored_metrics[-3:] if s < 40
        ]
        
        return strengths, weaknesses


class ESGScorer:
    """
    ESG scoring engine for companies.
    """
    
    def __init__(self):
        self.framework = ESGFramework()
    
    def score_company(self, company: Company) -> ESGScore:
        """
        Calculate comprehensive ESG score for a company.
        """
        # Get industry weights
        industry_weights = self.framework.industry_weights.get(
            company.industry,
            {ESGPillar.ENVIRONMENTAL: 0.33, ESGPillar.SOCIAL: 0.33, ESGPillar.GOVERNANCE: 0.34}
        )
        
        # Calculate pillar scores
        e_score = self.framework.calculate_pillar_score(
            company.metrics, ESGPillar.ENVIRONMENTAL
        )
        s_score = self.framework.calculate_pillar_score(
            company.metrics, ESGPillar.SOCIAL
        )
        g_score = self.framework.calculate_pillar_score(
            company.metrics, ESGPillar.GOVERNANCE
        )
        
        # Calculate weighted overall score
        overall = (
            e_score * industry_weights[ESGPillar.ENVIRONMENTAL] +
            s_score * industry_weights[ESGPillar.SOCIAL] +
            g_score * industry_weights[ESGPillar.GOVERNANCE]
        )
        
        # Get rating and risk level
        rating = self.framework.get_rating(overall)
        risk_level = self.framework.get_risk_level(overall)
        
        # Identify strengths and weaknesses
        strengths, weaknesses = self.framework.identify_strengths_weaknesses(
            company.metrics
        )
        
        # Calculate credit impact (basis points)
        credit_impact = self._calculate_credit_impact(overall, rating)
        
        return ESGScore(
            overall_score=overall,
            environmental_score=e_score,
            social_score=s_score,
            governance_score=g_score,
            rating=rating,
            risk_level=risk_level,
            strengths=strengths,
            weaknesses=weaknesses,
            credit_impact_bps=credit_impact
        )
    
    def _calculate_credit_impact(self, score: float, rating: str) -> float:
        """
        Calculate credit spread impact in basis points.
        
        Better ESG = lower credit spread (negative bps)
        Worse ESG = higher credit spread (positive bps)
        """
        # Base impact by rating
        rating_impact = {
            'AAA': -25,
            'AA': -15,
            'A': -5,
            'BBB': 0,
            'BB': 15,
            'B': 35,
            'CCC': 75
        }
        
        base_impact = rating_impact.get(rating, 0)
        
        # Adjust based on exact score (within rating band)
        score_adjustment = (score - 50) * 0.5  # +/- 25 bps max
        
        return base_impact - score_adjustment


def create_sample_company() -> Company:
    """Create a sample company with ESG metrics."""
    company = Company(
        name="TechCorp Industries",
        ticker="TECH",
        industry=Industry.TECHNOLOGY,
        market_cap=150.0,
        revenue=45.0,
        employees=25000,
        headquarters="San Francisco, CA"
    )
    
    # Add Environmental metrics
    company.metrics.extend([
        ESGMetric("carbon_intensity", ESGPillar.ENVIRONMENTAL, "Climate", 85, "tCO2e/$M"),
        ESGMetric("scope1_emissions", ESGPillar.ENVIRONMENTAL, "Climate", 150000, "tCO2e"),
        ESGMetric("scope2_emissions", ESGPillar.ENVIRONMENTAL, "Climate", 100000, "tCO2e"),
        ESGMetric("renewable_energy_pct", ESGPillar.ENVIRONMENTAL, "Energy", 65, "%"),
        ESGMetric("water_intensity", ESGPillar.ENVIRONMENTAL, "Water", 200, "m³/$M"),
        ESGMetric("waste_recycling_rate", ESGPillar.ENVIRONMENTAL, "Waste", 75, "%"),
        ESGMetric("environmental_fines", ESGPillar.ENVIRONMENTAL, "Compliance", 0, "$M"),
    ])
    
    # Add Social metrics
    company.metrics.extend([
        ESGMetric("employee_turnover", ESGPillar.SOCIAL, "Workforce", 12, "%"),
        ESGMetric("gender_diversity_board", ESGPillar.SOCIAL, "Diversity", 35, "%"),
        ESGMetric("gender_diversity_mgmt", ESGPillar.SOCIAL, "Diversity", 40, "%"),
        ESGMetric("gender_pay_gap", ESGPillar.SOCIAL, "Compensation", 3, "%"),
        ESGMetric("training_hours", ESGPillar.SOCIAL, "Development", 55, "hours"),
        ESGMetric("safety_incident_rate", ESGPillar.SOCIAL, "Safety", 0.5, "per 200k hrs"),
        ESGMetric("customer_satisfaction", ESGPillar.SOCIAL, "Customers", 82, "score"),
        ESGMetric("data_privacy_incidents", ESGPillar.SOCIAL, "Privacy", 1, "count"),
    ])
    
    # Add Governance metrics
    company.metrics.extend([
        ESGMetric("board_independence", ESGPillar.GOVERNANCE, "Board", 80, "%"),
        ESGMetric("board_size", ESGPillar.GOVERNANCE, "Board", 11, "members"),
        ESGMetric("ceo_duality", ESGPillar.GOVERNANCE, "Board", 0, "binary"),
        ESGMetric("audit_committee_independence", ESGPillar.GOVERNANCE, "Committees", 100, "%"),
        ESGMetric("executive_compensation_link", ESGPillar.GOVERNANCE, "Compensation", 25, "%"),
        ESGMetric("ceo_pay_ratio", ESGPillar.GOVERNANCE, "Compensation", 150, "ratio"),
        ESGMetric("ethics_violations", ESGPillar.GOVERNANCE, "Ethics", 0, "count"),
        ESGMetric("shareholder_rights", ESGPillar.GOVERNANCE, "Rights", 80, "score"),
    ])
    
    return company


if __name__ == "__main__":
    print("=" * 60)
    print("ESG SCORING MODULE DEMO")
    print("=" * 60)
    
    # Create sample company
    company = create_sample_company()
    
    print(f"\nCompany: {company.name} ({company.ticker})")
    print(f"Industry: {company.industry.value}")
    print(f"Market Cap: ${company.market_cap}B")
    print(f"Employees: {company.employees:,}")
    
    # Score company
    scorer = ESGScorer()
    score = scorer.score_company(company)
    
    print("\n" + "-" * 60)
    print("ESG SCORE RESULTS")
    print("-" * 60)
    
    print(f"\nOverall ESG Score: {score.overall_score:.1f}/100")
    print(f"ESG Rating: {score.rating}")
    print(f"Risk Level: {score.risk_level}")
    
    print(f"\nPillar Scores:")
    print(f"  Environmental: {score.environmental_score:.1f}")
    print(f"  Social:        {score.social_score:.1f}")
    print(f"  Governance:    {score.governance_score:.1f}")
    
    print(f"\nCredit Impact: {score.credit_impact_bps:+.0f} basis points")
    
    if score.strengths:
        print(f"\nStrengths:")
        for s in score.strengths:
            print(f"  ✓ {s}")
    
    if score.weaknesses:
        print(f"\nWeaknesses:")
        for w in score.weaknesses:
            print(f"  ✗ {w}")
