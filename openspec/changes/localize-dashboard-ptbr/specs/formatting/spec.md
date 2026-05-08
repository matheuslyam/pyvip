# Spec: Formatting Standards

## ADDED Requirements

### Requirement: Brazilian Number Formatting
All displayed metrics MUST follow ABNT standards for separators.

#### Scenario: Currency Display
Given a float value 142302.59
When formatted as currency
Then it MUST display string "R$ 142.302,59".
Logic: Thousands separator = . (dot), Decimal separator = , (comma).

#### Scenario: Percentage Display
Given a float value 0.0287 (2.87%)
When formatted as percentage
Then it MUST display string "2,87%".
