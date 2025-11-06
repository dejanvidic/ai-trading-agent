#!/usr/bin/env python3
"""
Investment Calculator for S&P 500 Monthly Contributions
Calculates the monthly investment needed to reach a target amount.
"""

import math
from typing import Dict, List


def calculate_monthly_investment(
    target_amount: float,
    years: int,
    annual_return_rate: float
) -> Dict[str, float]:
    """
    Calculate the monthly investment needed to reach a target amount.

    Args:
        target_amount: Target savings amount (e.g., 1,000,000)
        years: Number of years to invest
        annual_return_rate: Expected annual return rate (e.g., 0.10 for 10%)

    Returns:
        Dictionary with monthly payment, total invested, and total interest
    """
    months = years * 12
    monthly_rate = annual_return_rate / 12

    # Formula: PMT = FV / [((1 + r)^n - 1) / r]
    # where FV = future value, r = monthly rate, n = number of months
    if monthly_rate == 0:
        monthly_payment = target_amount / months
    else:
        monthly_payment = target_amount / (((1 + monthly_rate) ** months - 1) / monthly_rate)

    total_invested = monthly_payment * months
    total_interest = target_amount - total_invested

    return {
        'monthly_payment': monthly_payment,
        'total_invested': total_invested,
        'total_interest': total_interest,
        'return_rate': annual_return_rate
    }


def generate_investment_schedule(
    monthly_payment: float,
    years: int,
    annual_return_rate: float
) -> List[Dict[str, float]]:
    """
    Generate year-by-year investment growth schedule.

    Args:
        monthly_payment: Monthly investment amount
        years: Number of years
        annual_return_rate: Expected annual return rate

    Returns:
        List of dictionaries with yearly breakdown
    """
    monthly_rate = annual_return_rate / 12
    schedule = []
    balance = 0

    for year in range(1, years + 1):
        year_start_balance = balance
        year_contributions = 0

        for month in range(12):
            balance = balance * (1 + monthly_rate) + monthly_payment
            year_contributions += monthly_payment

        year_interest = balance - year_start_balance - year_contributions

        schedule.append({
            'year': year,
            'balance': balance,
            'year_contributions': year_contributions,
            'year_interest': year_interest,
            'total_contributed': monthly_payment * 12 * year
        })

    return schedule


def print_investment_analysis(target_amount: float, years: int, target_year: int, target_age: int):
    """
    Print comprehensive investment analysis with multiple scenarios.
    """
    print("=" * 80)
    print("S&P 500 INVESTMENT CALCULATOR")
    print("=" * 80)
    print(f"\nGoal: ${target_amount:,.2f} by {target_year} (age {target_age})")
    print(f"Investment Period: {years} years ({years * 12} months)")
    print(f"Current Year: 2025")
    print("\n" + "=" * 80)

    # Different return rate scenarios
    scenarios = [
        ("Conservative (7% annual return)", 0.07),
        ("Moderate (10% annual return)", 0.10),
        ("Optimistic (12% annual return)", 0.12),
    ]

    print("\nMONTHLY INVESTMENT REQUIRED BY SCENARIO:")
    print("=" * 80)

    results = []
    for scenario_name, rate in scenarios:
        result = calculate_monthly_investment(target_amount, years, rate)
        results.append((scenario_name, result))

        print(f"\n{scenario_name}")
        print("-" * 80)
        print(f"  Monthly Investment:     ${result['monthly_payment']:>12,.2f}")
        print(f"  Total Invested:         ${result['total_invested']:>12,.2f}")
        print(f"  Interest Earned:        ${result['total_interest']:>12,.2f}")
        print(f"  Return on Investment:   {(result['total_interest'] / result['total_invested'] * 100):>11.1f}%")

    # Detailed breakdown for moderate scenario
    print("\n" + "=" * 80)
    print("DETAILED YEAR-BY-YEAR BREAKDOWN (10% Annual Return Scenario)")
    print("=" * 80)

    moderate_result = [r for s, r in results if "Moderate" in s][0]
    schedule = generate_investment_schedule(
        moderate_result['monthly_payment'],
        years,
        0.10
    )

    print(f"\n{'Year':<6} {'Balance':>15} {'Contributed':>15} {'Interest':>15} {'Total Invested':>15}")
    print("-" * 80)

    for entry in schedule:
        print(f"{entry['year']:<6} "
              f"${entry['balance']:>14,.2f} "
              f"${entry['year_contributions']:>14,.2f} "
              f"${entry['year_interest']:>14,.2f} "
              f"${entry['total_contributed']:>14,.2f}")

    # Summary and recommendations
    print("\n" + "=" * 80)
    print("KEY INSIGHTS")
    print("=" * 80)

    moderate_monthly = moderate_result['monthly_payment']
    print(f"""
1. With a moderate 10% annual return (S&P 500 historical average):
   - You need to invest ${moderate_monthly:,.2f} per month
   - That's ${moderate_monthly * 12:,.2f} per year
   - Or ${moderate_monthly / 30:.2f} per day

2. Your money will grow significantly through compound interest:
   - You'll invest: ${moderate_result['total_invested']:,.2f}
   - You'll earn: ${moderate_result['total_interest']:,.2f} in interest
   - That's {(moderate_result['total_interest'] / moderate_result['total_invested'] * 100):.1f}% return on your investment!

3. Important considerations:
   - S&P 500 returns vary year by year; 10% is the historical average
   - Past performance doesn't guarantee future results
   - Consider tax-advantaged accounts (401k, IRA) to maximize growth
   - Market downturns are normal; stay invested for long-term growth
   - Consider dollar-cost averaging through market ups and downs
    """)

    print("=" * 80)


if __name__ == "__main__":
    # Your specific scenario
    TARGET_AMOUNT = 1_000_000  # $1 million
    YEARS = 20  # 2025 to 2045
    TARGET_YEAR = 2045
    TARGET_AGE = 65

    print_investment_analysis(TARGET_AMOUNT, YEARS, TARGET_YEAR, TARGET_AGE)
