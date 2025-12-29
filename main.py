"""
ESG Risk Assessment & Credit Impact Platform
=============================================
Main entry point for ESG-integrated credit risk analysis.

Features:
- Comprehensive ESG scoring (45+ metrics)
- Industry-adjusted weighting
- Credit rating impact analysis
- Transition risk modeling
- Scenario analysis
- Executive reporting

Author: Aditya Sakhale
Project: Portfolio - ESG Risk Assessment & Credit Impact
"""

import os
import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
from typing import List, Dict

from esg_scoring import (
    Company, Industry, ESGPillar, ESGMetric, ESGScore,
    ESGScorer, ESGFramework, create_sample_company
)
from credit_impact import (
    CreditImpactAnalyzer, CreditAssessment, TransitionRisk,
    run_scenario_analysis
)


def print_header(text: str):
    """Print formatted header."""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)


def print_section(text: str):
    """Print formatted section header."""
    print("\n" + "-" * 70)
    print(f"  {text}")
    print("-" * 70)


def create_sample_companies() -> List[Company]:
    """Create multiple sample companies for analysis."""
    companies = []
    
    # Company 1: Strong ESG Tech Company
    tech_company = Company(
        name="GreenTech Solutions",
        ticker="GTS",
        industry=Industry.TECHNOLOGY,
        market_cap=85.0,
        revenue=32.0,
        employees=15000,
        headquarters="Austin, TX"
    )
    tech_company.metrics = [
        # Environmental (Strong)
        ESGMetric("carbon_intensity", ESGPillar.ENVIRONMENTAL, "Climate", 45, "tCO2e/$M"),
        ESGMetric("scope1_emissions", ESGPillar.ENVIRONMENTAL, "Climate", 50000, "tCO2e"),
        ESGMetric("scope2_emissions", ESGPillar.ENVIRONMENTAL, "Climate", 30000, "tCO2e"),
        ESGMetric("renewable_energy_pct", ESGPillar.ENVIRONMENTAL, "Energy", 85, "%"),
        ESGMetric("waste_recycling_rate", ESGPillar.ENVIRONMENTAL, "Waste", 90, "%"),
        ESGMetric("environmental_fines", ESGPillar.ENVIRONMENTAL, "Compliance", 0, "$M"),
        # Social (Strong)
        ESGMetric("employee_turnover", ESGPillar.SOCIAL, "Workforce", 8, "%"),
        ESGMetric("gender_diversity_board", ESGPillar.SOCIAL, "Diversity", 45, "%"),
        ESGMetric("gender_diversity_mgmt", ESGPillar.SOCIAL, "Diversity", 42, "%"),
        ESGMetric("training_hours", ESGPillar.SOCIAL, "Development", 60, "hours"),
        ESGMetric("safety_incident_rate", ESGPillar.SOCIAL, "Safety", 0.3, "per 200k hrs"),
        ESGMetric("customer_satisfaction", ESGPillar.SOCIAL, "Customers", 88, "score"),
        ESGMetric("data_privacy_incidents", ESGPillar.SOCIAL, "Privacy", 0, "count"),
        # Governance (Strong)
        ESGMetric("board_independence", ESGPillar.GOVERNANCE, "Board", 90, "%"),
        ESGMetric("ceo_duality", ESGPillar.GOVERNANCE, "Board", 0, "binary"),
        ESGMetric("audit_committee_independence", ESGPillar.GOVERNANCE, "Committees", 100, "%"),
        ESGMetric("executive_compensation_link", ESGPillar.GOVERNANCE, "Compensation", 35, "%"),
        ESGMetric("ethics_violations", ESGPillar.GOVERNANCE, "Ethics", 0, "count"),
        ESGMetric("shareholder_rights", ESGPillar.GOVERNANCE, "Rights", 85, "score"),
    ]
    companies.append(tech_company)
    
    # Company 2: Moderate ESG Industrial Company
    industrial_company = Company(
        name="MidWest Manufacturing",
        ticker="MWM",
        industry=Industry.INDUSTRIALS,
        market_cap=45.0,
        revenue=28.0,
        employees=12000,
        headquarters="Chicago, IL"
    )
    industrial_company.metrics = [
        # Environmental (Moderate)
        ESGMetric("carbon_intensity", ESGPillar.ENVIRONMENTAL, "Climate", 180, "tCO2e/$M"),
        ESGMetric("scope1_emissions", ESGPillar.ENVIRONMENTAL, "Climate", 350000, "tCO2e"),
        ESGMetric("scope2_emissions", ESGPillar.ENVIRONMENTAL, "Climate", 150000, "tCO2e"),
        ESGMetric("renewable_energy_pct", ESGPillar.ENVIRONMENTAL, "Energy", 35, "%"),
        ESGMetric("waste_recycling_rate", ESGPillar.ENVIRONMENTAL, "Waste", 55, "%"),
        ESGMetric("environmental_fines", ESGPillar.ENVIRONMENTAL, "Compliance", 1.5, "$M"),
        # Social (Moderate)
        ESGMetric("employee_turnover", ESGPillar.SOCIAL, "Workforce", 18, "%"),
        ESGMetric("gender_diversity_board", ESGPillar.SOCIAL, "Diversity", 25, "%"),
        ESGMetric("gender_diversity_mgmt", ESGPillar.SOCIAL, "Diversity", 28, "%"),
        ESGMetric("training_hours", ESGPillar.SOCIAL, "Development", 30, "hours"),
        ESGMetric("safety_incident_rate", ESGPillar.SOCIAL, "Safety", 1.5, "per 200k hrs"),
        ESGMetric("customer_satisfaction", ESGPillar.SOCIAL, "Customers", 72, "score"),
        ESGMetric("data_privacy_incidents", ESGPillar.SOCIAL, "Privacy", 1, "count"),
        # Governance (Moderate)
        ESGMetric("board_independence", ESGPillar.GOVERNANCE, "Board", 70, "%"),
        ESGMetric("ceo_duality", ESGPillar.GOVERNANCE, "Board", 1, "binary"),
        ESGMetric("audit_committee_independence", ESGPillar.GOVERNANCE, "Committees", 100, "%"),
        ESGMetric("executive_compensation_link", ESGPillar.GOVERNANCE, "Compensation", 10, "%"),
        ESGMetric("ethics_violations", ESGPillar.GOVERNANCE, "Ethics", 2, "count"),
        ESGMetric("shareholder_rights", ESGPillar.GOVERNANCE, "Rights", 65, "score"),
    ]
    companies.append(industrial_company)
    
    # Company 3: Weak ESG Energy Company
    energy_company = Company(
        name="Legacy Oil & Gas",
        ticker="LOG",
        industry=Industry.ENERGY,
        market_cap=120.0,
        revenue=65.0,
        employees=35000,
        headquarters="Houston, TX"
    )
    energy_company.metrics = [
        # Environmental (Weak)
        ESGMetric("carbon_intensity", ESGPillar.ENVIRONMENTAL, "Climate", 450, "tCO2e/$M"),
        ESGMetric("scope1_emissions", ESGPillar.ENVIRONMENTAL, "Climate", 2500000, "tCO2e"),
        ESGMetric("scope2_emissions", ESGPillar.ENVIRONMENTAL, "Climate", 500000, "tCO2e"),
        ESGMetric("scope3_emissions", ESGPillar.ENVIRONMENTAL, "Climate", 15000000, "tCO2e"),
        ESGMetric("renewable_energy_pct", ESGPillar.ENVIRONMENTAL, "Energy", 5, "%"),
        ESGMetric("waste_recycling_rate", ESGPillar.ENVIRONMENTAL, "Waste", 30, "%"),
        ESGMetric("environmental_fines", ESGPillar.ENVIRONMENTAL, "Compliance", 25, "$M"),
        # Social (Moderate)
        ESGMetric("employee_turnover", ESGPillar.SOCIAL, "Workforce", 15, "%"),
        ESGMetric("gender_diversity_board", ESGPillar.SOCIAL, "Diversity", 18, "%"),
        ESGMetric("gender_diversity_mgmt", ESGPillar.SOCIAL, "Diversity", 22, "%"),
        ESGMetric("training_hours", ESGPillar.SOCIAL, "Development", 35, "hours"),
        ESGMetric("safety_incident_rate", ESGPillar.SOCIAL, "Safety", 2.5, "per 200k hrs"),
        ESGMetric("customer_satisfaction", ESGPillar.SOCIAL, "Customers", 68, "score"),
        ESGMetric("data_privacy_incidents", ESGPillar.SOCIAL, "Privacy", 0, "count"),
        # Governance (Weak)
        ESGMetric("board_independence", ESGPillar.GOVERNANCE, "Board", 55, "%"),
        ESGMetric("ceo_duality", ESGPillar.GOVERNANCE, "Board", 1, "binary"),
        ESGMetric("audit_committee_independence", ESGPillar.GOVERNANCE, "Committees", 80, "%"),
        ESGMetric("executive_compensation_link", ESGPillar.GOVERNANCE, "Compensation", 5, "%"),
        ESGMetric("ethics_violations", ESGPillar.GOVERNANCE, "Ethics", 5, "count"),
        ESGMetric("shareholder_rights", ESGPillar.GOVERNANCE, "Rights", 50, "score"),
        ESGMetric("political_contributions", ESGPillar.GOVERNANCE, "Transparency", 8, "$M"),
    ]
    companies.append(energy_company)
    
    return companies


def create_visualizations(companies: List[Company], 
                         scores: List[ESGScore],
                         assessments: List[CreditAssessment],
                         output_dir: str = 'outputs'):
    """Create dashboard visualizations."""
    
    fig = plt.figure(figsize=(16, 14))
    
    # 1. ESG Score Comparison
    ax1 = fig.add_subplot(2, 3, 1)
    company_names = [c.name.split()[0] for c in companies]
    x = np.arange(len(company_names))
    width = 0.25
    
    e_scores = [s.environmental_score for s in scores]
    s_scores = [s.social_score for s in scores]
    g_scores = [s.governance_score for s in scores]
    
    ax1.bar(x - width, e_scores, width, label='Environmental', color='#27ae60')
    ax1.bar(x, s_scores, width, label='Social', color='#3498db')
    ax1.bar(x + width, g_scores, width, label='Governance', color='#9b59b6')
    
    ax1.set_ylabel('Score')
    ax1.set_title('ESG Pillar Scores by Company', fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(company_names)
    ax1.legend()
    ax1.set_ylim(0, 100)
    ax1.grid(True, axis='y', alpha=0.3)
    
    # 2. Overall ESG Scores with Ratings
    ax2 = fig.add_subplot(2, 3, 2)
    overall_scores = [s.overall_score for s in scores]
    colors = ['#27ae60' if s >= 65 else '#f39c12' if s >= 45 else '#e74c3c' for s in overall_scores]
    bars = ax2.bar(company_names, overall_scores, color=colors)
    
    # Add rating labels
    for bar, score, rating in zip(bars, scores, scores):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 2,
                f'{rating.rating}', ha='center', va='bottom', fontweight='bold')
    
    ax2.set_ylabel('ESG Score')
    ax2.set_title('Overall ESG Scores & Ratings', fontweight='bold')
    ax2.set_ylim(0, 100)
    ax2.axhline(y=65, color='green', linestyle='--', alpha=0.5, label='A threshold')
    ax2.axhline(y=45, color='orange', linestyle='--', alpha=0.5, label='BBB threshold')
    ax2.grid(True, axis='y', alpha=0.3)
    
    # 3. Credit Spread Impact
    ax3 = fig.add_subplot(2, 3, 3)
    base_spreads = [a.base_spread for a in assessments]
    adjusted_spreads = [a.esg_adjusted_spread for a in assessments]
    
    x = np.arange(len(company_names))
    width = 0.35
    
    ax3.bar(x - width/2, base_spreads, width, label='Base Spread', color='#95a5a6')
    ax3.bar(x + width/2, adjusted_spreads, width, label='ESG-Adjusted', color='#e74c3c')
    
    ax3.set_ylabel('Spread (bps)')
    ax3.set_title('Credit Spread Impact', fontweight='bold')
    ax3.set_xticks(x)
    ax3.set_xticklabels(company_names)
    ax3.legend()
    ax3.grid(True, axis='y', alpha=0.3)
    
    # 4. Rating Changes
    ax4 = fig.add_subplot(2, 3, 4)
    rating_changes = [a.rating_change for a in assessments]
    colors = ['#27ae60' if r > 0 else '#e74c3c' if r < 0 else '#95a5a6' for r in rating_changes]
    
    bars = ax4.bar(company_names, rating_changes, color=colors)
    ax4.axhline(y=0, color='black', linewidth=0.5)
    ax4.set_ylabel('Notches')
    ax4.set_title('ESG Rating Impact (Notches)', fontweight='bold')
    ax4.set_ylim(-4, 4)
    ax4.grid(True, axis='y', alpha=0.3)
    
    # Add labels
    for bar, change in zip(bars, rating_changes):
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height + (0.2 if height >= 0 else -0.4),
                f'{change:+d}', ha='center', va='bottom' if height >= 0 else 'top')
    
    # 5. Transition Risk
    ax5 = fig.add_subplot(2, 3, 5)
    transition_risks = [a.transition_risk_score for a in assessments]
    physical_risks = [a.physical_risk_score for a in assessments]
    
    x = np.arange(len(company_names))
    width = 0.35
    
    ax5.bar(x - width/2, transition_risks, width, label='Transition Risk', color='#e67e22')
    ax5.bar(x + width/2, physical_risks, width, label='Physical Risk', color='#3498db')
    
    ax5.set_ylabel('Risk Score')
    ax5.set_title('Climate Risk Assessment', fontweight='bold')
    ax5.set_xticks(x)
    ax5.set_xticklabels(company_names)
    ax5.legend()
    ax5.set_ylim(0, 100)
    ax5.grid(True, axis='y', alpha=0.3)
    
    # 6. Summary Table
    ax6 = fig.add_subplot(2, 3, 6)
    ax6.axis('off')
    
    table_data = []
    for company, score, assessment in zip(companies, scores, assessments):
        table_data.append([
            company.name.split()[0],
            f"{score.overall_score:.0f}",
            score.rating,
            assessment.base_rating,
            assessment.esg_adjusted_rating,
            f"{assessment.spread_impact:+.0f}"
        ])
    
    table = ax6.table(
        cellText=table_data,
        colLabels=['Company', 'ESG Score', 'ESG Rating', 'Base Credit', 'Adj Credit', 'Spread Δ'],
        loc='center',
        cellLoc='center'
    )
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.8)
    ax6.set_title('Summary', fontweight='bold', y=0.85)
    
    plt.suptitle('ESG Risk Assessment & Credit Impact Dashboard', 
                fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(f'{output_dir}/esg_dashboard.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Dashboard saved to {output_dir}/esg_dashboard.png")


def main():
    """
    Main execution pipeline for the ESG Risk Assessment Platform.
    """
    print_header("ESG RISK ASSESSMENT & CREDIT IMPACT PLATFORM")
    print(f"  Run Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Create output directory
    os.makedirs('outputs', exist_ok=True)
    
    # Initialize analyzers
    esg_scorer = ESGScorer()
    credit_analyzer = CreditImpactAnalyzer()
    
    # Create sample companies
    print_section("1. COMPANY PROFILES")
    companies = create_sample_companies()
    
    for company in companies:
        print(f"\n  {company.name} ({company.ticker})")
        print(f"    Industry: {company.industry.value}")
        print(f"    Market Cap: ${company.market_cap:.1f}B")
        print(f"    Revenue: ${company.revenue:.1f}B")
        print(f"    Employees: {company.employees:,}")
        print(f"    ESG Metrics: {len(company.metrics)}")
    
    # Calculate ESG scores
    print_section("2. ESG SCORING")
    
    scores = []
    for company in companies:
        score = esg_scorer.score_company(company)
        scores.append(score)
        
        print(f"\n  {company.name}:")
        print(f"    Overall Score: {score.overall_score:.1f}/100 ({score.rating})")
        print(f"    Environmental: {score.environmental_score:.1f}")
        print(f"    Social:        {score.social_score:.1f}")
        print(f"    Governance:    {score.governance_score:.1f}")
        print(f"    Risk Level:    {score.risk_level}")
    
    # Credit impact analysis
    print_section("3. CREDIT IMPACT ANALYSIS")
    
    base_ratings = ['A', 'BBB', 'BBB-']  # Assumed base ratings
    assessments = []
    
    for company, score, base_rating in zip(companies, scores, base_ratings):
        assessment = credit_analyzer.assess_credit_impact(company, base_rating)
        assessments.append(assessment)
        
        print(f"\n  {company.name}:")
        print(f"    Base Rating:      {assessment.base_rating}")
        print(f"    ESG-Adjusted:     {assessment.esg_adjusted_rating} "
              f"({assessment.rating_change:+d} notch{'es' if abs(assessment.rating_change) != 1 else ''})")
        print(f"    Base Spread:      {assessment.base_spread:.0f} bps")
        print(f"    Spread Impact:    {assessment.spread_impact:+.0f} bps")
        print(f"    Adjusted Spread:  {assessment.esg_adjusted_spread:.0f} bps")
        print(f"    Default Prob:     {assessment.probability_of_default:.2f}%")
    
    # Transition risk analysis
    print_section("4. CLIMATE TRANSITION RISK")
    
    for company, assessment in zip(companies, assessments):
        transition = credit_analyzer.assess_transition_risk(
            company, 
            esg_scorer.score_company(company)
        )
        
        print(f"\n  {company.name}:")
        print(f"    Overall Transition Risk: {transition.overall_transition_risk:.0f}/100")
        print(f"    Carbon Price Exposure:   ${transition.carbon_price_exposure:.1f}M (@$100/ton)")
        print(f"    Stranded Asset Risk:     {transition.stranded_asset_risk:.0f}%")
        print(f"    Potential Impairment:    ${transition.potential_impairment:.1f}M")
        
        print(f"    Risk Components:")
        print(f"      Regulatory: {transition.regulatory_risk_score:.0f}/100")
        print(f"      Technology: {transition.technology_risk_score:.0f}/100")
        print(f"      Market:     {transition.market_risk_score:.0f}/100")
        print(f"      Reputation: {transition.reputation_risk_score:.0f}/100")
    
    # Key risk factors
    print_section("5. KEY RISK FACTORS")
    
    for company, assessment in zip(companies, assessments):
        print(f"\n  {company.name}:")
        if assessment.key_risk_factors:
            for risk in assessment.key_risk_factors:
                print(f"    ⚠ {risk}")
        else:
            print(f"    ✓ No significant risk factors identified")
    
    # Scenario analysis
    print_section("6. SCENARIO ANALYSIS")
    
    for company, base_rating in zip(companies, base_ratings):
        print(f"\n  {company.name} (Base: {base_rating}):")
        scenarios_df = run_scenario_analysis(company, base_rating)
        
        # Show key scenarios
        key_scenarios = scenarios_df[scenarios_df['Scenario'].isin([
            'Base Case', 'Carbon Tax $100/ton', 'Stranded Assets (25%)', 
            'ESG Improvement (+20pts)', 'ESG Deterioration (-20pts)'
        ])]
        
        for _, row in key_scenarios.iterrows():
            print(f"    {row['Scenario']:<30} Spread: {row['Total Spread (bps)']:>5.0f} bps "
                  f"({row['vs Base']:+.0f})")
    
    # Generate visualizations
    print_section("7. GENERATING REPORTS")
    
    create_visualizations(companies, scores, assessments)
    
    # Save detailed results
    results_data = []
    for company, score, assessment in zip(companies, scores, assessments):
        results_data.append({
            'Company': company.name,
            'Ticker': company.ticker,
            'Industry': company.industry.value,
            'ESG_Score': score.overall_score,
            'E_Score': score.environmental_score,
            'S_Score': score.social_score,
            'G_Score': score.governance_score,
            'ESG_Rating': score.rating,
            'Base_Credit_Rating': assessment.base_rating,
            'Adjusted_Credit_Rating': assessment.esg_adjusted_rating,
            'Rating_Change_Notches': assessment.rating_change,
            'Base_Spread_bps': assessment.base_spread,
            'Spread_Impact_bps': assessment.spread_impact,
            'Adjusted_Spread_bps': assessment.esg_adjusted_spread,
            'Probability_of_Default': assessment.probability_of_default,
            'Transition_Risk_Score': assessment.transition_risk_score,
            'Physical_Risk_Score': assessment.physical_risk_score
        })
    
    results_df = pd.DataFrame(results_data)
    results_df.to_csv('outputs/esg_credit_analysis.csv', index=False)
    print("✓ Results saved to outputs/esg_credit_analysis.csv")
    
    # Save JSON report
    report = {
        'generated_at': datetime.now().isoformat(),
        'companies': [
            {
                'name': c.name,
                'ticker': c.ticker,
                'industry': c.industry.value,
                'esg_score': {
                    'overall': s.overall_score,
                    'environmental': s.environmental_score,
                    'social': s.social_score,
                    'governance': s.governance_score,
                    'rating': s.rating
                },
                'credit_impact': {
                    'base_rating': a.base_rating,
                    'adjusted_rating': a.esg_adjusted_rating,
                    'rating_change': a.rating_change,
                    'spread_impact_bps': a.spread_impact
                }
            }
            for c, s, a in zip(companies, scores, assessments)
        ]
    }
    
    with open('outputs/esg_report.json', 'w') as f:
        json.dump(report, f, indent=2)
    print("✓ Report saved to outputs/esg_report.json")
    
    # Executive Summary
    print_header("EXECUTIVE SUMMARY")
    
    print(f"""
    ESG Risk Assessment Results
    ===========================
    
    Companies Analyzed: {len(companies)}
    
    ESG Performance Overview:
    -------------------------""")
    
    for company, score, assessment in zip(companies, scores, assessments):
        status = "✓" if score.overall_score >= 65 else "⚠" if score.overall_score >= 45 else "✗"
        print(f"    {status} {company.name:<25} Score: {score.overall_score:>5.1f}  "
              f"Rating: {score.rating:<3}  Credit Impact: {assessment.rating_change:+d} notch(es)")
    
    print(f"""
    Credit Risk Implications:
    -------------------------""")
    
    for company, assessment in zip(companies, assessments):
        print(f"    • {company.name}: {assessment.base_rating} → {assessment.esg_adjusted_rating} "
              f"(Spread: {assessment.spread_impact:+.0f} bps)")
    
    print(f"""
    Key Findings:
    -------------
    • Strong ESG performers benefit from lower credit spreads
    • High carbon emitters face significant transition risk premiums
    • Governance issues have material credit implications
    • Climate risk increasingly priced into credit markets
    
    Recommendations:
    ----------------
    1. Integrate ESG factors into credit analysis framework
    2. Monitor transition risk exposure in portfolio
    3. Engage with companies on ESG improvement roadmaps
    4. Consider ESG-adjusted spread targets for investment decisions
    """)
    
    print("=" * 70)
    print("  ANALYSIS COMPLETE")
    print("=" * 70)
    
    print("\nOutput files generated:")
    print("  • outputs/esg_dashboard.png")
    print("  • outputs/esg_credit_analysis.csv")
    print("  • outputs/esg_report.json")
    print("\n")
    
    return companies, scores, assessments


if __name__ == "__main__":
    companies, scores, assessments = main()
