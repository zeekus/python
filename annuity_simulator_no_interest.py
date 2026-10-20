"""
Annuity Decumulation Simulator (Zero-Growth Baseline)
-----------------------------------------------------
This script models a fixed-payout annuity over time, tracking how
many years a lump-sum principal lasts under a constant withdrawal rate.
"""

def simulate_annuity_drawdown(initial_principal: float, annual_withdrawal: float):
    """
    Simulates the depletion of an annuity principal through regular withdrawals.
    """
    balance = initial_principal
    year = 0

    print(f"=== ANNUITY PAYOUT SCHEDULE ===")
    print(f"Initial Principal:  ${initial_principal:,.2f}")
    print(f"Annual Withdrawal:  ${annual_withdrawal:,.2f}\n")
    print(f"{'Year':<6} | {'Remaining Balance':<18}")
    print("-" * 30)

    # Continue making payouts as long as the remaining balance
    # can cover the full annual withdrawal amount.
    while balance >= annual_withdrawal:
        balance -= annual_withdrawal
        year += 1
        print(f"{year:<6} | ${balance:,.2f}")

    print("-" * 30)
    print(f"Payout complete. Total duration: {year} years.")
    if balance > 0:
        print(f"Final remaining balance: ${balance:,.2f} (insufficient for another full payout)")

if __name__ == "__main__":
    # Define financial parameters
    INITIAL_PRINCIPAL = 1_000_000.0  # $1 Million
    ANNUAL_PAYOUT = 50_000.0       # $50k per year

    # Run the simulation
    simulate_annuity_drawdown(INITIAL_PRINCIPAL, ANNUAL_PAYOUT)
