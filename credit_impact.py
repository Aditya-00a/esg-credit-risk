"""
Credit Impact Module
====================
ESG-adjusted credit risk assessment and rating impact analysis.

Features:
- Credit rating adjustment based on ESG scores
- Transition risk modeling
- Credit spread impact calculation
- Scenario analysis

Author: Aditya Sakhale
"""

import pandas as pd
import numpy as np
from dataclasses import dataclass
from typing import List, Dict, Optional, Tuple
from enum import Enum

from esg_scoring import (
    ESGScore, ESGPillar, Company, Industry, ESGScorer,
    create_sample_company
)


class CreditRating(Enum):
    """Credit rating scale."""
    AAA = "AAA"
    AA_PLUS = "AA+"
    AA = "AA"
    AA_MINUS = "AA-"
    A_PLUS = "A+"
    A = "A"
    A_MINUS = "A-"
    BBB_PLUS = "BBB+"
    BBB = "BBB"
    BBB_MINUS = "BBB-"
    BB_PLUS = "BB+"
    BB = "BB"
    BB_MINUS = "BB-"
    B_PLUS = "B+"
    B = "B"
    B_MINUS = "B-"
    CCC = "CCC"
    CC = "CC"
    C = "C"
    D = "D"


@dataclass
class CreditAssessment:
    """Credit assessment result."""
    base_rating: str
    esg_adjusted_rating: str
    rating_change: int  # Notches (+/-)
    base_spread: float  # bps
    esg_adjusted_spread: float  # bps
    spread_impact: float  # bps
    probability_of_default: float  # %
    esg_pd_adjustment: float  # %
    transition_risk_score: float  # 0-100
    physical_risk_score: float  # 0-100
    key_risk_factors: List[str]


@dataclass
class TransitionRisk:
    """Climate transition risk assessment."""
    carbon_price_exposure: float  # $ millions at $100/ton
    stranded_asset_risk: float  # % of assets
    regulatory_risk_score: float  # 0-100
    technology_risk_score: float  # 0-100
    market_risk_score: float  # 0-100
    reputation_risk_score: float  # 0-100
    overall_transition_risk: float  # 0-100
    potential_impairment: float  # $ millions


class CreditImpactAnalyzer:
    """
    Analyzes ESG impact on credit risk and ratings.
    """
    
    def __init__(self):
        self.esg_scorer = ESGScorer()
        
        # Rating to numeric mapping (for calculations)
        self.rating_scale = {
            'AAA': 21, 'AA+': 20, 'AA': 19, 'AA-': 18,
            'A+': 17, 'A': 16, 'A-': 15,
            'BBB+': 14, 'BBB': 13, 'BBB-': 12,
            'BB+': 11, 'BB': 10, 'BB-': 9,
            'B+': 8, 'B': 7, 'B-': 6,
            'CCC': 5, 'CC': 4, 'C': 3, 'D': 2
        }
        
        # Base credit spreads by rating (bps)
        self.base_spreads = {
            'AAA': 20, 'AA+': 30, 'AA': 40, 'AA-': 50,
            'A+': 60, 'A': 75, 'A-': 90,
            'BBB+': 110, 'BBB': 130, 'BBB-': 160,
            'BB+': 200, 'BB': 250, 'BB-': 320,
            'B+': 400, 'B': 500, 'B-': 650,
            'CCC': 900, 'CC': 1200, 'C': 1600, 'D': 2000
        }
        
        # Probability of Default by rating (1-year, %)
        self.base_pd = {
            'AAA': 0.01, 'AA+': 0.02, 'AA': 0.03, 'AA-': 0.04,
            'A+': 0.05, 'A': 0.07, 'A-': 0.10,
            'BBB+': 0.15, 'BBB': 0.25, 'BBB-': 0.40,
            'BB+': 0.65, 'BB': 1.00, 'BB-': 1.60,
            'B+': 2.50, 'B': 4.00, 'B-': 6.50,
            'CCC': 12.0, 'CC': 20.0, 'C': 35.0, 'D': 100.0
        }
    
    def _numeric_to_rating(self, numeric: float) -> str:
        """Convert numeric score back to rating."""
        ratings = sorted(self.rating_scale.items(), key=lambda x: x[1], reverse=True)
        for rating, score in ratings:
            if numeric >= score:
                return rating
        return 'D'
    
    def calculate_esg_rating_adjustment(self, esg_score: ESGScore) -> int:
        """
        Calculate rating notch adjustment based on ESG score.
        
        Returns: Number of notches (+/-) to adjust rating
        """
        overall = esg_score.overall_score
        
        # Strong ESG (>75): potential upgrade
        # Weak ESG (<35): potential downgrade
        # Neutral (35-75): no change
        
        if overall >= 85:
            return 2  # 2 notch upgrade
        elif overall >= 75:
            return 1  # 1 notch upgrade
        elif overall >= 55:
            return 0  # No change
        elif overall >= 40:
            return -1  # 1 notch downgrade
        elif overall >= 25:
            return -2  # 2 notch downgrade
        else:
            return -3  # 3 notch downgrade
    
    def calculate_spread_impact(self, esg_score: ESGScore, 
                                base_rating: str) -> float:
        """
        Calculate credit spread impact in basis points.
        """
        # Base spread
        base_spread = self.base_spreads.get(base_rating, 130)
        
        # ESG adjustment factors
        e_impact = (50 - esg_score.environmental_score) * 0.8
        s_impact = (50 - esg_score.social_score) * 0.5
        g_impact = (50 - esg_score.governance_score) * 0.7
        
        total_impact = e_impact + s_impact + g_impact
        
        return total_impact
    
    def calculate_pd_adjustment(self, esg_score: ESGScore) -> float:
        """
        Calculate probability of default adjustment.
        
        Returns multiplier to apply to base PD.
        """
        overall = esg_score.overall_score
        
        # ESG score affects PD through various channels
        if overall >= 80:
            return 0.85  # 15% reduction in PD
        elif overall >= 70:
            return 0.92  # 8% reduction
        elif overall >= 60:
            return 0.97  # 3% reduction
        elif overall >= 50:
            return 1.00  # No change
        elif overall >= 40:
            return 1.08  # 8% increase
        elif overall >= 30:
            return 1.20  # 20% increase
        else:
            return 1.40  # 40% increase
    
    def assess_credit_impact(self, company: Company, 
                             base_rating: str) -> CreditAssessment:
        """
        Comprehensive credit impact assessment.
        """
        # Get ESG score
        esg_score = self.esg_scorer.score_company(company)
        
        # Calculate rating adjustment
        notch_adjustment = self.calculate_esg_rating_adjustment(esg_score)
        base_numeric = self.rating_scale.get(base_rating, 13)
        adjusted_numeric = max(2, min(21, base_numeric + notch_adjustment))
        adjusted_rating = self._numeric_to_rating(adjusted_numeric)
        
        # Calculate spread impact
        base_spread = self.base_spreads.get(base_rating, 130)
        spread_impact = self.calculate_spread_impact(esg_score, base_rating)
        adjusted_spread = base_spread + spread_impact
        
        # Calculate PD adjustment
        base_pd = self.base_pd.get(base_rating, 0.25)
        pd_multiplier = self.calculate_pd_adjustment(esg_score)
        adjusted_pd = base_pd * pd_multiplier
        
        # Assess transition risk
        transition_risk = self.assess_transition_risk(company, esg_score)
        
        # Assess physical risk (simplified)
        physical_risk = self._assess_physical_risk(company, esg_score)
        
        # Identify key risk factors
        key_risks = self._identify_key_risks(company, esg_score)
        
        return CreditAssessment(
            base_rating=base_rating,
            esg_adjusted_rating=adjusted_rating,
            rating_change=notch_adjustment,
            base_spread=base_spread,
            esg_adjusted_spread=adjusted_spread,
            spread_impact=spread_impact,
            probability_of_default=adjusted_pd,
            esg_pd_adjustment=(pd_multiplier - 1) * 100,
            transition_risk_score=transition_risk.overall_transition_risk,
            physical_risk_score=physical_risk,
            key_risk_factors=key_risks
        )
    
    def assess_transition_risk(self, company: Company, 
                               esg_score: ESGScore) -> TransitionRisk:
        """
        Assess climate transition risk.
        """
        # Get carbon-related metrics
        carbon_metrics = [m for m in company.metrics 
                        if 'carbon' in m.name or 'emission' in m.name]
        
        # Estimate carbon exposure
        total_emissions = sum(m.value for m in carbon_metrics 
                             if 'emission' in m.name)
        carbon_price_exposure = total_emissions * 100 / 1e6  # $100/ton, in millions
        
        # Industry-specific stranded asset risk
        stranded_risk_by_industry = {
            Industry.ENERGY: 35,
            Industry.UTILITIES: 25,
            Industry.MATERIALS: 20,
            Industry.INDUSTRIALS: 15,
            Industry.REAL_ESTATE: 10,
            Industry.FINANCIALS: 5,
            Industry.TECHNOLOGY: 3,
            Industry.HEALTHCARE: 3,
            Industry.CONSUMER_STAPLES: 5,
            Industry.CONSUMER_DISCRETIONARY: 5,
            Industry.TELECOMMUNICATIONS: 3
        }
        stranded_risk = stranded_risk_by_industry.get(company.industry, 10)
        
        # Regulatory risk based on carbon intensity and industry
        regulatory_risk = min(100, max(0, 
            50 + (100 - esg_score.environmental_score) * 0.5
        ))
        
        # Technology risk (ability to adapt)
        tech_risk = min(100, max(0,
            50 + (50 - esg_score.environmental_score) * 0.6
        ))
        
        # Market risk (demand shifts)
        market_risk = min(100, max(0,
            40 + stranded_risk * 0.8
        ))
        
        # Reputation risk
        reputation_risk = min(100, max(0,
            30 + (50 - esg_score.overall_score) * 0.8
        ))
        
        # Overall transition risk
        overall = (
            regulatory_risk * 0.30 +
            tech_risk * 0.25 +
            market_risk * 0.25 +
            reputation_risk * 0.20
        )
        
        # Potential impairment (simplified model)
        potential_impairment = (
            carbon_price_exposure + 
            company.market_cap * (stranded_risk / 100) * 0.5
        )
        
        return TransitionRisk(
            carbon_price_exposure=carbon_price_exposure,
            stranded_asset_risk=stranded_risk,
            regulatory_risk_score=regulatory_risk,
            technology_risk_score=tech_risk,
            market_risk_score=market_risk,
            reputation_risk_score=reputation_risk,
            overall_transition_risk=overall,
            potential_impairment=potential_impairment
        )
    
    def _assess_physical_risk(self, company: Company, 
                              esg_score: ESGScore) -> float:
        """Simplified physical climate risk assessment."""
        # Based on industry and environmental score
        base_physical_risk = {
            Industry.ENERGY: 60,
            Industry.UTILITIES: 55,
            Industry.MATERIALS: 50,
            Industry.REAL_ESTATE: 45,
            Industry.INDUSTRIALS: 40,
            Industry.CONSUMER_STAPLES: 35,
            Industry.HEALTHCARE: 25,
            Industry.FINANCIALS: 20,
            Industry.TECHNOLOGY: 15,
            Industry.TELECOMMUNICATIONS: 20,
            Industry.CONSUMER_DISCRETIONARY: 30
        }
        
        base = base_physical_risk.get(company.industry, 30)
        
        # Adjust based on environmental preparedness
        adjustment = (50 - esg_score.environmental_score) * 0.3
        
        return min(100, max(0, base + adjustment))
    
    def _identify_key_risks(self, company: Company, 
                           esg_score: ESGScore) -> List[str]:
        """Identify key ESG-related credit risks."""
        risks = []
        
        # Environmental risks
        if esg_score.environmental_score < 40:
            risks.append("High carbon transition risk exposure")
        
        # Check specific metrics
        for metric in company.metrics:
            if metric.name == 'carbon_intensity' and metric.value > 200:
                risks.append(f"Elevated carbon intensity ({metric.value:.0f} tCO2e/$M)")
            if metric.name == 'environmental_fines' and metric.value > 0:
                risks.append(f"Environmental compliance issues (${metric.value:.1f}M fines)")
            if metric.name == 'data_privacy_incidents' and metric.value > 2:
                risks.append(f"Data privacy concerns ({int(metric.value)} incidents)")
            if metric.name == 'safety_incident_rate' and metric.value > 2:
                risks.append(f"Elevated safety risk ({metric.value:.1f} incidents)")
            if metric.name == 'board_independence' and metric.value < 60:
                risks.append(f"Weak board independence ({metric.value:.0f}%)")
            if metric.name == 'ceo_duality' and metric.value == 1:
                risks.append("CEO-Chair duality concentration risk")
        
        # Governance risks
        if esg_score.governance_score < 40:
            risks.append("Weak governance practices")
        
        # Social risks
        if esg_score.social_score < 40:
            risks.append("Social/workforce management concerns")
        
        return risks[:5]  # Top 5 risks


def run_scenario_analysis(company: Company, 
                          base_rating: str,
                          scenarios: Optional[Dict] = None) -> pd.DataFrame:
    """
    Run ESG scenario analysis on credit metrics.
    """
    if scenarios is None:
        scenarios = {
            'Base Case': 0,
            'Carbon Tax $50/ton': -5,
            'Carbon Tax $100/ton': -10,
            'Carbon Tax $200/ton': -18,
            'Stranded Assets (10%)': -8,
            'Stranded Assets (25%)': -15,
            'Regulatory Tightening': -7,
            'ESG Improvement (+20pts)': 8,
            'ESG Deterioration (-20pts)': -12,
            'Physical Climate Event': -10
        }
    
    analyzer = CreditImpactAnalyzer()
    base_assessment = analyzer.assess_credit_impact(company, base_rating)
    
    results = []
    for scenario_name, spread_adj in scenarios.items():
        adjusted_spread = base_assessment.esg_adjusted_spread + spread_adj
        
        results.append({
            'Scenario': scenario_name,
            'Spread Adjustment (bps)': spread_adj,
            'Total Spread (bps)': adjusted_spread,
            'vs Base': adjusted_spread - base_assessment.esg_adjusted_spread
        })
    
    return pd.DataFrame(results)


if __name__ == "__main__":
    print("=" * 60)
    print("CREDIT IMPACT MODULE DEMO")
    print("=" * 60)
    
    # Create sample company
    company = create_sample_company()
    
    print(f"\nCompany: {company.name}")
    print(f"Industry: {company.industry.value}")
    
    # Analyze credit impact
    analyzer = CreditImpactAnalyzer()
    assessment = analyzer.assess_credit_impact(company, 'BBB')
    
    print("\n" + "-" * 60)
    print("CREDIT IMPACT ASSESSMENT")
    print("-" * 60)
    
    print(f"\nRating Analysis:")
    print(f"  Base Credit Rating:     {assessment.base_rating}")
    print(f"  ESG-Adjusted Rating:    {assessment.esg_adjusted_rating}")
    print(f"  Rating Change:          {assessment.rating_change:+d} notch(es)")
    
    print(f"\nSpread Analysis:")
    print(f"  Base Spread:            {assessment.base_spread:.0f} bps")
    print(f"  ESG Spread Impact:      {assessment.spread_impact:+.0f} bps")
    print(f"  Adjusted Spread:        {assessment.esg_adjusted_spread:.0f} bps")
    
    print(f"\nDefault Risk:")
    print(f"  Probability of Default: {assessment.probability_of_default:.2f}%")
    print(f"  ESG PD Adjustment:      {assessment.esg_pd_adjustment:+.1f}%")
    
    print(f"\nClimate Risk Scores:")
    print(f"  Transition Risk:        {assessment.transition_risk_score:.0f}/100")
    print(f"  Physical Risk:          {assessment.physical_risk_score:.0f}/100")
    
    if assessment.key_risk_factors:
        print(f"\nKey Risk Factors:")
        for risk in assessment.key_risk_factors:
            print(f"  ⚠ {risk}")
    
    # Run scenario analysis
    print("\n" + "-" * 60)
    print("SCENARIO ANALYSIS")
    print("-" * 60)
    
    scenarios_df = run_scenario_analysis(company, 'BBB')
    print(scenarios_df.to_string(index=False))
