---

# Functional Requirements Document  
## Feature: Account Management System for Trading Simulation Platform

### 1. Overview  
A simple account management system that enables users to manage simulated trading accounts including account creation, fund management, share transactions, and portfolio evaluation with profit and loss reporting.

---

### 2. Functional Requirements

#### 2.1 Account Management  
- **FR1:** The system shall allow a user to create a new account by providing at minimum a unique username and password (authentication details).  
- **FR2:** The system shall assign a unique account identifier to each newly created account.  
- **FR3:** The system shall store user account details securely.  

#### 2.2 Fund Management  
- **FR4:** The system shall allow users to deposit funds into their account. Deposits increase the account’s cash balance. Deposits originate from external (simulated) sources.  
- **FR5:** The system shall allow users to withdraw funds from their account. Withdrawals decrease the account’s cash balance.  
- **FR6:** The system shall prevent users from withdrawing funds that would cause the account's cash balance to become negative. If such a withdrawal is attempted, the system shall reject the transaction and provide a clear error message.  
- **FR7:** The system shall maintain the current cash balance per account.  

#### 2.3 Share Transactions  
- **FR8:** The system shall allow users to record share purchase transactions by specifying:  
    - The stock symbol or share identifier.  
    - The quantity of shares bought (positive integer).  
    - The purchase price per share (currency amount).  
    - The timestamp of the transaction (system-generated).  
- **FR9:** The system shall allow users to record share sale transactions by specifying:  
    - The stock symbol or share identifier.  
    - The quantity of shares sold (positive integer).  
    - The sale price per share (currency amount).  
    - The timestamp of the transaction (system-generated).  
- **FR10:** The system shall prevent users from purchasing shares if the total cost (quantity × purchase price) exceeds the available cash balance. Such transactions shall be rejected with an explanatory error message.  
- **FR11:** The system shall prevent users from selling shares if the quantity to sell exceeds the quantity currently held in the account for that stock symbol. Such transactions shall be rejected with an explanatory error message.  
- **FR12:** The system shall maintain a transaction history log per user account, including all deposits, withdrawals, and share transactions. Transactions shall be uniquely identifiable and timestamped.  

#### 2.4 Portfolio Valuation and Reporting  
- **FR13:** The system shall be able to compute and report the user's portfolio holdings (stock symbols and quantities) at any given point in time.  
- **FR14:** The system shall compute the total portfolio value, defined as the sum of:  
    - The cash balance.  
    - The market value of all held shares, calculated as quantity held × market price per share.  
- **FR15:** For portfolio valuation and profit/loss calculations, the system shall use the market price per share at the requested time. The market price data shall be provided or updated via an external price feed (assumed implemented externally).  
- **FR16:** The system shall compute the user’s profit or loss as:  
    - Profit/Loss = (Total portfolio value at specified time) – (Cumulative total deposits – Cumulative total withdrawals).  
- **FR17:** The system shall be able to report the user’s profit or loss at any specified point in time.  
- **FR18:** The system shall allow reporting transactions made by the user over a specified time interval, including deposits, withdrawals, purchases, and sales with timestamps, quantities, prices, and transaction types.  

#### 2.5 Error Handling and Constraints  
- **FR19:** In all validation failures (e.g., insufficient funds, insufficient shares to sell), the system shall reject the transaction and provide a clear, user-friendly error message indicating the reason for failure.  
- **FR20:** All monetary values shall use a consistent currency and decimal precision (e.g., 2 decimal places). The currency shall be defined by the platform (e.g., USD).  
- **FR21:** All timestamps shall be recorded in UTC timezone to ensure consistency.  

---

### 3. Assumptions and Clarifications  
- Market price per share updates will be provided externally; the system depends on this data to value portfolios and calculate profit/loss.  
- The system is single-user account per username; multi-account or multi-user management is out of scope.  
- User authentication and security mechanisms are assumed but not detailed here.  
- Concurrency, race conditions, or multi-threaded transaction processing details are not specified.  

---

### 4. Summary  
This document specifies that the system must enable basic account creation, fund deposit/withdrawal with sufficient balance checks, share buying/selling with price and quantity validations, and must maintain transaction histories. Portfolio value and profit/loss reports must support querying any point in time and rely on external market price data. Error handling must provide informative rejection messages for invalid operations.

---

# End of Document