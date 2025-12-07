# Test Cases

| ID | Title | Preconditions | Test Steps | Expected Result | Actual Result | Severity | Priority |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Verify Homepage Loads | None | 1. Navigate to [https://warex.ai](https://warex.ai). | Homepage loads successfully. Key elements (e.g., Logo, Header) are visible. | | Critical | P0 |
| TC-02 | Verify 'About' Dropdown | Homepage | 1. Click "WareXとは" button in header. | Dropdown menu appears with links like "ECモール在庫保管サービス". | | Medium | P1 |
| TC-03 | Verify 'Contact' Link | Homepage | 1. Click "お問い合わせ" link in header. | Redirects to /contact page. Contact form is displayed. | | High | P1 |
| TC-04 | Verify Region Sliders | Homepage | 1. Scroll to region section.<br>2. Verify region cards (e.g., "関東") exist. | Multiple region slides are visible and clickable. | | Medium | P2 |
| TC-05 | Verify Header Signup Button | Homepage | 1. Check CTA button in top right. | Button text includes "無料登録で利用する" and is clickable. | | Critical | P0 |
| TC-06 | Verify Privacy Policy Link | Homepage | 1. Scroll to footer.<br>2. Click "個人情報保護方針". | Redirects to /privacypolicies/ page. | | Low | P3 |
| TC-07 | Verify HTTPS | None | 1. Check browser address bar. | Lock icon is present, protocol is https. | | High | P0 |
| TC-08 | Open Signup Modal | Homepage | 1. Click "無料登録で利用する" button. | Signup modal opens asking for Email, Company, Name, etc. | | Critical | P0 |
| TC-09 | Signup Form Fields | Signup Modal Open | 1. Verify displayed input fields. | Fields for Email, Company, Name, Password, Phone are visible. | | High | P1 |
| TC-10 | Register Button Disabled | Signup Modal Open | 1. Leave all fields empty.<br>2. Check "登録する" button. | Button is disabled/greyed out. | | Medium | P2 |
| TC-11 | Switch to Login Page | Signup Modal Open | 1. Click "ログインする" link. | Redirects to [https://warex.ai/workspace/login](https://warex.ai/workspace/login). | | Critical | P0 |
| TC-12 | Login Page UI | Login Page | 1. Check Email and Password inputs. | Inputs are visible (using specific class selectors if needed). | | High | P1 |
| TC-13 | Login Empty Validation | Login Page | 1. Leave fields empty.<br>2. Click "ログイン". | Error message "必須項目です。" appears. | | Medium | P2 |
| TC-14 | Login Invalid Email | Login Page | 1. Enter invalid email format.<br>2. Click "ログイン". | Validation error appears for email field. | | Medium | P2 |
| TC-15 | Login Wrong Password | Login Page | 1. Enter valid email.<br>2. Enter wrong password.<br>3. Click "ログイン". | Login fails, stays on page or shows credential error. | | Critical | P0 |
| TC-16 | Login Success | Login Page | 1. Enter valid email.<br>2. Enter valid password.<br>3. Click "ログイン". | Redirects to Dashboard/Workspace. | | Critical | P0 |
| TC-17 | Password Masking | Login Page | 1. Type in password field. | Characters are masked (bullets). | | High | P1 |
| TC-18 | Forgot Password | Login Page | 1. Click "パスワードをお忘れの方". | Redirects to password reset page. | | Medium | P2 |
| TC-19 | Google SSO Button | Login Page | 1. Check for Google login button. | Button "Googleアカウントでログイン" exists. | | Low | P3 |
| TC-20 | Dashboard Load | Logged In | 1. Check URL and content. | URL contains /workspace. Sidebar navigation is visible. | | Critical | P0 |
| TC-21 | View Profile Settings | Logged In | 1. Click Avatar \> Settings. | Profile page loads with account details. | | Medium | P2 |
| TC-22 | Logout | Logged In | 1. Click Avatar \> Logout. | Logs out and redirects to Login/Home. | | Critical | P0 |