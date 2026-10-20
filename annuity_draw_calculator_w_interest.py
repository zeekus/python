def simulate_interest_bearing_annuity(initial_principal: float, annual_withdrawal: float, annual_interest_rate: float):
    """
    Simulates an annuity drawdown factoring in annual investment growth/interest.
    """
    balance = initial_principal
    year = 0

    print(f"=== INTEREST-BEARING ANNUITY SIMULATION ===")
    print(f"Initial Principal:  ${initial_principal:,.2f}")
    print(f"Annual Withdrawal:  ${annual_withdrawal:,.2f}")
    print(f"Interest Rate:      {annual_interest_rate * 100}%\n")
    print(f"{'Year':<6} | {'Starting Balance':<16} | {'Ending Balance':<16}")
    print("-" * 45)

    while balance > 0 and year < 100:  # Added safety break for infinite growth scenarios
        year += 1
        # 1. Earn interest on the current balance
        interest_earned = balance * annual_interest_rate
        balance += interest_earned

        # 2. Take the withdrawal
        if balance >= annual_withdrawal:
            balance -= annual_withdrawal
        else:
            # Take whatever is left if it's less than a full payout
            annual_withdrawal = balance
            balance = 0

        print(f"{year:<6} | ${balance + annual_withdrawal - interest_earned:<15,.2f} | ${balance:<15,.2f}")

        if balance <= 0:
            break

    print("-" * 45)
    print(f"Annuity depleted after {year} years.")

# Example: $1M earning a 10% annual return, paying out $100k/year
simulate_interest_bearing_annuity(1_00_000.0, 100_000.0, 0.1)
