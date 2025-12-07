# Test Strategy: Warex.ai Automation

## Your approach and test strategy
My primary goal for this assignment was to establish a strong automation foundation that validates **Critical User Journeys** on the live production environment. Given the constraints of testing on a live site without backend access, I adopted a **Black-Box, Risk-Based Testing** strategy.

### Methodology
1.  **Risk Prioritization:** I focused automation efforts on high-impact areas where failure would block revenue or user acquisition.
2.  **Page Object Model (POM):** I implemented the POM pattern to separate test logic from UI locators. This ensures that if Warex.ai updates its frontend framework, maintenance is limited to the `pages/` directory without breaking test scripts.

## What I chose to test and why
I selected test scenarios that verify the system's availability and basic functional integrity.
* **Authentication:** The most critical function for users. I covered "Happy Path" and "Negative Paths" to verify error handling.
* **User Acquisition:** Verifying the "Sign Up" modal opens and renders correct fields is essential for conversion.
* **Public Navigation:** Tested dynamic components like **Region Sliders**  to verify the content engine is active.
* **Client-Side Validation:** Verified UI feedback  to ensure UX quality.

## What I chose not to test and why
Due to the nature of testing on a **Live Production Environment** and time constraints, the following were explicitly excluded:
* **Full Registration Completion:** I verified form validation but avoided clicking the final "Register" button to prevent polluting the production database with "junk" accounts.
* **Third-Party SSO:** Automating OAuth triggers bot detection, leading to flaky tests. I focused on native authentication.
* **Destructive Actions/Payments:** To avoid triggering financial transactions or data deletion.

## Assumptions or risks you identified while testing
* **Risk (Dynamic Classes):** While some key elements (like Login inputs) utilize IDs, many UI components rely on generic classes. Mitigation: I prioritized IDs where available, and fell back to stable CSS Selectors based on parent hierarchy for other elements.
* **Risk (Data Dependency):** Login tests rely on a pre-existing valid user. If credentials change on production, tests will fail. **Mitigation:** Credentials are abstracted in the configuration variables.
* **Assumption:** The core DOM structure and class naming conventions will remain stable during the review period.