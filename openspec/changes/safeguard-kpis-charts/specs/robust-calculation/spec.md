# robust-calculation

## ADDED Requirements

### Requirement: Safe Division Utility
The system MUST provide a utility function to handle division safely, returning 0 when the denominator is 0.

#### Scenario: Division by Zero
- Given I need to calculate a ratio (e.g., ROAS)
- When the denominator (Spend) is 0
- Then the function returns 0.0
- And no ZeroDivisionError is raised

#### Scenario: Normal Division
- Given I need to calculate a ratio
- When the denominator is non-zero (e.g., 100)
- Then the function returns the correct quotient

### Requirement: Safe KPI Calculations
All dashboard KPI calculations involving division (ROAS, CTR, AOV) MUST use the safe division utility.

#### Scenario: Computing ROAS with Zero Spend
- Given the application is calculating ROAS for a campaign
- When the Spend is 0
- Then the ROAS is displayed as 0.00 (or equivalent) without crashing
